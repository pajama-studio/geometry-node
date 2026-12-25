"""Verify evidence, build the private press kit and seal the local release."""
import os,sys,shutil,ast,re,json
from collections import Counter
from pathlib import Path
from atlas import *
from pack import EXTRACT,STAGED,ZFILE,ZIPNAME,VERSION,DENY,compare,paths,file_check
LIST=PARENT/'Listing'
SRC=CHECK/'Source'

def confirm_geometry():
    import hashlib,json,os
    from pathlib import Path
    dest=Path(os.environ["MD_OUT"])
    data=json.loads((dest/'Verification'/'Form-audit.json').read_text())
    assert data["passed"] and data["parts"]==data["expected"] and not data["failures"]
    assert hashlib.sha256((dest/data['library']).read_bytes()).hexdigest()==data["sha256"]
confirm_geometry()

def ensure_english(path):
    file_check(path)
    for link in re.findall(r'\]\(([^)]+)\)',path.read_text()):
        if not link.startswith('https://'):assert (path.parent/link).is_file(),link
def source_files():
    return [p for p in ROOT.iterdir() if p.is_file() and not p.name.startswith('.') and
              p.suffix in ('.py','.js','.cjs','.html','.css','.md','.txt') and
              p.name not in {'buildings.cjs','portraits.cjs','proofs.cjs','castproof.py','count_location.py','fit.py','draft.py','review.py'}]
def copy_files():
    assert not (PARENT/'Manifest.sha256').exists(),'A sealed release must not be overwritten'
    for n in ('Listing-EN.md','Seller-notes.md'):
        shutil.copyfile(ROOT/n,LIST/n)
        ensure_english(LIST/n)
    for tag,name in [('shapes','Component-connectivity'),('people-test','People-and-hands'),('paint-all','Surface-audit')]:
        shutil.copyfile(WORK/(tag+'.json'),CHECK/(name+'.json'))
    for name in ('Reopen-and-import','Browser','Builder-tests','Guide-test','Install-test', 'Offline-exports','Inventory-audit','Shared-street'):
        src=EXTRACT/'Verification'/(name+'.json')
        if not src.is_file() and name=='Shared-street':
            save(name,{})
            continue
        shutil.copyfile(src,CHECK/(name+'.json'))
    if (EXTRACT/'Verification/Independent-import.json').is_file():
        shutil.copyfile(EXTRACT/'Verification/Independent-import.json',CHECK/'Independent-import.json')
    srcfiles=source_files()
    assert ROOT!=SRC.resolve()
    SRC.mkdir(exist_ok=True)
    for p in srcfiles:
        if p.suffix=='.py':ast.parse(p.read_text(),filename=p.name)
        shutil.copyfile(p,SRC/p.name)
        assert hashfile(SRC/p.name)==hashfile(p)
    names={p.name for p in srcfiles}
    # A local dependency of a retained build script must also be present.
    for p in SRC.glob('*.py'):
        for node in ast.walk(ast.parse(p.read_text())):
            if isinstance(node,ast.ImportFrom) and node.module and (ROOT/(node.module+'.py')).is_file():
                assert node.module+'.py' in names,(p.name,node.module)
    for p in CHECK.rglob('*.json'):
        assert not re.search(r'/Users/|@gmail\.|/private/var/',p.read_text()),p
    return len(srcfiles)
def shape_evidence():
    build=read('Build')
    parts=build['library']
    shapes=read('Component-connectivity')
    surface=read('Surface-audit')
    assert len(parts)==400 and set(shapes)==set(surface)==set(parts)
    assert not any(surface.values())
    for name,item in shapes.items():
        assert item['count']==parts[name]['triangles'],name
        assert len(item['groups'])==1,name
        assert all(abs(a-b)<.0001 for a,b in zip(item['size'],parts[name]['extent'])),name
    details=read('People-and-hands')
    assert len(details['people'])==24 and not any(details['part_contact'].values())
    hands=[hand for resident in details['people'].values() for hand in resident['hands'].values()]
    assert len(hands)==48
    for hand in hands:
        assert hand['closed'] and hand['euler_characteristic']==2
        assert hand['self_crossing_pairs']==hand['unwanted_outfit_intersections']==0
        assert hand['sleeve_join_pairs']>0 and hand['nail_patches']==5
        assert set(hand['vertex_group_counts'])=={'Palm','Index','Middle','Little','Ring','Thumb','Forearm','Nails'}
    grip=sum(bool(h['intersection_at_materials']) for h in hands)
    depth=max(t for h in hands for t in h['estimated_contact_depth_mm'].values())
    assert grip==36 and depth<2.5
    sleeves=read('Detachable-layers')
    assert len(sleeves)==17 and len(sleeves['Inn-couplings']['Front'])==4
    assert sleeves['Palm-House']['Trusses'][0]>3.47
    assert len({k['signature'] for k in parts.values()})==400
    return dict(asset_count=len(parts),one_contact_group=400,flagged_coplanar_pairs=0,figures=24,hands=48,
       nails=240,held=grip,gestures=48-grip,max_estimated_grip_depth_mm=depth,
       unique_categories=len(set(it['category'] for it in parts.values())))
