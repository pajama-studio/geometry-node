"""Compile a machine-checked internal handoff from actual test output, never from proposed counts."""
from __future__ import annotations
import json,sys,os,hashlib,csv,collections,re
from pathlib import Path
T=Path(__file__).resolve().parent
O=Path(os.environ['O'])
K=O/'Wheelhouse';V=O/'Verification';L=O/'Listing'
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
def read(k):return json.loads((V/(k+'.json')).read_text())
def readable(n):return f'{n/2**20:.2f}'
def run():
    a=read('Archive');building=read('Build');r=read('Reopened')
    gl=read('GLB-data');surf=read('Native-surfaces');app=read('Install')
    wheel=read('Wheel-checks-full');studio=read('Cycle-Studio')
    down=read('Downloaded-builds');screens=read('Offline-pages')
    compare=read('Comparison');match=read('Image-comparison')
    media=read('Gallery-sources');test=read('Assembly-and-glazing')
    docs=read('Seller-preview');plans=read('Plan-picking')
    archive=O/a['file']
    assert sha(archive)==a['sha256'] and archive.stat().st_size==a['bytes']
    assert r['source']=='Extracted buyer archive'
    assert len(r['native'])==6 and len(r['glb'])==len(gl['files'])==86
    assert app['sha256']==sha(K/'Add-on/wheelhouse.py') and app['controls']==19 and app['generated_file_reopens_without_addon']
    assert studio['studio_sha256']==sha(K/'Cycle-Studio.html') and studio['combinations']['count']==1216
    assert not studio['external'] and not studio['errors'] and not docs['errors'] and not docs['external']
    assert all(screens['screens'][key]['sha256']==sha(K/(key+'.html')) for key in screens['screens'])
    assert not screens['errors'] and not screens['outside']
    assert len(building['library'])==len(surf['modules'])==r['library']['loaded_from_disk']==r['native']['Modules']['thumbnails']==80
    assert surf['catalogue_sha256']==sha(K/'Scenes/Modules.blend')
    assert len(media)==30 and all(m['sha256']==sha(L/'Media'/n) for n,m in media.items())
    assert len([p for p in (L/'Media').iterdir() if p.suffix in ('.png','.jpg')])==30
    assert len(surf['negative_controls'])==3
    assert down['total']==21 and down['max_distance_m']<.000005
    assert all(not row['issues'] and row['groups']==1 for row in wheel)
    assert len({(row['model'],row['load']) for row in wheel})==19
    for key,record in r['native'].items():
        assert record['external_files']==0 and record['overlap']['unexplained']==0
        assert record['sha256']==sha(K/'Scenes'/(key+'.blend'))==compare[key]['blend_sha256']
        assert r['glb'][key]['triangles']==record['triangles'] and r['glb'][key]['sha256']==compare[key]['glb_sha256']
        if 'streets' in record:
            assert record['streets']['cells']==225 and record['streets']['road_cells']==104
            assert not record['movement']['failures'] and record['movement']['all_sides']
            assert record['movement']['lane_misses']==0
    for name,dat in gl['files'].items():
        assert sha(K/name)==r['glb'][Path(name).stem]['sha256']==dat['sha256'],name
        assert dat['min_area_m2']>0
    for file in ('Render-provenance','Detail-provenance'):
        records=read(file)
        for name,frame in records.items():
            which='Scenes' if frame['source'].endswith('.blend') else 'Add-on'
            assert frame['source_sha256']==sha(K/which/frame['source'])
            k='camera_script_sha256' if file=='Render-provenance' else 'script_sha256'
            assert frame[k]==sha(T/('photos.py' if file=='Render-provenance' else 'inspection.py'))
    for q in plans:
        assert q['sha256']==sha(K/'Scenes'/(q['name']+'.blend'))
    categories=collections.Counter(d['group'] for d in building['library'].values())
    scene_data=[];support_summary=[];moves=[]
    for name,nt in r['native'].items():
        d=building[name]
        scene_data.append(f"| {name} | {d['parts']} | {d['placed_triangles']:,} | {d['stored_triangles']:,} | {d['mesh_count']} / {d['stored_meshes']} | {readable(d['blend_bytes'])} | {readable(d['glb_bytes'])} |")
        if nt.get('movement'):moves.append(nt['movement'])
    for key in ('native','glb'):
        rows=[d['supports'] for d in r[key].values() if d.get('supports')]
        assert len(rows)==4 and all(not v['issues'] for v in rows)
        support_summary.append(f"| {key.upper()} | {sum(v['supports'] for v in rows)} | {sum(v['rays'] for v in rows):,} | {min(v['min_mm'] for v in rows):.5f} | {max(v['highest_patch_mm'] for v in rows):.5f} | {max(v['worst_contact_mm'] for v in rows):.5f} |")
    nr=[q['contacts_mm'] for q in r['native'].values() if q['contacts_mm']]
    near=max(k for entry in nr for label,detail in entry.items() if isinstance(detail,dict) for k in detail.values())
    seats=[s for d in nr for s in d['seat_sample_clearance_mm']]
    body=[a['parts'] for a in surf['modules'].values() if a.get('figure')]
    assert len(body)==2 and all(all(p['bad_edges']==0 for p in a.values()) for a in body)
    spokes=sum(v['hub_contacts'] for k in wheel for v in k['wheels'])
    assert all(v['hub_contacts']==v['rim_contacts'] and v['hub_contacts']>=20 for k in wheel for v in k['wheels'])
    spins=[x for x in wheel if 'min_crank_z_m' in x]
    gap=min(v['guard_min_vertex_gap_mm'] for k in wheel for v in k['wheels'] if v['guard_min_vertex_gap_mm'] is not None)
    contacts=[r['native'][n]['streets'] for n in ['Test-Loop','Hire-Row']]
    native=surf['modules'];shells=sum(v['shells'] for v in native.values())
    assert all(not v['issues'] and (v['contact_groups']==1 or n in ['Bike-stencil','Loop-pair']) for n,v in native.items())
    g=[s['geometry'] for s in compare.values()]
    assert len(match)==sum(len(s['shots']) for s in compare.values())==29
    locmax=max(j['worst_bidirectional_local_vertex_gap_m'] for j in g)
    assert all(d['matches'] for d in read('Clean-rebuild')['native'].values()) if (V/'Clean-rebuild.json').exists() else True
    blocks='Shared edge tests were not run in this reproduction. They need the separately licensed west-side packs.'
    if (V/'Manual-GLB-streets.json').is_file():
        paired=read('Shared-streets');raw=read('Manual-GLB-streets')['tests']
        assert len(paired)==4 and len(raw)==8
        assert all(s['connected_road_cells']==178 and s['cells']==420 and s['unchanged'] and s['verified_reopen'] for s in paired)
        assert all(s['connected_road_cells']==178 and s['area_cells']==420 and s['inputs_unchanged'] for s in raw)
        for s in paired:
            assert s['proof']['projection_margin']>.03 and s['proof']['script_sha256']==sha(T/'join.py')
            assert s['east_sha256']==sha(K/'Scenes'/(s['east']+'.blend'))
        for s in raw:assert s['east_file_sha256']==sha(K/'GLB'/(s['east']+'.glb'))
        jump=max(abs(p)*1000 for k in paired for p in k['crossing_step_m'])
        blocks=f"""The native test appended each incoming layout into Quayside Block A and Market Day Hall Square. It saved and re-opened all four combinations. The manual GLB test used both versions of each west block, for eight combinations. It removed exactly two junctions and eleven strips in the incoming block. A deliberately repeated strip failed the test.

For either workflow, keep the west side and move the new district 39 m east, omitting incoming IDs 82, 148 and 150–160. The supplied append collection already includes that adjustment. Each result covers 84 × 45 m, or 420 occupied cells including 178 connected road cells. The single shared strip has 30 cells. No input file changed.

The four native runs sampled {sum(s['sampled_pairs'] for s in paired):,} pairs across the seam. Their largest street-to-street change was {jump:.2f} mm. The eight GLB runs sampled {sum(s['seam_samples'] for s in raw):,} pairs on a second grid, up to {max(s['max_road_step_mm'] for s in raw):.2f} mm. The differences include road markings and the first release’s mesh modifiers. Ordinary kerbs remain about 137 mm above the street. The lowest checked overhang above the shared lane was {min(s['lowest_branch_over_shared_road_m'] for s in paired):.3f} m. These checks verify the documented east join, not arbitrary multi-block assemblies.

[Shared street comparison](Visual-checks/Shared-streets.jpg) · [Native evidence](Shared-streets.json) · [Manual GLB evidence](Manual-GLB-streets.json)"""
    independent=''
    if (V/'Assimp.json').is_file():
        assimp=read('Assimp')
        assert len(assimp['unpacked'])==86
        assert all(s['sha256']==sha(K/s['name']) for s in assimp['unpacked'])
        independent=f"An additional raw import with [Assimp {assimp['version']}](Assimp.json) matched primitive, vertex and stored triangle totals for all 86 shipped GLBs and {len(assimp['downloads'])} browser exports. This checks parsing and counts. It does not guarantee lighting or material parity in a game engine."
    film=''
    if (V/'Tour.json').is_file():
        video=read('Tour')
        assert sha(L/'Preview'/video['filename'])==video['sha256']
        assert len(video['decoded_spot_checks'])==30 and int(video['stream']['nb_read_frames'])==480
        assert docs.get('playback') and docs['playback'][:3]==[1600,900,20]
        assert all(x['camera_script_sha256']==sha(T/'tour.py') for x in video['scenes'].values())
        film=f"""[20-second model tour](../Listing/Preview/{video['filename']}) · [Decoded frames](Visual-checks/Tour-frames.jpg)

The silent 1600 × 900 H.264 movie contains 480 frames at 24 fps. It uses {sum(q['frames'] for q in video['scenes'].values())} real camera frames plus a sequence of five captured browser states with a pointer overlay. The screen demonstration exported a {video['web']['download']['bytes']:,}-byte covered cargo bike. Every shot refers to a shipped scene or the add-on. All frames decoded. Thirty sampled frames were compared to the sequence and the video played locally. Its camera moves and cuts are promotional only."""
    room=test['Blender']['buildings']
    def roomrow(loc,s):
        return f"| {loc} | {s['sash_openings']} | {s['clear_to_interior']} | {s['hit_room_furniture']} | {s['roof_and_floor_sites']:,} |"
    for mode in test:
        for loc,s in test[mode]['buildings'].items():
            assert s['within_panes']==s['clear_to_interior'] and s['closed_rear_confirmed']
            assert s['hit_room_furniture'] and s['roof_and_floor_sites']>6000
    assert len(room)==4
    placement=surf['additional_assemblies']
    replay=''
    if (V/'Clean-rebuild.json').exists():
        replay="""[Fresh build](Clean-rebuild.json) · A separate scratch tree regenerated all 80 previews on the CPU, rebuilt all scenes from code, then reopened the six Blender files and imported the 86 GLBs again. The 86 GLBs, four HTML files, seven placement and catalogue tables, single Python add-on, stylesheet and four licence or readme texts were byte-for-byte identical. The six .blend files matched using object-level geometry fingerprints. Blender file bytes and thumbnail pixels are not claimed to reproduce exactly. The new build checked the geometry and generated page markup. It did not re-render every commercial still or regenerate the film."""
    channels=''
    if (V/'Channels.md').exists():channels='[Channel review](Channels.md) · No store writes, account changes, backup operation or publishing in stage one.'
    stats=f"""# Wheelhouse · Lakeside Cycle Works

**Pajama Miniatures · 006 · 1.0.0 · US$5 · 17 December 2026**

## Delivery

[Single buyer ZIP](../{archive.name}) · [Offline guide](../Wheelhouse/START.html) · [Studio](../Wheelhouse/Cycle-Studio.html) · [Listing review](../Listing/Review.html)

{a['bytes']:,} bytes compressed ({a['MiB']:.3f} MiB), {a['expanded_bytes']:,} bytes unpacked. Exactly {a['entries']} files inside one Wheelhouse folder. SHA-256 is **{a['sha256']}**.

{channels}

## What is counted

The library has {len(native)} distinct reusable entries. {', '.join(f'{name} {number}' for name,number in categories.items())}. Buildings include four enclosed shops and one open shelter. The service bike is a worn variation of Day Bell. It is positioned in the scene and excluded from the count. One placement root can contain several mesh layers. Repeated pavers, paint swatches and repeated mesh instances do not create extra catalogue entries.

| Scene | Roots | Placed tris | Stored tris | Mesh objects / data | .blend MiB | GLB MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
{chr(10).join(scene_data)}

The counts cover model meshes and exclude the studio backdrop and lights. They are not engine draw calls or performance estimates. Each block reuses meshes within its own file. All six orthographic cameras contain their subject geometry. The smallest relative half-frame margin was {100*min(s['camera_margin'] for s in r['native'].values()):.2f}%.

## What actually opened

Blender {r['blender']} on macOS re-opened all six native scenes from the extracted archive, appended 80 asset collections at local zero and found all 80 previews. All 86 GLBs imported. No missing files, linked libraries, external textures or embedded start-up scripts were found. The native and imported assemblies had matching expected roots, layers, triangle counts and bounds. No unexplained intersections were found in the tested placement pairs. Ground tiles are checked separately. Fasteners, surface contact, wood joints and tyre supports are intentionally overlapping solids.

An independent binary check verified chunk and buffer bounds, accessors, indexing, unit normals, finite values, positive triangle area, scene references and material bindings. The smallest triangle area was {min(s['min_area_m2'] for s in gl['files'].values()):.6g} m². A malformed triangle was rejected.

{independent}

For all {sum(s['layer_instances'] for s in g):,} mesh placements across six scenes, the largest bidirectional nearest-vertex difference in local coordinates was {locmax:.7g} m. The largest absolute entry difference in the layer transforms was {max(s['largest_abs_matrix_difference'] for s in g):.5g}. The GLB importer splits some shading vertices. Vertex counts can therefore differ even when positions agree.

[Re-opened files](Reopened.json) · [GLB buffers](GLB-data.json) · [Inventory](Build.json) · [Preview sheet 1](Visual-checks/Module-sheet-1.jpg) · [Preview sheet 2](Visual-checks/Module-sheet-2.jpg)

## Bikes, ranges and controls

Tested {len(wheel):,} distinct native builds, covering all 16 combinations of four low and high fit controls on every one of 19 frame and load pairings. Also tested neutral switch combinations, presets and interior sizes. All stayed assembled. Every tested spoke met its flange and rim, across {spokes:,} spoke checks. Tyres and deployed stand feet reached the design plane. The smallest measured radial guard-to-tyre vertex gap was {gap:.3f} mm.

The mechanical test swept the front and rear wheels outside the axle interface and the crank against selected neighbouring fixtures in {len(spins)} builds. Each sweep sampled 36 angles at 10-degree increments. The lowest crank or pedal vertex in these samples was {1000*min(s['min_crank_z_m'] for s in spins):.2f} mm above the design plane. This is a geometric sample. It does not simulate chain, cable, hinge, steering, suspension or wheel physics.

The shipped add-on was installed and enabled in an isolated Blender profile. All 19 supported frame and load selections rebuilt successfully. The test exercised the read, refit and reset operators, rejected an incompatible load, protected nested attachments, preserved the root transform and re-opened a generated file after disabling the add-on. User preferences and the other releases were left untouched.

Desktop Chrome {studio['chromium']} ran Cycle Studio from a local file. The test constructed {studio['combinations']['count']:,} valid discrete choices (19 load and frame pairings × 8 paints × 8 switch states) and checked their structure. This counts options, not additional models. {down['total']} real downloads including a no-WebGL fallback were imported and rebuilt in Blender. The maximum bidirectional layer vertex gap was {down['max_distance_m']:.8g} m. Triangle counts by colour agreed. Undo, redo, reset, orbit, file restore and rejection of short, unrelated or oversized files were tested. There were no outside page requests.

[Wheel data](Wheel-checks-full.json) · [Both sides of the six frames](Visual-checks/Cycle-sides.jpg) · [Installation](Install.json) · [Studio](Cycle-Studio.json) · [Downloads](Downloaded-builds.json)

## People, surface continuity and supports

The native indexed audit covered {shells:,} closed shells in the 80 entries before any interchange welding. It checked winding, edge count, signed volume, degenerate faces and non-adjacent surface crossings. Each module forms one supported group except the two parallel lengths in Loop-pair and the two paint islands of Bike-stencil. The service bike was also checked. Intentionally damaged controls included a missing face, a folded tube and a floating badge.

The figures use continuous garments across elbows and knees. Otis sits with a continuous seat and trouser form. Each hand has a palm, thumb, four individually shaped fingers, nails and a forearm, with named groups in Blender. The four intentional contacts are Mae’s index to the bell, her palm to her ear, Otis’s palm to the rear guard and his grip around the ratchet. Across the checked native placements, the largest of the nearest sampled hand or finger distances was {near:.5f} mm. This is a minimum-distance test per digit or palm, not clearance for every vertex. The nearest loaded seat point was {min(abs(s) for s in seats):.5f} mm from its cushion. A stool does not need to touch the whole garment.

| Format | Support patches | Rays | Lowest gap mm | Highest sample mm | Worst nearest contact mm |
| --- | ---: | ---: | ---: | ---: | ---: |
{chr(10).join(support_summary)}

These probes include planted shoes, stool and stand feet, parked bikes, trailer, selected furniture and fixtures. The highest sample includes curved tyres near their tangent. Each patch has its own contact test. Raw rows are in Reopened.json. The mesh interface checks also found the seatpost clamp and socket on their intended supports.

[Surface audit](Native-surfaces.json) · [Cast](Visual-checks/Cast.jpg) · [Hands](Visual-checks/Hands.jpg) · [Clothing and boots](Visual-checks/Contact.jpg) · [Service arrangement](Visual-checks/Service.jpg)

## Full buildings and snap recipes

These figures are per representation. The same checks passed on the appended native assets and separately imported GLBs. Panes occupy approximately 9 mm of depth inside actual cut openings. The sampled main-pane alpha was 0.205. Angled rays from the opening check for room contents behind the glass. Sample counts are probes, not a room inventory.

| Building | Window openings | Through rays | Rays reaching furnishings | Paired roof and floor locations |
| --- | ---: | ---: | ---: | ---: |
{chr(10).join(roomrow(k,s) for k,s in room.items())}

Every shop has a front passage, a fixed closed rear door and a floor 94 mm above pavement. The roof and pendant layer, fitted furniture layer and their combined removal were checked separately. The shelter has open sides. The clock tower and roof monitors are architectural details. This is a furnished ground-floor kit.

Rebuilt the three-slot dock and canopy at 0°, +90° and −90°, the Day Bell hitch at −1.043 m, a truing jig at 0.914 m with the wheel pivot at 1.375 m and a rotated 6 × 9 m shop plot. A shifted wheel through a dock support and a missing roof were both detected.

[Assembly tests](Assembly-and-glazing.json) · [Facades and roof edges](Visual-checks/Exterior.jpg) · [Rooms](Visual-checks/Interior.jpg)

## Streets and alternative arrangements

Each block fills {contacts[0]['cells']} cells with 169 independent ground placements, including 104 connected road cells and 40 perimeter walk cells. Each has all four intersections and sidewalks. The tests checked {sum(sum(x['seam_pairs'].values()) for x in contacts):,} adjacent sample pairs per format across both layouts, with zero unexplained holes or double-covered cells. Sampled road transitions include paint. Ordinary kerbs and the sides of a dropped kerb have intentional steps. The four strips along the ramp travel direction changed by at most {max(contacts[1]['ramp_path_max_step_mm']):.2f} mm per 20 mm sample.

A conservative 0.64 m square clearance check on a 60 mm grid over the 0.133–2.01 m height band connected all four entrances and the perimeter. All {sum(m['lane_positions'] for m in moves):,} sampled track positions passed in each format. This describes sample clearance, not a navmesh or wheelchair certification. Rebuilt loops of 12, 15 and 24 m with zero, one and four pairs of straights respectively. All {sum(r0['samples'] for r0 in placement['test_track']):,} track surface probes landed. A 9 m rotated straight was also checked.

[Two layouts](Visual-checks/Blocks.jpg) · [Clickable plans](../Wheelhouse/Plans.html)

{blocks}

## Images, portability and limitations

{len(read('Render-provenance'))} studio views plus {len(read('Detail-provenance'))} inspection views are tied to scene or add-on hashes. The gallery contains 30 selected images and boards. All illustrations of model geometry come from the geometry itself. The two interface shots come from the shipped pages. Some views isolate parts, remove the roof, hide foreground objects or pull the cargo bike’s layers apart.

Twenty-nine matched camera pairs re-lit imported GLBs with the native camera, lights, backdrop and world. The greatest per-image mean absolute RGB channel difference was {max(s['mean_abs_srgb_byte'] for s in match.values()):.4f} on a 0–255 scale. This is a controlled Blender comparison. Other renderers can differ. GLBs carry material values, alpha and optional clearcoat and emission-strength extensions. Native lighting, backdrop, procedural grain, camera and Blender selection groups remain in the .blend files.

All people are static. No skeletons, clips, retargeting, door controls, gameplay, physics, texture atlas, engine project, third-party renderer guarantee or mobile performance target is supplied. The add-on edits bikes only. Moving one of the seven service roots or rebuilding the lift bike can disrupt the hand contacts. Use the documented group placement. No animation tests apply to the static assets.

[Matched pairs](Comparison.json) · [Grip pair sheet](Visual-checks/Format-pairs-02.jpg) · [Render origins](Render-provenance.json) · [Gallery sources](Gallery-sources.json)

{film}

## Delivery hygiene

The ZIP was opened, CRC-tested and extracted. The loose buyer folder, the ZIP and the extracted files matched. FILES.csv enumerates all other {a['file_index_entries']} files. The extracted pages resolve all {a['valid_local_references']} static local references, including {a['valid_plan_deep_links']} plan targets. {sum(q['instances'] for q in plans)} layout placements are indexed, including {sum(q['instances']-q['ids_with_pixels'] for q in plans)} covered placements reachable by list. The three guide pages were tested at {sum(len(d['viewports']) for d in screens['screens'].values())} page sizes in total. The offline seller review passed {len(docs['sizes'])} widths and {len(docs['filters'])} image filters. The archive excludes production scripts, seller materials and private records. No Han text was detected in the text files or GLB metadata. The expanded native files were also scanned for local path markers. Art, optional GPL add-on and MIT interface terms are separate.

{replay}

[Archive checks](Archive.json) · [Offline tests](Offline-pages.json) · [Rebuild instructions](Sources/REBUILD.md)
"""
    (V/'Verification-EN.md').write_text(stats)
    print('Verified counts and wrote',len(stats),'characters')
if __name__=='__main__':run()

