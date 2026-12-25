"""Publish local verification evidence beside the separate, tested delivery."""
import os,sys,shutil,json,hashlib,collections,re,zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
BASE=Path(os.environ['MD_OUT']).resolve()
WORK=Path(os.environ['MD_WORK']).resolve()
KIT=BASE/'Market-Day'
CHECK=BASE/'Verification'
LIST=BASE/'Listing'
SOURCE=CHECK/'Source'
names="""rebuild.py build.py market_day.py architecture.py cast.py hands.py tailoring.py form_audit.py fittings.py
district.py studio.py icons.py checks.py verify.py test_rooms.py test_generator.py
test_install.py test_hands.py grips.py join.py test_east.py photos.py guide.py
media.cjs pack.py test_guide.cjs finish.py START.template.html ART-LICENCE.txt
GPL-3.0-or-later.txt Listing-EN.md Seller-check.md Seller-notes.md REBUILD.md""".split()

def confirm_geometry():
    import hashlib,json,os
    from pathlib import Path
    dest=Path(os.environ["MD_OUT"])
    data=json.loads((dest/'Verification'/'Form-audit.json').read_text())
    assert data["passed"] and data["parts"]==data["expected"] and not data["failures"]
    assert hashlib.sha256((dest/data['library']).read_bytes()).hexdigest()==data["sha256"]
confirm_geometry()

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def read(name):
    return json.loads((CHECK/(name+'.json')).read_text())
def mib(n):return f'{n/1048576:.2f}'
def copy(src,dst):
    dst.parent.mkdir(exist_ok=True,parents=True)
    if src.resolve()!=dst.resolve():
        shutil.copy2(src,dst)
    assert digest(src)==digest(dst)
def sums(dest,folder):
    all_files=sorted(p for p in folder.rglob('*') if p.is_file() and p!=dest and not p.name.startswith('.'))
    rows=[digest(p)+'  '+p.relative_to(folder).as_posix()+'\n' for p in all_files]
    dest.write_text(''.join(rows))
    for row in dest.read_text().splitlines():
        sig,path=row.split('  ',1)
        assert digest(folder/path)==sig
    return len(rows)