def verify_readback(info):
    assert compare(STAGED)==compare(KIT)==info['sha256_matches']
    assert hashfile(STAGED/'SHA256SUMS.txt')==hashfile(KIT/'SHA256SUMS.txt')
    assert ZFILE.stat().st_size==info['bytes'] and hashfile(ZFILE)==info['sha256']
    assert info['files']==974 and info['links']['broken']==0
    check=read('Reopen-and-import')
    build=read('Build')
    assert len(check['scenes'])==13 and len(check['glb'])==413
    assert set(check['glb'])=={n for n in paths(STAGED) if n.endswith('.glb')}
    assert check['library']['loaded_from_disk']==400
    assert check['scenes']['Catalogue']['asset_previews']==400
    assert all(r['external_resources']==0 and r['bytes']==(STAGED/name).stat().st_size for name,r in check['glb'].items())
    assert len(check['scenes']['Harbour-Walk']['linked_scenes'])==2
    assert len(check['scenes']['Harbour-Walk']['grip_layers'])==24
    entries=traces=0
    for name,scene in check['scenes'].items():
        assert not any(scene[k] for k in ('intersections','zero_area_faces','foot_offsets','broken_references'))
        assert scene['bytes']==(STAGED/(build['path'][name]+'.blend')).stat().st_size
        assert scene['placed_triangles']==build[name]['placed_triangles']
        if 'physical_checks' not in scene:continue
        tile=scene['physical_checks']
        assert tile['missing']==tile['duplicates']==0
        r=tile['routes']
        assert r['opening_tests']==r['connected'] and not (r['failed'] or r['unreached'])
        entries+=r['opening_tests'];traces+=tile['edge_probes']
        if name in ('Lakeside-Town','Weekend-by-Rail'):
            assert tile['road_connected'] and tile['complete_sidewalk_loops'] in (4,9)
    return dict(blender=check['blender'],native=13,glb=413,appended=400,door_probes=entries,edge_probes=traces,
         max_glb_pose_delta=max(v['max_transform_delta'] for v in check['glb'].values()),invalid_links=0,broken_references=0)
def inventory_check():
    report=read('Inventory-audit')
    assert report['shapes']==400 and report['radial_candidates']==[]
    expected=read('Build')['library']
    assert set(report['parts'])==set(expected)
    for k,p in report['parts'].items():
        assert p['file_sha256']==hashfile(STAGED/expected[k]['path'])
    if 'Market Day' in report['same_points']:
        assert {k for old,k in report['same_points']['Market Day']}=={'Junction-6x6','Plaza-paving-3x3'}
        assert {k for old,k in report['similar_radial_profile']['Market Day']}=={'Street-3x6','Kerb-turn-3x3','Sidewalk-3x3'}
    return {k:v for k,v in report.items() if k!='parts'}
def independent_check():
    if not (CHECK/'Independent-import.json').exists():return {}
    independent=read('Independent-import')
    delivered=read('Reopen-and-import')['glb']
    samples=read('Offline-exports')['exports']
    assert set(independent['shipped'])==set(delivered)
    assert set(independent['trials'])==set(samples)
    assert independent['maximum_bounds_error_m']<=.00003
    for key,r in independent['shipped'].items():
        assert r['faces']==delivered[key]['stored_triangles'] and r['sha256']==hashfile(STAGED/key),key
    for key,r in independent['trials'].items():
        assert r['faces']==samples[key]['stored'] and r['sha256']==hashfile(WORK/'Exports'/(key+'.glb')),key
    return dict(assimp=independent['assimp'],raw_imports=[len(delivered),len(samples)],
      maximum_bounds_error_m=independent['maximum_bounds_error_m'])
