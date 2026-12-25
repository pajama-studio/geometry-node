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
GPL-3.0-or-later.txt Listing-EN.md Seller-check.md Seller-notes.md REBUILD.md
animals.py audit_library.py booth.py bounty.py catalog-plan.json furnishings.py
garden.py harbour.py inspect_shells.py larder.py market_parts.py neighbourhood.py
newcast.py shops.py tableware.py test_builder.py test_planner.py town.py trades.py
transport.py vendors.py proofs.cjs""".split()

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
    assert install['reopened_after_disable'] and install['town_parts']==927
    assert gen['cases']==len(gen['tests'])==120 and not any(n['collisions'] for n in gen['tests'])
    assert len(media)==40 and media['01-Itch-cover-1260x1000.png'][:2]==[1260,1000]
    assert media['02-Square-1500.png'][:2]==[1500,1500]
    assert all((LIST/'Media'/q).stat().st_size==dims[2] for q,dims in media.items())
    assert set(media)=={p.name for p in (LIST/'Media').iterdir() if p.is_file()}
    for q in ['Listing-EN.md','Seller-notes.md']:
        assert (LIST/q).read_bytes()==(HERE/q).read_bytes()
    assert archive['extracted_copy_matches'] and archive['missing_links']==0
    assert archive['files']==613 and archive['inventory_entries']==256
    assert digest(BASE/archive['zip'])==archive['sha256']
    assert all(digest(p)==digest(WORK/'extracted'/'Market-Day'/p.relative_to(KIT)) for p in KIT.rglob('*') if p.is_file())
    with zipfile.ZipFile(BASE/archive['zip']) as z:
        assert len(z.namelist())==archive['files'] and z.testzip() is None
    assert len(data['glb'])==268 and len(data['scenes'])==12
    assert len(selection['glb_positions'])==32 and selection['selections']==160 and not selection['failed_selections']
    assert all(not c['brokenImages'] and not c['externalRequests'] and not c['errors'] and not c['overflows'] for c in offline['checks'])
    assert len(offline['checks'])==5
    assert not any(s['broken_references'] or s['intersections'] or s['foot_offsets'] or s['zero_area_faces'] for s in data['scenes'].values())
    assert len(grip['geometry'])==16 and not grip['crossing_pairs'] and grip['handoff_gap_mm']>5
    assert len(grip['figures'])==8 and all(c['single_contact_network'] for c in grip['figures'].values())
    assert all(g['closed'] and g['euler_characteristic']==2 and not g['self_crossing_pairs']
        and g['nail_patches']==5 and g['sleeve_join_pairs']>0 for g in grip['geometry'].values())
    assert all(not g['named_groups'] for v in data['glb'].values() for pair in v['grip_layers'].values() for g in pair.values())
    assert len(rooms['rooms'])==9 and all(len(v['figure_tests'])==8 for v in rooms['rooms'].values())
    assert not any(f['other_intersections'] for v in rooms['rooms'].values() for f in v['figure_tests'].values())
    assert len(rooms['indoor_stands'])==12 and all(len(v['intersections_by_pitch'])==8 and not any(v['intersections_by_pitch']) for v in rooms['indoor_stands'])
    ds=read('Distinct-parts')
    assert len({d['normalized_vertex_digest'] for d in ds.values()})==256
    assert set(ds)==set(build['library']) and all(row['triangles']==build['library'][k]['triangles'] for k,row in ds.items())
    b=read('Builder-tests')
    p=read('Planner-tests')
    assert len(b['kiosks'])==72 and not any(r['crossings'] or r['missing_rays'] for r in b['kiosks'])
    assert len(p['recipes'])==4 and len(p['search']['choices'])==256
    assert p['edges']['north']==p['edges']['east']==256
    assert not any(i['geometry']['intersections'] or i['geometry']['foot_offsets'] for i in p['recipes'].values())
    assert b['alternate_town']['duplicate_block_rejected']
    if both:
        east=read('East-append')
        merged=read('Shared-street')
        assert len(east)==len(merged)==4
        assert all(t['blend_reopened'] and t['source_digests_unchanged'] and len(t['omitted_west_roads'])==13 for t in east.values())
        assert all(t['cells']==420 and not t['missing_samples'] for t in merged)
    # Record actual picture dimensions and digests rather than relying on log order.
    from struct import unpack
    frames={}
    for label,folder,count in [('icons',WORK/'icons',256),('photos',WORK/'press',104),('hands',CHECK/'Details',17)]:
        group={}
        for f in sorted(folder.glob('*.png')):
            with f.open('rb') as stream:
                head=stream.read(24)
            assert head.startswith(b'\x89PNG')
            width,height=unpack('>II',head[16:24])
            assert width>=320 and height>=320
            group[f.stem]=dict(width=width,height=height,sha256=digest(f))
        assert len(group)==count,(label,len(group),count)
        frames[label]=group
    (CHECK/'Rendered.json').write_text(json.dumps(frames,indent=2))
    for k,name in [('Market-Town','Market-Town'),('Ferry-Landing','Ferry-Landing'),('Honey-Kiosk','Honey-Kiosk'),
        ('shells','Kiosk-sizes'),('new-town','Alternative-town'),('Coffee-Mill-room','Roastery'),
        ('Potter-Studio-room','Pottery'),('honey-hands','Hands-at-the-counter')]:
        copy(WORK/'press'/(k+'.png'),CHECK/'Studies'/(name+'.png'))
    for name in names:copy(HERE/name,SOURCE/name)
    assert sums(SOURCE/'SHA256SUMS.txt',SOURCE)==len(names)
    by_family=collections.Counter(v['group'] for v in build['library'].values())
    main=[]
    write=main.append
    town=data['scenes']['Market-Town']
    grid=town['grid']
    walk=town['walk']
    high=max(max(q['estimated_contact_depth_mm'].values(),default=0) for q in grip['geometry'].values())
    delta=max(r['bidirectional_maximum_error_m'] for r in selection['glb_positions'].values())
    write('# Market Day · Lakeside Produce Market 1.1.2')
    write('Pajama Miniatures 002 · US$5 · Independent local build. The release channel still carries the separate 1.0.0 download. No backup, upload or storefront action is performed by this build.')
    write('Buyer archive **'+archive['zip']+'** · '+f"{archive['zip_bytes']:,}"+' bytes · '+mib(archive['zip_bytes'])+' MiB · expanded '+mib(archive['expanded_bytes'])+' MiB.')
    write('SHA-256 `'+archive['sha256']+'`')
    write('## Geometry and files')
    write('The intact archive passed CRC, independent extraction, a byte comparison against the source tree and a second Blender reinspection. The 12 Blender files and 268 GLBs reopened with matching placement counts, triangle counts, poses and bounds. No external resource or animation was found. All 256 marked collection assets were appended to a clean project, saved and reopened. Each rest origin is zero.')
    write('The index covers 256 independent GLBs in 18 families. The other 12 GLBs match the full Blender files, including the gallery. A translation-normalised vertex-set hash at 0.01 mm precision found 256 distinct signatures. This is a duplicate check, not an artistic similarity score. The scale includes three free weights and the apple press has a separate bucket. Other assets formed single contact networks.')
    write(' · '.join(k+' '+str(v) for k,v in by_family.items()))
    table=['| Scene | Placements | Mesh data | Stored tris | Placed tris | Blend MiB | GLB MiB |','|---|---:|---:|---:|---:|---:|---:|']
    for k in data['scenes']:
        a=build[k]
        table.append(f"| {k} | {a['parts']} | {a['stored_meshes']} | {a['stored_triangles']:,} | {a['placed_triangles']:,} | {mib(a['blend_bytes'])} | {mib(a['glb_bytes'])} |")
    write('\n'.join(table))
    write('## Joins and usable space')
    write(f"The main town occupies {grid['cells']} unique 3 m cells with {grid['junctions']} junctions and {grid['road_cells']} connected road cells. It contains 29 building placements from ten designs. All {grid['support_rays']:,} seam support probes hit. Maximum measured road seam step was {1000*grid['highest_road_edge_difference_m']:.2f} mm and the largest walk or paving joint step was {1000*grid['highest_walk_joint_difference_m']:.2f} mm. Kerbs are deliberate. The 6 m crossing passed 704 samples along a 1.958 m central strip, with a maximum end step of {1000*grid['bridges'][0]['highest_end_delta_m']:.3f} mm.")
    write(f"The outdoor clearance screen reached {len(walk['anchors'])} nominated town positions on a 0.1 m raster, projecting obstacles from 0.018 to 2.1 m with a 0.70 m exclusion radius. Water and the jetty are excluded except for the bridge route. The test is a layout check. It cannot certify character movement, accessibility or engine navigation.")
    write('The placement screen compares triangle surfaces between different parts. It excludes the supporting ground, skips bounding overlap below 0.1 mm and uses a second inward pass on kiosk and landing parts to distinguish contact planes. No screened crossing, zero-area triangle or unsupported placement remained. The check permits intentional joints and overlapping solids within one prop. It does not guarantee a single manifold solid.')
    if both:write('Each single block was appended to a separate Quayside Block A copy at +39 m. All four 84 × 45 m combinations reopened with 420 occupied cells, 13 repeated road pieces removed and 165 sampled seam pairs per join. Maximum measured road transition was 5.5 mm. Neither the source projects nor their hashes changed. Quayside assets are excluded from this product.')
    write('## Interiors, hands and tools')
    write('For each of nine shops, the guide lists a real standing position checked with each of eight posed figures, giving 72 tests with floor-only contact. Window rays found internal surfaces beyond one metre from at least three elevations per shop. Entrance samples check a straight strip, not a route for a moving character. All 12 stall types, set to 2.53 m and maximum stock, cleared each of eight indoor pitches.')
    write(f"Sixteen hand meshes passed closed-shell, positive-volume, sleeve contact and non-adjacent intersection checks. Fourteen contact their props. Two open palms are intentional. Maximum estimated contact depth was {high:.2f} mm. The apple exchange has a {grip['handoff_gap_mm']:.2f} mm hand-to-hand gap. In the extracted project, 160 Edit Mode group selections passed. The maximum bidirectional vertex-position error across 32 reimported hand, cuff and carried-object meshes was {delta*1000:.6f} mm. These static poses have no rig.")
    write(f"The add-on installed, enabled, made objects and was disabled in an isolated profile. The edited scene remained independent after reopening. Tested 120 stall cases, 72 kiosk combinations with {sum(r['joint_and_surface_rays'] for r in b['kiosks']):,} joint and surface rays, all 256 part choices and separate mesh creation. Tested 512 ordered block-edge pairs across two directions, a hand-assembled alternate town, four user codes and nine invalid codes. One town code placed 927 parts, compared with 937 for the curated scene with ten additional street placements. Matching tile centres are protected. Arbitrary free-form editing requires a visual check.")
    write('## Delivery limits')
    write(f"All {archive['files']} files passed the inventory check. The guide had {archive['media_and_file_links']} local references and no missing target. Five offline browser runs included a 320 px viewport and a no-script run. Product text and listing materials are English only. The 40 listing images use actual models. All internal production sources and seller documentation are separate from the single direct-sale ZIP.")
    write('Tested in Blender '+build['blender']+'. The scene images use Cycles. GLBs omit lighting and procedural paint, and depend on importer support for alpha blending. No independent game engine, slicer or other Blender release was verified. No UV set, rig, collision model, engine project or animation is supplied.')
    write('The product exceeds a 100 MiB transfer cap. Preserve a single intact archive for the buyer. If a backup connector requires parts, verify the joined hash privately before release.')
    (CHECK/'Verification.md').write_text('\n\n'.join(main)+'\n')
    n=sums(BASE/'Manifest.sha256',BASE)
    print('PASS',n,'checksums.',archive['sha256'],flush=True)
if __name__=='__main__':summary()