def summary():
    archive=read('Archive')
    data=read('Reopen-and-import')
    extracted=read('Extracted-reimport')
    assert data==extracted,'Reopened data differ from the reinspection of the extracted files.'
    build=read('Build')
    install=read('Install')
    gen=read('Stand-tests')
    media=read('Media')
    grip=read('Hands')
    selection=read('Grip-selection')
    rooms=read('Rooms-and-pitches')
    offline=read('Offline-guide')
    both='Q_ORIGINAL' in os.environ
    assert digest(KIT/'Add-on'/'market_day.py')==install['sha256']==digest(HERE/'market_day.py')
    assert install['enable']==install['disable']=='FINISHED' and install['meshes_retained_after_disabling']
    assert gen['cases']==len(gen['tests'])==40 and not any(n['collisions'] for n in gen['tests'])
    assert len(media)==20 and media['01-Itch-cover-1260x1000.png'][:2]==[1260,1000]
    assert all((LIST/'Media'/q).stat().st_size==dims[2] for q,dims in media.items())
    assert (LIST/'Listing-EN.md').read_bytes()==(HERE/'Listing-EN.md').read_bytes()
    assert archive['extracted_copy_matches'] and archive['missing_links']==0
    assert archive['files']==140 and archive['inventory_entries']==47
    assert digest(BASE/archive['zip'])==archive['sha256']
    assert all(digest(p)==digest(WORK/'extracted'/'Market-Day'/p.relative_to(KIT)) for p in KIT.rglob('*') if p.is_file())
    with zipfile.ZipFile(BASE/archive['zip']) as z:
        assert len(z.namelist())==archive['files'] and z.testzip() is None
    assert len(data['glb'])==52 and len(data['scenes'])==5
    assert len(selection['glb_positions'])==16 and selection['selections']==96 and not selection['failed_selections']
    assert all(not c['brokenImages'] and not c['externalRequests'] and not c['errors'] for c in offline['checks'])
    assert len(offline['checks'])==3
    assert not any(s['broken_references'] or s['intersections'] or s['foot_offsets'] or s['zero_area_faces']
                   for s in data['scenes'].values())
    assert len(grip['geometry'])==8 and not grip['crossing_pairs'] and grip['handoff_gap_mm']>5
    assert len(grip['figures'])==4 and all(c['single_contact_network'] for c in grip['figures'].values())
    assert all(g['closed'] and g['euler_characteristic']==2 and not g['self_crossing_pairs']
        and g['nail_patches']==5 and g['sleeve_join_pairs']>0 for g in grip['geometry'].values())
    assert all(not g['named_groups'] for k,v in data['glb'].items() for pair in v['grip_layers'].values() for g in pair.values())
    assert len(rooms['rooms'])==4 and all(len(v['figure_tests'])==4 for v in rooms['rooms'].values())
    assert not any(f['other_intersections'] for v in rooms['rooms'].values() for f in v['figure_tests'].values())
    assert len(rooms['indoor_stands'])==4 and all(len(v['intersections_by_pitch'])==8 and not any(v['intersections_by_pitch']) for v in rooms['indoor_stands'])
    assert all(not re.search(r'[\u3000-\u303f\u3400-\u9fff\uf900-\ufaff]|bilingual|chinese|@gmail|\$18\b',s.read_text(),re.I)
               for s in LIST.glob('*.md'))
    print('Archive, media and measurement checks passed.')
    # Preserve previously shared study paths while replacing the draft images.
    raw=WORK/'press'
    for src,name in [(CHECK/'Details'/'story.png','01-Exchange.png'),(raw/'hall.png','02-Portico.png'),
                    (raw/'focus.png','03-Forecourt.png'),(raw/'Hall-Square.png','Hall-Square.png'),
                    (raw/'Open-Street.png','Open-Street.png'),(raw/'Hall-Square-back.png','Hall-Square-back.png'),
                    (raw/'Open-Street-back.png','Open-Street-back.png'),(raw/'people-back.png','Cast-rear.png'),
                    (raw/'porter.png','Porter-at-work.png')]:
        copy(src,CHECK/'Studies'/name)
    rendered={}
    for stage in ('icons','hands','photos','join'):
        if stage=='join' and not both:continue
        log=(WORK/'logs'/(stage+'.log')).read_text(errors='replace')
        matches=re.findall(r'^Rendered: (\S+) (\d+) (\d+) (\w+) ([\d.]+)',log,re.MULTILINE)
        assert matches,stage
        rendered[stage]=[dict(name=k,width=int(w),height=int(h),device=d) for k,w,h,d,_ in matches]
    assert len(rendered['icons'])==47 and len(rendered['hands'])==12
    (CHECK/'Rendered.json').write_text(json.dumps(rendered,indent=2))
    for name in names:copy(HERE/name,SOURCE/name)
    assert sums(SOURCE/'SHA256SUMS.txt',SOURCE)==len(names)
    by_family=collections.Counter(v['group'] for v in build['library'].values())
    main=[]
    write=main.append
    write('# Market Day · Lakeside Produce Market')
    write('Local delivery check for Pajama Miniatures 002 · US$5 · version '+build['version'])
    write('The single buyer file is **'+archive['zip']+'**. Its size is **'+mib(archive['zip_bytes'])+' MiB**, expanding to '+mib(archive['expanded_bytes'])+' MiB. It contains '+str(archive['files'])+' files. This check covers a local build. No listing, paid checkout, payout or external transfer is part of this report.')
    write('SHA-256 `'+archive['sha256']+'`')
    write('## Posed hands and carried goods')
    write('The eight forearm and hand meshes are closed, with positive signed volume and no detected overlap between non-adjacent triangles. All eight touch the corresponding cuff, without a hand crossing the torso or portrait. The five nail patches are part of each continuous hand mesh. The assembled shells in every figure form one contact network, including the carried props. They are separate surfaces joined by contact, so the figures are not sold as welded print meshes.')
    rows=['| Character and side | Triangles | Contact with the prop | Deepest sampled contact |','|---|---:|---|---:|']
    for key,g in grip['geometry'].items():
        zones=g['contact_zones']
        parts=', '.join(x for x in ('thumb','index','middle','ring','little','palm') if x in zones) or 'open receiving hand'
        deepest=max(g['estimated_contact_depth_mm'].values(),default=0.)
        value=f'{deepest:.2f} mm' if zones else '—'
        rows.append(f"| {key.replace(' | ', ' · ')} | {g['triangles']:,} | {parts} | {value} |")
    write('\n'.join(rows))
    gap=grip['handoff_gap_mm']
    distance=max(d['bidirectional_maximum_error_m'] for d in selection['glb_positions'].values())
    write(f'Ada and Theo have a sampled hand-to-hand clearance of {gap:.2f} mm with no triangle crossings. Contact depth estimates sample grip vertices inside individual prop solids with a three-direction parity test. Small contact overlaps seat the fingers on the surfaces. This check measures static poses.')
    write(f"In Blender Edit Mode, all {selection['selections']} selections worked in the extracted Modules and First Sale files. The maximum bidirectional nearest-vertex discrepancy on the imported hands, sleeves and carried goods was {distance*1000:.6f} mm. Native files retain eight named groups per hand. The GLBs preserve the shape, pose and material colours. No vertex groups, armature or animated controls are promised for GLB.")
    write('[Hand plate](../Listing/Media/19-Hands-at-work.jpg) · [Grip measurements](Hands.json) · [Selection and GLB checks](Grip-selection.json) · [Temporary colour key](Details/diagram.png)')
    write('## Model cost and reopening')
    write('All models were reopened or imported twice in Blender '+data['blender']+', once from the uncompressed delivery and once from an independent extraction of the ZIP. The two sets of checks match. Every scene has a camera, a studio, valid placements and internal materials. No missing external images or libraries, zero-area triangles, detached foot pivots or intersections between distinct free-standing placements were detected. This excludes intended joints within each model and contact with the tiled ground.')
    rows=['| Scene | Roots | Mesh objects | Mesh definitions | Stored triangles | Placed triangles | BLEND MiB | GLB MiB |','|---|---:|---:|---:|---:|---:|---:|---:|']
    for k,t in data['scenes'].items():
        binary=data['glb']['GLB/'+k+'.glb']
        assert t['mesh_objects']==binary['mesh_nodes']
        assert t['unique_meshes']==binary['mesh_definitions']
        assert t['placed_triangles']==binary['placed_triangles']
        rows.append(f"| {k} | {t['placements']} | {t['mesh_objects']} | {t['unique_meshes']} | {t['stored_triangles']:,} | {t['placed_triangles']:,} | {mib(t['bytes'])} | {mib(binary['bytes'])} |")
    write('\n'.join(rows))
    write('Counts include the visible models and exclude the studio floor and dormant library collections. Repeated meshes share definitions. The GLB tests verified embedded data, local origins, transforms, counts, scene bounds and alpha glazing. The 47 source collections were appended, saved and reopened with no library dependency. All 47 collection previews were present.')
    category={'Sites':'ground pieces','Buildings':'buildings','Stands':'stalls and counters','People':'figures','Goods':'produce and container models','Street':'street furnishings','Tools':'tools and carts'}
    write('The standalone parts include '+', '.join(f'{v} {category[k]}' for k,v in by_family.items())+'.')
    write('[Source measurements](Build.json) · [First pass](Reopen-and-import.json) · [Extracted pass](Extracted-reimport.json)')
    if (CHECK/'Rebuild-check.json').is_file():
        rerun=read('Rebuild-check')
        assert all(digest(HERE/name)==hashval for name,hashval in rerun['geometry_script_hashes'].items())
        write('[Independent rebuild](Rebuild-check.json) reproduced all 52 GLBs, five plans and the add-on byte-for-byte without Quayside. Reopened model measurements matched across the five native scenes. Compressed Blender bytes and render encodings may vary between builds.')
    write('## Roads, pavement and interiors')
    for k in ('Hall-Square','Open-Street'):
        d=data['scenes'][k]
        g=d['grid']
        walk=d['walk']
        assert g['cells']==225 and g['road_cells']==104 and g['junctions']==4 and not g['unsupported']
        assert not walk['unreachable']
        write(f"**{k}** has {g['cells']} cells, {g['road_cells']} road cells and four junctions. All {g['support_rays']:,} ground probes found a surface. The largest road joint was {g['highest_road_edge_difference_m']*1000:.1f} mm and the largest pavement joint was {g['highest_walk_joint_difference_m']*1000:.1f} mm. All {len(walk['anchors'])} pedestrian test points connected to the same route.")
    write('The 3 m grid covers 45 × 45 m. A 10 cm raster was sampled from 2.10 m to 0.018 m above the flags, allowing 0.70 m around occupied points. The street loop, paths and hall were tested. These probes are a layout check, with no navigation mesh or game-engine collision data.')
    rows=['| Shop | Sampled entry span | Tested foot pivot in metres | Figures fitting facing south |','|---|---:|---|---:|']
    for k,d in rooms['rooms'].items():
        coords=', '.join(str(v) for v in d['example_position'])
        rows.append(f"| {k} | {d['entrance_intervals_m'][0][2]:.2f} m | ({coords}) | {len(d['figure_tests'])} |")
    write('\n'.join(rows))
    write('Each shop has a furnished ground floor. Horizontal rays through actual glazing found more than a metre of space beyond glass on at least three sides of each shop. The cider workshop opens directly to the street. The door samples describe the model only. The exchange uses the underlying paving as its floor. Four full-stock stand types at 2.53 m wide were checked against the empty hall in each of eight pitches. All 32 comparisons were clear of the structure.')
    write('[Entrance, glazing, placement and pitch checks](Rooms-and-pitches.json)')
    if both:
        shared=read('Shared-street')
        east=read('East-append')
        assert len(shared)==len(east)==2
        probes=sum(t['sample_pairs'] for t in shared)
        step=max(abs(h) for t in shared for h in t['road_to_road_difference_m'])*1000
        assert all(t['cells']==420 and t['road_cells']==178 and not t['missing_samples'] for t in shared)
        assert all(t['blend_reopened'] and t['source_digests_unchanged'] and not t['external_data_libraries'] for t in east.values())
        write(f'Both neighbourhoods were appended to Quayside Block-A, saved in separate temporary files and reopened. The source hashes were unchanged. Moving the east district by 39 m and omitting its 13 western road roots produced an 84 × 45 m pair with 420 occupied cells and one 6 m shared road. Across {probes} probe pairs the largest road joint was {step:.1f} mm. The kerb rises intentionally. The cross-pack views are verification only, since Quayside is a separate product.')
        write('[Shared road](Shared-street.png) · [Closer view](Street-joint.png) · [Measurements](Shared-street.json) · [Append and reopen](East-append.json)')
    else:
        write('This rebuild did not request the optional Quayside cross-pack check. Give rebuild.py the original neighbouring block with --quayside to run it.')
    write('## Stand builder')
    write('Installed the delivered Python file in a disposable Blender profile, enabled its panel, generated a Flower shop stand and disabled the add-on without losing the generated meshes. The stand test covers four defaults, minimum and maximum widths, container counts, full and empty stock, both ends of the shade range, six stripe choices and scale toggles across 40 cases. The 3D cursor placement, stored options, geometry and selected layer intersections were checked. The cases sample the continuous controls at selected values.')
    write('[Installation](Install.json) · [40 parameter cases](Stand-tests.json)')
    write('## Packaging and presentation')
    write(f"The ZIP passed CRC, byte comparison and all {archive['verified_checksums']} internal file hashes. Checked {archive['checked_texts']} English buyer text files, {archive['media_and_file_links']} local link references, {archive['internal_anchors']} anchors and each of the 47 module records. The offline guide loaded in {offline['browser']} at desktop and mobile sizes and without JavaScript. All local images decoded. No external request, missing link or script error was found.")
    write('The packaging check scanned the buyer files and all listing files for absolute home directory paths. It decompressed all five native files for that check. The file browser in the Shading workspace opens at the project directory. The cover retains the rendered pixels without local project metadata.')
    write(f"The {len(media)} storefront images include a 1260 × 1000 cover. Cycles produced {len(rendered['photos'])} scene and product views, {len(rendered['hands'])} grip and diagram frames, and 47 library thumbnails. The guide colour key uses a temporary material overlay to identify the finger groups. All product images use the included geometry.")
    write('[Archive](Archive.json) · [Offline guide](Offline-guide.json) · [Media dimensions](Media.json) · [Render inventory](Rendered.json) · [Rebuild](Source/REBUILD.md) · [Seller observation](Seller-check.md)')
    write('The release is static. No rigs, animation, collision shapes, navigation, baked image maps, working doors or lake landscape are included. The stand builder creates one mesh assembly per use. GLB carries geometry and basic materials. Native lighting, paint variation, cameras and backdrop remain in Blender. No additional engine or external sales workflow was tested.')
    (CHECK/'QA.md').write_text('\n\n'.join(main)+'\n')
    for path in re.findall(r'\]\(([^)]+)\)',(CHECK/'QA.md').read_text()):
        assert (CHECK/path).is_file(),path
    count=sums(CHECK/'SHA256SUMS.txt',BASE)
    print('Delivery checksums',count,'Source files',len(names),'Archive SHA-256',archive['sha256'])
if __name__=='__main__':summary()