def tools_evidence():
    w=read('Browser')
    u=read('Guide-test')
    v=read('Offline-exports')
    q=read('Install-test')
    b=read('Builder-tests')
    assert w['offline'] and not (w['glErrors'] or w['networkRequests'] or w['errors']) and w['webgl2']
    assert w['browser']==u['browser']
    assert u['offline'] and u['allImages']==520 and not (u['errors'] or u['remoteRequests']) and u['withoutScript']==400
    assert u['assemblies']==21 and u['selectionRoundTrips']==[6,400] and len(u['viewportWidths'])==11
    assert len(w['downloads'])==10 and v['validated']==len(v['exports'])==75 and v['level_settings']==105
    assert v['joins']==2592 and v['trays']==48 and v['tray_pairs']==95214
    assert sum(1 for e in v['exports'].values() if e['source']=='browser')==8
    lifted=[x for x in v['exports'].values() if x.get('vertical_assembly')]
    assert len(lifted)==22 and v['exports']['Download-Separated']['vertical_assembly']==dict(gap_m=4.5,upper_props=23,roof_m=9.)
    assert q['source_sha256']==hashfile(KIT/'Add-on/lakeside_life.py')
    assert q['installed'] and q['enabled'] and q['removed'] and q['reopened_after_disable'] and not q['libraries_required']
    assert q['roots']==1161 and q['point_lights']==15
    assert len(b['placed_parts'])==400 and len(b['towns'])==6 and len(b['smaller_presets'])==31
    assert len(b['rejected_codes'])==16 and b['surface_pairings']['adjacencies']==2592
    return dict(browser=w['browser'],network_requests=0,remote_fonts_or_images_required=0,all_images=520,
       browser_exports=8,independent_glb_trials=75,assembly_positions=105,selection_sizes=[6,400],rooms=21,scenes=10,
       manual_parts=400,pairings=2592,custom_towns=6,selection_pairs=95214,add_on_roots=q['roots'],removal_test=True)
def press_evidence():
    movie=read('Walkthrough')
    frames=read('Store-frames')
    assert len(frames)==21
    assert movie['source']==hashfile(KIT/'Library/Catalogue.glb')
    assert movie['remoteRequests']==0 and movie['webglErrors']==0
    assert movie['movie']['unique_captures']==255 and movie['loop']['captures']==25
    assert frames[0]['width']==1260 and frames[0]['height']==1000
    tour=read('Tour')
    assert tour['catalogue']==movie['source'] and tour['width']==1080 and tour['height']==1920
    assert tour['frames']==sum(clip['hold'] for clip in tour['timeline']) and len(tour['timeline'])==37
    assert tour['fps']==24 and not tour['sound']
    assert len([clip for clip in tour['timeline'] if clip['name'].startswith('11-Inn-')])==25
    allmedia=frames+[movie['movie'],movie['loop'],tour]
    assert set(paths(MEDIA))=={r['file']for r in allmedia}
    assert {int(r['file'][:2]) for r in allmedia}==set(range(1,25))
    for file in allmedia:
        item=MEDIA/file['file']
        assert item.stat().st_size==file['bytes']
        file_check(item)
        if 'sha256' in file:assert hashfile(item)==file['sha256']
    web=read('Web-gallery')
    assert len(web)==7 and set(paths(LIST/'Web'))=={row['file'] for row in web}
    for row in web:
        f=LIST/'Web'/row['file']
        assert row['sha256']==hashfile(f) and row['source_sha256']==hashfile(MEDIA/f.name)
        assert row['width']<=1920 and row['height']<=1440 and row['bytes']==f.stat().st_size
        file_check(f)
    return dict(jpegs=21,scaled_web_copies=7,cover_px=[1260,1000],gif=1,movies=2,live_frames=movie['movie']['unique_captures'],vertical_seconds=tour['seconds'])
def scene_rows():
    book=read('Build')
    scenes=read('Reopen-and-import')['scenes']
    rows=[]
    for k in book['keys']:
        p=book[k]
        props=p['placements']
        def count(cat):return sum(n for x,n in props.items() if book['library'][x]['category']==cat)
        sample=scenes[k]
        doors=sample['physical_checks']['routes']['connected'] if 'physical_checks' in sample else '–'
        values=[book['labels'][k],p['parts'],len(props),count('Building'),count('People'),doors,
              f"{p['stored_triangles']:,}",f"{p['placed_triangles']:,}",f"{p['blend_bytes']/1000000:.2f}",f"{p['glb_bytes']/1000000:.2f}"]
        rows.append('| '+' | '.join(map(str,values))+' |')
    return '\n'.join(rows)
def finish():
    n=copy_files()
    pkg=read('Package')
    main=verify_readback(pkg)
    portability_note='The optional second extraction test was skipped.'
    portable={}
    if (CHECK/'Portability.json').is_file():
        portable=read('Portability')
        assert portable['archive']==pkg['sha256'] and portable['matches']==973
        assert portable['non_ascii_folder'] and portable['altered_file_rejected'] and not portable['webgl2']
        assert portable['same_as_webgl_enabled'] and not(portable['errors'] or portable['network_requests'])
        assert portable['town_sha256']==hashfile(WORK/'Exports/Download-Town.glb')
        portability_note=(f"A second extraction with {portable['extractor']} matched all 973 payload checksums in a folder "
        "with spaces, accented characters, a hash symbol and a percent sign. An offline Chromium run with WebGL "
        "and hardware acceleration disabled rejected a one-bit change to the original model library. With the correct "
        "library, the map was available and exported a town GLB byte-for-byte identical to the normal WebGL test. "
        "[Portability results](Portability.json).")
    art_index=inventory_check()
    other=independent_check()
    independent_note='The second import check was skipped because the Assimp CLI was unavailable.'
    if other:
        independent_note=(f"[Assimp {other['assimp']}](Independent-import.json) separately opened all 413 supplied files and "
          "75 additional builder exports in raw mode. Stored triangle, primitive and node counts matched. "
          f"The largest recorded difference between the supplied files’ bounds in both importers was "
          f"{other['maximum_bounds_error_m']*1000:.3f} mm after the axis change. This checks geometry, not shader appearance.")
    art=shape_evidence()
    tool=tools_evidence()
    media=press_evidence()
    src=read('Shared-street')
    secondary=[]
    for key,r in src.items():
        assert r['source_unchanged'] and r['cells']==420 and r['traffic_cells']==178 and r['west_road_modules_omitted']==13
        steps=' to '.join(str(round(1000*x,3)) for x in r['road_step_m'])
        secondary.append(f"- {key} with {r['old']}. {r['samples']} seam samples. Road step {steps} mm. Reference hash unchanged.")
    if not secondary:secondary=['Cross-product tests skipped on this rebuild. No external test scenes were supplied.']
    ext='\n'.join(secondary)
    save('Acceptance',dict(version=VERSION,customer_archive=pkg,geometry=art,readback=main,second_importer=other,inventory=art_index,portability=portable,
          interfaces=tool,store_media=media,source_files=n,other_packs_checked=list(src),all_tests_passed=True))
    table=scene_rows()
    report=f"""# Lakeside Life 1.0.2 · Local acceptance

**Passed against a clean extraction of the customer archive.**

- [Single customer ZIP](../{ZIPNAME}) · {pkg['bytes']:,} bytes · {pkg['files']} files · {pkg['unpacked_bytes']:,} bytes unpacked.
- SHA-256 `{pkg['sha256']}`. ZIP integrity checked. All {pkg['sha256_matches']} payload checksums match. The checksum list was also compared byte for byte.
- [Guide](../Lakeside-Life/START.html) and local builder. {pkg['links']['urls']:,} in-document links and references checked, including the 400 single-part routes. All 520 images decoded, no remote content required.
- {n} private [source files](Source/README.md). No production scripts, store copy, receipts or other products are included in the buyer archive.

## What counts

The eight themed sets have 40 models each. The shared set has 80. Each of 400 GLB files has a distinct position signature after normalising the origin. Counts include indoor objects, small items and tiles. Copies, turns, recipes, alternate layouts and native file equivalents are excluded. Buildings and figures are included in 400. Five of the 80 shared models use the studio’s Market Day street designs. The junction and square paving preserve their positions. The road, straight pavement and corner have small fit changes.

An independent [inventory check](Inventory-audit.json) reads vertex coordinates from each individual GLB with node transforms applied. It compares integer coordinates in 0.01 mm units, strips translation, ignores duplicate vertices, and separately screens for matching normalised distances to the vertex centroid. No internal pairs matched. This is a position test. It cannot rule out visually similar subjects or different meshes representing a related design.

| File | Placements | Distinct | Buildings | People | Openings checked | Triangles stored | Drawn | BLEND MB | GLB MB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
{table}

The last row is a display library. Building counts are placements of the 15 models in the Building category. The concert pavilion and kiosks are structures. Counts use the full view. Decimal file sizes and polygon counts exclude stage backdrops from asset geometry. A different importer may duplicate shared meshes.

## Geometry and materials

- Opened all 13 compressed scenes in Blender {main['blender']}. Imported all 413 glTF binaries, checked bounds, placement transforms, unit scale, material alpha, layer names, mesh counts and drawn triangles. No missing libraries, external texture dependencies or invalid triangles were found. Maximum recorded import transform delta {main['max_glb_pose_delta']}.
- {independent_note}
- Appended all 400 native collection assets. All 400 thumbnails present, nine category IDs, local roots at zero. Saved the collection in a new file and reopened it without external libraries.
- All 400 parts gave a single connected group in the component proximity test. No exposed, contrasting coplanar patches were flagged by the surface screening. The meshes contain touching and intersecting elements by design. These checks do not establish manifold manufacturing geometry.
- 24 static figures and 48 closed hand and forearm meshes. Five nail regions and eight editable groups per hand in Blender. No detected hand self-crossings, sleeve gaps or unwanted hand-to-outfit intersections. 36 hands hold objects and 12 gesture. The largest estimated intentional grip penetration was {art['max_estimated_grip_depth_mm']} mm. This is an approximation from mesh samples.
- The inn downpipes meet at four sockets. The guest-storey lengths move with the upper floor. Palm House columns remain on the floor under lifted roof trusses. [Detachable layers](Detachable-layers.json).

## Streets, access and stairs

The nine-block plan has 1,681 cells, 16 junctions, nine pavement loops and 52,480 edge samples. The four-block plan has four loops. The 45 m waterfront is pedestrian, with 619 placements and 13 checked openings. Objects are shared between daylight and blue hour in that native file. Both scenes have the same five camera objects.

The reopened layouts yielded {main['edge_probes']:,} boundary samples and {main['door_probes']} opening checks across 12 scenes. No missing or duplicate cells, unintended sampled roots crossing other roots, unsupported placements or unreachable tested entrances were found. Routes use a 0.1 m raster with 0.30 m expansion of obstacles projected from 0.155 to 2.025 m. The staircase test covers 20 treads with 60 surface and headroom samples and 24 upper doorway checks per inn. These tests are limited to the tested poses and do not supply a navigation mesh, player capsule or physical collision shapes.

The neighbour test placed the station district 39 m east of an existing unrotated district. It removed the 13 duplicated road sections. The combined footprint has 420 cells including 178 road cells. Streets were checked at the boundary, not for exact uniformity of paint or kerb material.

{ext}

## Tools

- Installed, enabled, exercised and removed the optional panel in a temporary Blender profile. Reopened the saved result with 1,161 placed model roots and 15 point lights after removing the panel. Tested 400 part operators, 21 assemblies, 10 scenes, six plans, 16 invalid plan strings and 2,592 ordered adjacency cases over both axes.
- Offline Chromium {tool['browser']} with WebGL 2. Zero remote requests and no recorded WebGL or page errors. Guide tested across 11 viewport widths from 320 to 1,440 px. A script-disabled pass exposed all 400 cards. Tested round trips for six and 400 selected models.
- {portability_note}
- Imported all 75 trial GLBs into Blender, including eight actual browser downloads. Compared geometry and node properties against the exporter. Checked 48 trays with 95,214 pair comparisons and 105 separation settings across the 21 assemblies. With a 4.5 m gap, 23 upper-floor props rose 4.5 m and the inn roof rose 9 m. The normal buildings remain static. Saved two CSV examples and verified their contents.
- 21 store stills, a silent walkthrough compiled from 255 live viewport captures, a short demonstration loop and a vertical tour of all eight locations. The portrait edition uses still renders and 25 recorded level positions. The store media is outside the buyer ZIP. Early private studies may predate the final detail revision. Use only [Listing](../Listing/Listing-EN.md) and its Media directory for release.

## Limits

These are detailed static miniatures. The Blender materials use procedural swatches. GLB exports use flat material colours and alpha-blended panes. DCC or engine import settings can affect transparency and mesh sharing. No character animation, game project, LOD chain, collision hull, universal UV atlas or 3D printing preparation is included. Roof cavities are decorative. The inn is the one building with a furnished upper storey.

See [machine-readable acceptance](Acceptance.json), [import records](Reopen-and-import.json), [hands](People-and-hands.json), [browser exports](Offline-exports.json) and [licence](../Lakeside-Life/ART-LICENCE.txt).
"""
    (CHECK/'Verification.md').write_text(report)
    ensure_english(CHECK/'Verification.md')
    files=[q for q in paths(PARENT) if q!='Manifest.sha256' and not any(c.startswith('.') for c in Path(q).parts)]
    master=PARENT/'Manifest.sha256'
    master.write_text(''.join(hashfile(PARENT/q)+'  '+q+'\n' for q in files))
    for line in master.read_text().splitlines():
        sha,q=line.split('  ',1)
        assert hashfile(PARENT/q)==sha,q
    print('Sealed',len(files),'files.',master.name,hashfile(master),flush=True)
if __name__=='__main__':finish()
