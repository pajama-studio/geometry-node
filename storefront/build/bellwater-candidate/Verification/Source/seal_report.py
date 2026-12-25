"""Verify cross-file consistency, copy a clean source snapshot and produce a release report."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,json,re,os,sys,hashlib,html,shutil,unicodedata
from pack import K,O,V,E,W,Z,T,sha,attest,han
if not __debug__:raise RuntimeError('Assertions are required')
M=O/'Listing'/'Media'
C=V/'Source'
Q=V/'Review'
REBUILD='rebuild' in sys.argv
def get(key):return json.loads((V/(key+'.json')).read_text(encoding='utf-8'))
def write(key,payload):(V/key).write_text(payload.strip()+'\n',encoding='utf-8')
def only_safe(s):
    assert not han.search(s)
    assert not re.search(r'/Users/[^/ \n]+/|/private/var/folders/|file:///|@gmail\.com|[?&]token=|signedUrl|/Users\\u002f|/Volumes/[^/ \n]+/|https?://drive\.google',s,re.I)
def copy_source():
    C.mkdir(exist_ok=True)
    ignore={'audition.py','cover_lab.py','look.py','test_cast.py','trial.py','trygoods.py','tryhouse.py'}
    parents={'.py','.cjs','.txt','.css','.html','.vert','.frag','.md','.js'}
    wanted={x.name for x in T.iterdir() if x.is_file() and x.suffix in parents and x.name not in ignore}
    assert {'bellwater.py','cradle.py','houses.py','rebuild.py','media.cjs','REBUILD.md','test_pages.cjs'}<=wanted
    for name in sorted(wanted):
        f=T/name
        assert not f.is_symlink()
        content=f.read_text()
        only_safe(content if name not in ('pack.py','seal_report.py') else '')
        if name.endswith('.py'):compile(content,str(f),'exec')
        if (C/name).resolve()!=f.resolve():shutil.copyfile(f,C/name)
        assert sha(C/name)==sha(f)
    assert {f.name for f in C.iterdir() if not f.name.startswith('.')}==wanted
    return len(wanted)
def models():
    r=get('Reopened');b=get('Build');a=get('Assimp');match=get('Layer-match');faces=get('Oriented-faces')
    assert r['source']=='Extracted buyer archive'
    assert len(b['library'])==len(faces['library_and_individual_matches'])==68
    counts=Counter(v['group'] for v in b['library'].values())
    assert counts==dict(Buildings=5,Crew=2,Fleet=6,Ground=8,Kit=14,Apparatus=8,Interiors=13,Yard=12)
    assert len(r['native'])==len(match)==6 and len(r['glb'])==74
    assert r['native']['Modules']['thumbnails']==r['library']['loaded_from_disk']==68
    assert r['library']['external_libraries']==0
    glb=get('GLB-data')
    assert len(glb['downloads'])==len(a['downloads'])==27
    assert len(glb['files'])==len(a['unpacked'])==74
    reader={record['name']:record for record in a['unpacked']}
    assert set(reader)==set(glb['files'])
    for code,item in r['glb'].items():
        f=b['library'][code]['path'] if code in b['library'] else 'GLB/'+code+'.glb'
        assert reader[f]['sha256']==sha(E/f)==item['sha256']==glb['files'][f]['sha256']
        assert not item['external_files'] and not item['invalid_faces']
        if code in b['library']:
            proof=faces['library_and_individual_matches'][code]
            assert proof['matches'] and proof['sha256']==item['sha256'] and proof['triangles']==item['triangles']
    for k,l in match.items():
        assert l['native_sha256']==r['native'][k]['sha256']==sha(E/'Scenes'/(k+'.blend'))
        assert l['glb_sha256']==r['glb'][k]['sha256']
        assert l['worst_bidirectional_local_vertex_gap_m']<1.e-6
        assert r['native'][k]['triangles']==r['glb'][k]['triangles']==b[k]['placed_triangles']
        assert r['native'][k]['camera_margin']>.02
    assert faces['modules_blend']==r['native']['Modules']['sha256'] and faces['modules_glb']==r['glb']['Modules']['sha256']
    assert b['Modules']['placed_triangles']==faces['triangles']==sum(v['triangles'] for v in b['library'].values())
    cases=get('Plan-picking')
    assert sum(s['instances'] for s in cases)==467
    for m in cases:
        assert r['native'][m['name']]['sha256']==m['sha256']
    return (r,b,a,match)
def check_pages(b):
    pages=get('Offline-pages');software=get('Fleet-Studio')
    assert not (pages['errors'] or pages['outside'] or software['errors'] or software['external'])
    assert sum(s['matching_rows'] for s in pages['maps'].values())==467
    assert sum(s['visible_in_map'] for s in pages['maps'].values())==458
    assert sum(len(s['probes']) for s in pages['maps'].values())==8
    assert all(s['occluded'] for s in pages['maps'].values())
    assert pages['direct_download']==sha(E/b['library']['Engine-Hall']['path'])
    assert sum(len(row['viewports']) for row in pages['screens'].values())==27
    for k,v in pages['screens'].items():assert v['sha256']==sha(E/(k+'.html'))
    transfer=get('Portable')
    assert transfer['sha256']==sha(Z) and transfer['independent_matches']==get('Archive')['entries']
    assert not transfer['external'] and not transfer['errors']
    assert len(transfer['part_routes'])==len(set(t['id'] for t in transfer['part_routes']))==47
    assert len(transfer['downloads'])==3 and transfer['generated_roots']==2
    for dl,expected in zip(transfer['downloads'],['Scenes/First-Out.blend','GLB/Parts/Crew/Inez.glb']):
        assert dl['sha256']==sha(E/expected)
    assert software['studio_sha256']==sha(E/'Fleet-Studio.html')
    assert (software['combinations']['count'],software['combinations']['garage'])==(576,54)
    assert all(software[x] for x in ['undo','redo','reset','reopen','no_webgl_export'])
    assert len(software['rejected'])==4 and len(software['viewports'])==6
    rebuilt=get('Downloaded-builds')
    assert rebuilt['total']==27 and rebuilt['max_distance_m']<5.e-6
    paths={v['name']:v['sha256'] for v in get('Assimp')['downloads']}
    assert all(paths[item['name']]==item['sha256'] and item['colour_triangle_counts_match'] for item in rebuilt['records'])
    app=get('Install')
    assert app['sha256']==sha(E/'Add-on'/'bellwater.py') and app['controls']==18 and app['isolated'] and app['generated_file_reopens_without_addon']
    fitted=get('Existing-vehicles')
    for name,item in fitted.items():
        assert item['source_sha256']==sha(E/'Scenes'/(name+'.blend')) and item['reopened'] and item['unchanged']
    assert sum(v['refits'] for v in fitted.values())==19 and sum(v['room_checks'] for v in fitted.values())==6
    return pages,software,rebuilt
def check_structure(r):
    native=r['native'];forms=get('Native-surfaces');fit=get('Bay-fit');seats=get('Tutorial');keel=get('Keel-fit')
    s=native['Modules']['sha256']
    assert forms['catalogue_sha256']==s
    assert get('Native-lesson')['yard']['appended_sha256']==s
    assert len(forms['modules'])==68 and len(forms['negative_controls'])==3
    for k,v in forms['modules'].items():
        assert not v['issues'] and v['contact_groups']==(2 if k=='Boots' else 1)
    for name,row in forms['disassembly'].items():
        assert not row['misses'] and not (row['missing_roof'] or row['missing_floor'])
        assert all(z[0]==1 and not z[1] for z in row['layer_sets'].values())
    faces=get('Co-facing')
    assert faces['Blend']['sha256']==s and faces['GLB']['sha256']==r['glb']['Modules']['sha256']
    assert faces['controls']['flush_caps_detected'] and not faces['controls']['raised_caps_detected']
    assert not faces['exposed'] and len(faces['variants'])==72
    for f in ('Blend','GLB'):
        assert set(faces[f]['samples'])==set(forms['modules'])
        assert all(not row['exposed'] for row in faces[f]['samples'].values())
    transom=get('Transom')
    for fmt,kind in [('Blend','native'),('GLB','glb')]:
        assert transom[fmt]['file']==r[kind]['Modules']['sha256'] and abs(transom[fmt]['inset_mm']-9)<.005
    assert transom['Blend']['intentional_fault_detected_mm2']>30000
    caps=get('Roof-corners')
    assert len(caps)==10 and all(len(z)==4 for z in caps.values())
    assert all(e['exposed']==e['clear']==0 for q in caps.values() for e in q.values())
    assert len(fit['extremes'])==72 and sum('connected' in t for t in fit['extremes'])==36
    paths=[]
    for key,fmt,run in [('native','Blend','Native'),('glb','GLB','Imported')]:
        assert seats[fmt]['source_sha256']==keel[fmt]['file']==r[key]['Modules']['sha256']
        assert seats[fmt]['legs']==56 and seats[fmt]['rays']==280
        assert len(keel[fmt]['supports'])==3
        assert all(z['rays_per_surface']==50 and z['min_mm']>-.094 and z['max_mm']<=.001 for z in keel[fmt]['supports'])
        for g in ('Roll-Call','Through-Shift','First-Out'):
            paths+=fit[run][g]
        for k in ('Roll-Call','Through-Shift'):
            street=r[key][k]['streets'];walk=r[key][k]['movement']
            assert (street['cells'],street['road_cells'],street['walk_cells'])==(225,104,40)
            assert street['uncovered']==street['double_coverage']==0 and walk['all_sides'] and not (walk['court_misses'] or walk['failures'])
    assert all(not v['issues'] for v in paths) and len(paths)==16
    return forms,fit,seats,keel,paths,caps
def optional_joins(r):
    if not (V/'Shared-streets.json').exists():
        assert REBUILD
        return 'Skipped on this separate rebuild. The original compatibility record remains with the release.'
    shared=get('Shared-streets');manual=get('Manual-GLB-streets')['tests']
    assert len(shared)==10 and len(manual)==20
    for row in shared:
        assert row['verified_reopen'] and row['unchanged'] and len(row['omitted_ids'])==13
        assert row['east_sha256']==r['native'][row['east']]['sha256']
        assert row['cells']==420 and row['connected_road_cells']==178
        assert row['shared_road_cells']==30 and not row['missing']
    for row in manual:
        assert row['inputs_unchanged'] and row['east_file_sha256']==r['glb'][row['east']]['sha256']
        assert row['area_cells']==420 and row['connected_road_cells']==178 and len(row['removed_ids'])==13
    maximum=max(z['max_road_step_mm'] for z in manual)
    return f"""Ten native appends and twenty manual GLB joins passed. Both Bellwater layouts were tested beside Wheelhouse and both original and corrected editions of Quayside and Market Day. Each native test saved and reopened an independent combined file. The manual GLB tests used both layouts of each west reference.

The east offset is +39 m. The incoming street strip omits exactly 13 roots, IDs 82, 148 and 150–160. Each joined pair covers 84 × 45 m, with 420 unique grid cells, 178 connected road cells and one 30-cell shared street. The maximum road height change sampled at this join in the GLB cases was {maximum:.3f} mm. Kerb rises were measured separately. The duplicate road control was correctly rejected. Source files stayed unchanged. See [Shared-streets.json](Shared-streets.json) and [Manual-GLB-streets.json](Manual-GLB-streets.json)."""

def check_media():
    frames=get('Camera-sources')
    assert len(frames)==76
    for k,shot in frames.items():
        assert shot['source_sha256']==sha(E/'Scenes'/shot['source'])
        assert shot['camera_script_sha256']==sha(T/'photos.py')
        assert shot['output_sha256']==sha(W/'renders'/(k+'.png'))
    matching=[frames['Match-'+tag] for tag in ['Short','Watch','Long']]
    assert all(all(t[k]==matching[0][k] for k in ['target','delta','span','pixels']) for t in matching)
    assert [t['addon_config']['base'] for t in matching]==['SHORT','MID','LONG']
    listings=get('Listing-sources')
    source_images={s['output_sha256'] for s in frames.values()}|set(get('Icon-sources').values())
    source_images.add(sha(W/'checks'/'Tutorial.png'))
    lookup=get('Illustrations')
    source_images.add(lookup['Studio']['source_sha256'])
    source_images.add(lookup['Tutorial']['source_sha256'])
    assert len(lookup)==23
    for key,z in lookup.items():
        assert z['output_sha256']==sha(E/'Guide'/(key+'.jpg')) and z['source_sha256'] in source_images
    # A browser's second GPU capture can differ by a few pixel values. Keep
    # the original buyer illustration and bind the seller screenshot to the
    # separate post-extraction browser run, with an exact digest for each.
    screen=sha(W/'checks'/'Studio-Parking.png')
    assert screen==get('Panels')['panels']['15-Studio']['images']['Studio-Parking']
    assert listings['15-Fleet-Studio.jpg']['from']=={'check:Studio-Parking':screen}
    source_images.add(screen)
    assert len(listings)==23 and {p.name for p in M.iterdir() if not p.name.startswith('.')}==set(listings)
    with (O/'Listing'/'Gallery.tsv').open() as f:table=list(csv.DictReader(f,delimiter='\t'))
    assert len(table)==23
    for record in table:
        name=record['File']
        meta=listings[name]
        assert sha(M/name)==meta['sha256']
        assert [int(record['Width']),int(record['Height'])]==[meta['width'],meta['height']]
        assert record['Caption']==meta['caption'] and record['Alt text']==meta['alt']
        assert set(meta['from'].values())<=source_images,(name,set(meta['from'].values())-source_images)
    for n,dims in [('01-Itch-cover-1260x1000.png',[1260,1000]),('02-Square-cover-1480x1480.jpg',[1480,1480]),('03-Wide-cover-2208x1242.jpg',[2208,1242])]:
        assert [listings[n]['width'],listings[n]['height']]==dims
    # Separately compare all of the original encoded PNG bytes except records
    # that can carry a local source filename, date or capture information.
    raw=(W/'renders'/'Cover.png').read_bytes()
    assert sha(raw)==frames['Cover']['output_sha256']
    clean=bytearray(raw[:8])
    i=8
    while i<len(raw):
        j=i+12+int.from_bytes(raw[i:i+4],'big')
        assert j<=len(raw)
        block=raw[i+4:i+8]
        if block not in (b'tEXt',b'zTXt',b'iTXt',b'eXIf',b'tIME'):clean.extend(raw[i:j])
        i=j
    assert block==b'IEND' and bytes(clean)==(M/'01-Itch-cover-1260x1000.png').read_bytes()
    original=(O/'Listing'/'Listing-EN.md').read_text()
    assert 'US$1 ' in original and not re.search(r'\$[25]\b',original)
    assert all(word in original for word in ['68 individual models','74 GLBs','6 editable Blender files','GPL-3.0-or-later','AI assisted'])
    for x in ('Listing-EN.md','Seller-notes.md'):
        assert sha(T/x)==sha(O/'Listing'/x)
    v=get('Panels')
    for name,q in v['panels'].items():assert q['sha256']==sha(Q/(name+'.jpg'))
    assert v['lenses']==110
    first=get('First-render')['scenes']
    assert len(first)==6
    for code,row in first.items():
        assert row['samples']==32 and row['frame']==1 and row['lights']>=4
        assert row['sha256']==sha(E/'Scenes'/(code+'.blend'))
        assert row['render_sha256']==v['panels']['16-First-render']['images']['Opened-'+code]
    video=None
    if (V/'Tour.json').exists():
        video=get('Tour')
        assert video['sha256']==sha(O/'Listing'/'Preview'/video['filename'])
        assert video['web']['sha256']==sha(E/'Fleet-Studio.html') and not video['web']['errors']
        assert int(video['stream']['nb_read_frames'])==528
        assert all(row['source_sha256']==sha(E/'Scenes'/row['source']) for row in video['scenes'].values())
        assert all(row['camera_script_sha256']==sha(T/'tour.py') for row in video['scenes'].values())
        assert sum(row['frames'] for row in video['scenes'].values())==360 and len(video['decoded_spot_checks'])==31
        assert (Q/'Tour-frames.jpg').is_file()
    else:assert REBUILD
    return v,video
def generate_index(info,video):
    rows=list(info['panels'].items())
    if video:rows.append(('Tour-frames',{'description':'Decoded frames sampled across the 22-second silent store film, including each cut.'}))
    block=[]
    for k,v in rows:
        p=k+'.jpg'
        assert (Q/p).is_file()
        title=html.escape(k.replace('-',' '))
        block.append(f'<section><div><h2>{title}</h2><p>{html.escape(v["description"])}</p><a href="{p}">Open full resolution ↗</a></div><a href="{p}"><img loading="lazy" src="{p}" alt="{title}"></a></section>')
    (Q/'Index.html').write_text("""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Bellwater · Inspection boards</title>
<style>body{margin:0 auto;padding:4vw;max-width:1200px;background:#fcfaf3;color:#163c3f;font:17px/1.6 system-ui,sans-serif}h1,h2{font:500 46px/1.07 Georgia,serif;margin:.5em 0}h2{font-size:29px}p{max-width:64ch}a{color:#8a3226}section{border-top:1px solid #adbcad;margin:44px 0;padding-top:20px;display:grid;grid-template-columns:300px auto;gap:40px}img{width:100%;height:auto;display:block}section div{position:sticky;top:20px;align-self:start}@media(max-width:760px){section{display:block}section div{position:static}img{margin-top:20px}}</style></head><body>
<small>PAJAMA MINIATURES &nbsp; / &nbsp; PRIVATE REVIEW &nbsp; / &nbsp; 007</small><h1>Bellwater inspection boards</h1>
<p>Open a board at full size to compare the native view with its imported counterpart. GLBs have been lit with the native studio for this test. The paired assets share camera settings.</p>
<p><a href="../Report.md">Verification report</a> &nbsp; · &nbsp; <a href="../../Bellwater/START.html">Buyer guide</a></p>"""+''.join(block)+'</body></html>\n',encoding='utf-8')
def visual_summary():
    return """Before sealing, the prototype survey detected exposed corner caps and drain collectors on the mess and tower roofs. The caps were narrowed and set below the eaves, and the collectors lowered. The stack was moved clear of the diagonal fold onto its own flashed apron. The louvres were moved away from the hip seams. The launch trolley and carrier now use different profiled trestles for the rising bow and the straighter part of the hull. A flat support in the prototype left a visible gap of up to 17 mm.

A close angle on the rescue boat showed a dark outline around the timber transom. A flush panel and the hull rim had occupied the same plane. The replacement transom sits 9 mm inside the rim. The surface survey also led to a single corner post at each return, visible separation of metal trims, and removal of two duplicate bars under the portable pump. Two inspection cameras were moved to cover the full kerb return and the rear carrier without cutting into the model.

The inspection set pairs native lighting with the same cameras on reimported GLBs. It covers both sides of the working hands, an open hand, the inner elbows, knee folds, seat, shoes, kerbs, eaves, boat supports, all four approaches and the two complete layouts. See the [inspection boards](Review/Index.html)."""
def reconstruction(nsrc):
    if not (V/'Reconstruction.json').is_file():
        assert REBUILD
        return ''
    checks=get('Reconstruction')
    assert checks['source_files']==nsrc
    assert len(checks['checks'])==6
    for f,h in checks['tool_hashes'].items():
        assert sha(C/f)==sha(T/f)==h,('Run replica.py using the final sources',f)
    sets=checks['file_sets']
    assert len(sets)==4 and sum(s['checked'] for s in sets.values())==83
    for q in sets.values():
        assert not q['mismatches'] and q['original']==q['reconstruction']
        assert all(sha(E/name)==d for name,d in q['original'].items())
    return """A second build using only a private source copy and the module portraits reproduced all 74 GLBs, the offline vehicle builder, both add-on files and six placement tables byte for byte. The six editable scenes matched on placements, bounds and mesh and triangle counts. Blender session bytes can change and were excluded from that comparison. See [Reconstruction.json](Reconstruction.json)."""

def report():
    attest()
    archive=get('Archive')
    r,b,assimp,match=models()
    pages,viewer,recreated=check_pages(b)
    forms,fit,seats,keel,routes,caps=check_structure(r)
    joins=optional_joins(r)
    panels,video=check_media()
    nsrc=copy_source()
    replica=reconstruction(nsrc)
    generate_index(panels,video)
    place=r['native']
    chart=['| Scene | Roots | Placed triangles | Stored triangles | Mesh objects | Unique meshes | Blend MiB | GLB MiB |',
           '|---|---:|---:|---:|---:|---:|---:|---:|']
    for name in ['Last-Turn','First-Out','Fleet','Roll-Call','Through-Shift','Modules']:
        a=place[name];g=r['glb'][name]
        chart.append(f"| {name} | {a['roots']} | {a['triangles']:,} | {a['unique_triangles']:,} | {a['mesh_placements']} | {a['stored_meshes']} | {a['bytes']/1048576:.2f} | {g['bytes']/1048576:.2f} |")
    inventory='\n'.join(chart)
    s=[(k,v) for k,v in place.items() if 'supports' in v]
    support=sum(item['supports']['rays'] for k,item in s)
    contact=max(place[k]['supports']['worst_contact_mm'] for k,item in s)
    gapmax=max(place[k]['supports']['highest_patch_mm'] for k,item in s)
    positions=[pair for k,item in s for d in item['contacts_mm']['grip_mm_nearest_vertex_and_min_signed_distance'].values() for pair in d.values()]
    seat_contact=[sum(t<1 for t in item['contacts_mm']['seat_gap_mm']) for k,item in s]
    hall=[t for items in fit['Native']['bays'].values() for t in items]
    books=sum(m['shells'] for m in forms['modules'].values())
    pairs=sum(t['layer_instances'] for t in match.values())
    largest=max(t['worst_bidirectional_local_vertex_gap_m'] for t in match.values())
    cast_contacts=[q for fmt in ['Blend','GLB'] for q in keel[fmt]['supports']]
    windows=sum(sum(r[2] for r in v['glazing']) for v in forms['disassembly'].values())
    floors=sum(v['roof_samples'] for v in forms['disassembly'].values())
    attempts=sum(q['probes'] for spots in caps.values() for q in spots.values())
    seamcount=sum(sum(place[k]['streets']['seam_pairs'].values()) for k in ['Roll-Call','Through-Shift'])
    edition='Independent reconstruction' if REBUILD else 'Stage 1 · Local direct-sale edition'
    upcoming='Reconstruction only. No live seller action.' if REBUILD else 'The working English listing uses US$1 under the later single-theme pricing instruction. Item 007 has no live page or draft in this stage. Private backup and a separate release instruction are still pending. The six existing price changes have a separate receipt. See [Channels.md](Channels.md).'
    film='' if not video else f"""The [silent preview](../Listing/Preview/{video['filename']}) contains 528 frames at 24 fps, 1600 × 900, 22 seconds. It uses 360 rendered camera frames plus 168 frames demonstrating six real local interface states and a pointer overlay. The captured interface exported an actual two-root GLB. The encode was decoded and compared at {len(video['decoded_spot_checks'])} checkpoints. There is no character animation."""
    title=datetime.now(timezone.utc).strftime('%d %B %Y · %H:%M UTC')
    write('Report.md',f"""# Bellwater · Lakeside Fire & Rescue 1.0.0

{edition} · {title}

{upcoming}

## Download integrity

[Buyer ZIP](../{Z.name}) · {archive['bytes']:,} bytes · {archive['MiB']} MiB · {archive['entries']} files. Expanded size {archive['expanded_bytes']/1048576:.2f} MiB.

SHA-256  {archive['sha256']}

All CRCs passed. Every loose file, extracted file and ZIP member matched by SHA-256. The index lists {archive['file_index_entries']} payloads and excludes itself. Local reference checks covered {archive['valid_local_references']} links including {archive['valid_fragments']} anchors. No private host paths were found in the screened content, including the decompressed Blender files. No seller material or rebuild scripts are in the download. Buyer copy and controls are English. See [Archive.json](Archive.json), [the itemized list](../Bellwater/FILES.csv) and [the guide](../Bellwater/START.html).

Independent [relocation test](Portable.json) using {get('Portable')['extractor']} after an unzip integrity test. All 189 files were reproduced in a path containing spaces, an accent, a hash mark and an ampersand. A local browser followed all 47 part-to-plan links, downloaded a native scene and a crew member, then exported and reopened a custom two-root GLB with WebGL turned off. No outside requests occurred.

{replica}

## What the counts mean

68 independent models. Five buildings, six distinct vehicles, two people, eight apparatus assemblies, fourteen pieces of equipment, thirteen interior items, twelve yard pieces and eight ground modules. Paint combinations and repeated instances are excluded. Six scenes in two formats plus 68 individual GLBs give six .blend files and 74 GLBs. Each native library collection was appended at (0, 0, 0), then saved and reopened independently.

{inventory}

The triangle columns count supplied model geometry. Cameras, lights, paper floor and unplaced join collections are outside those counts. The measured 3 m grid, plot dimensions, object origins, metric extents and source bytes are in [Catalogue.csv](../Bellwater/Plans/Catalogue.csv).

## Geometry and import

- Blender {r['blender']} reopened six native scenes with scripts disabled. It imported all 74 GLBs from a fresh ZIP extraction. Every supplied camera enclosed its full scene. There were no external libraries, missing images, animated objects or invalid faces. All 68 collection assets had previews. See [Reopened.json](Reopened.json).
- Matched {pairs:,} layer instances across all six scenes. The largest bidirectional local vertex discrepancy was {largest:.8f} m. [Layer-match.json](Layer-match.json) records the per-scene transform tolerance. Independent cyclic face comparisons matched all {place['Modules']['triangles']:,} oriented triangles by coordinate and pigment in the native library, the whole GLB and its individual files. A reversed triangle failed the control check.
- Assimp {assimp['version']} read the 74 GLBs and 27 actual browser downloads. Raw primitive, vertex and face totals agreed with their encoded buffers. A separate parser checked bounds, finite numbers, indices, materials, unit normals, scene relationships and embedded resources. GLB hard-edge splits were retained. See [Oriented-faces.json](Oriented-faces.json), [GLB-data.json](GLB-data.json) and [Assimp.json](Assimp.json).
- Checked {books:,} native shells for manifold boundaries, consistent orientation, volume, degenerate triangles and non-adjacent self-crossings before any positional weld. Each library entry formed one physical contact group except the two separate unworn boots. Deliberately defective open faces, a crossing tube and a floating badge were rejected. Separate assembled solids can overlap at their designed joints. This is a multi-part scene, not a single printable solid.

## Hands, clothing and support

- Inez and Robin are original static poses. Four hands each have one continuous skin with five individual digit groups plus palm, forearm and nails. Each garment has a continuous bend through the knees or elbows. [Native-surfaces.json](Native-surfaces.json) records the contact pairs and disassembly checks.
- [Co-facing.json](Co-facing.json) screens coincident surfaces on the native and imported 68-model libraries and 72 generated vehicle configurations. It checks same-facing triangle intersections of at least 1 mm² in matching normal and plane buckets. No sampled overlap had a clear outward ray 18 m long. Concealed construction joints are catalogued separately. The test detected a deliberately flush pair of plates and cleared a stepped pair. This is a sampled surface test, with no guarantee for every camera or renderer.
- Native checks sampled 15 working finger groups at three grips across four scenes. Worst nearest signed-surface magnitude at a grip was {max(q[0] for q in positions):.4f} mm. Deepest sampled material overlap was {abs(min(q[1] for q in positions)):.4f} mm. The contact is intentionally slightly compressed. The fourth hand signals freely. GLBs preserve shape without the Blender selection groups.
- Robin met the seat within 1 mm at {min(seat_contact)} of 20 probe locations or more per scene. The yard, vignette and both blocks had {support:,} tread, boot and support samples per format. The maximum absolute error at the lowest sample of a contact patch was {contact:.5f} mm in native files. Samples over grooves or shaped treads reached {gapmax:.4f} mm elsewhere in a patch.
- Tested 56 furniture legs and feet in each library format, five samples per support, including the four dining chairs, operator chair, tables and benches. [Tutorial.json](Tutorial.json) also checks a 6 × 12 m yard assembled from individual GLBs. Native linked copies were made single-user, saved and reopened. Grouping and rotating the five crew parents by 83° retained the grips and seat without moving the pad.
- Timber supports in Dry Store, the separate trolley and South Sound were checked with {sum(v['rays_per_surface'] for v in cast_contacts)} paired samples across both formats. Keel minus timber ranged from {min(x['min_mm'] for x in cast_contacts):.5f} to {max(x['max_mm'] for x in cast_contacts):.5f} mm. See [Keel-fit.json](Keel-fit.json) and [Native-lesson.json](Native-lesson.json).

## Buildings and routes

- Five separate buildings have furnished ground floors. Roof and furniture layer removal were tested separately and together. Floor and roof coverage was sampled at {floors:,} points. {windows} window rays passed through actual daylight openings with visible glazing. The eave check sampled {attempts:,} positions at 20 corners in two formats, with no facade found projecting above the local roof surface and no missing inner corners. The coordinate survey supports the visual review.
- Both layouts cover 225 distinct 3 m cells. Each has 104 road cells, 40 perimeter walk cells and 81 inner cells. There are four junctions and four joined streets. {seamcount:,} sample pairs per format cover road, ramp, pavement and kerb boundaries across both layouts. The kerb and ramp edges deliberately change height.
- A 0.56 m square at 0.06 m sampling intervals can connect all street sides to the courtyard checkpoints and public entrance samples. This checks a geometric path, without a navigation mesh. Detailed mode results are in [Reopened.json](Reopened.json).
- Each end of a vehicle lane has an opening of 3.90 × 3.48 m. Mirrored width is 2.477 m, with 0.7115 m at either side of a centred doorway. Minimum vertical clearance is {min(t['min_top_m'] for t in hall):.4f} m. Interior fixtures can reduce the side clearance to {min(t['min_side_m'] for t in hall):.4f} m. The largest straight-route constraint in the yard still leaves {min(t['side_margin_m'] for t in routes):.4f} m.
- Eight straight approach segments were checked in each format with the vehicle already in that lane removed. Front-axle depth was tested from 1.70 to 3.90 m in 0.05 m steps across three wheelbases and all three parking lanes. The greatest sampled floor step along the threshold strips was {max(max(t['threshold_steps_mm']) for t in hall):.4f} mm. These measurements describe the models only. There is no steering, dynamics, turn-radius or operational safety simulation. See [Bay-fit.json](Bay-fit.json).

## Shared street

{joins}

## Editors and local guide

- Fleet Studio opened offline in desktop Chrome {viewer['chromium']}. The exporter produced 576 vehicle configurations and 54 additional garage checks at three axle depths. Twenty-seven downloaded files, including one with WebGL disabled, were imported and compared with the add-on. Maximum geometry difference was {recreated['max_distance_m']:.8f} m. Four invalid inputs were rejected. Undo, redo, reset, matching-file reopen and six viewport sizes passed.
- The add-on was installed, enabled, exercised and removed in an isolated Blender profile. All six starts and three wheelbases were used. Eighteen refit cases included number boundaries, preservation of transforms, invalid inputs and protection for nested additions. Another 19 existing vehicles were replaced in copies of four scenes and reopened. Six in-bay refits were compared with the actual walls and equipment, excluding the intended floor contact. Custom builds clear stock catalogue IDs.
- The three reference pages passed 27 viewport checks, eight filter cases, eight map clicks, a direct part download and catalogue links. All 467 placement records matched their CSVs. The maps show 458 visible placements. Nine occluded entries remain accessible by search or list. No network requests or page errors were recorded.
- See [Fleet-Studio.json](Fleet-Studio.json), [Downloaded-builds.json](Downloaded-builds.json), [Install.json](Install.json), [Existing-vehicles.json](Existing-vehicles.json) and [Offline-pages.json](Offline-pages.json).

## Media and inspection

The [store gallery](../Listing/Gallery.tsv) has 23 English-captioned selections based on 76 camera renders, genuine UI captures, library portraits and the assembly test. Camera sources bind to scene hashes. The 1260 × 1000 itch cover keeps the unmodified PNG image stream. Text, date and capture metadata are stripped to remove Blender's local project path. Decoded pixels and all retained chunks were checked against the render. Cover framing hides the two spare pieces behind the figures. Three variants use one fixed camera. The 110 single and paired proof frames are independent of the store gallery. The [saved-camera check](First-render.json) also rendered all six native scenes at their original frame, full resolution and 32 samples, without loading the add-on. Board 16 shows those six images. Board 17 shows a deliberately broken control and the [two delivered transom surfaces](Transom.json).

{film}

{visual_summary() if not REBUILD else 'Review the new inspection boards independently before a release. The historic visual acceptance applies to the original archive only.'}

## Limits and rights

No game runtime, programmed doors, working emergency systems, rig or animation is supplied. The five main ground rooms are furnished. Roof spaces and the clock case are decorative. The binary interchange files use material values and alpha glazing. Studio lighting, procedural paint variation, cameras and the studio floor stay in Blender. The kit contains no UV set, separate texture images, collisions or LODs. Only the documented macOS, Blender and desktop browser configuration was directly tested. The preview uses WebGL 2. The independent import is not game-engine certification.

Finished personal and commercial art uses are covered by the [art licence](../Bellwater/ART-LICENCE.txt). No standalone resale or distribution of the art source. Add-on code is GPL-3.0-or-later, the offline interface code is MIT. The [private source snapshot](Source/REBUILD.md) has {nsrc} files and is excluded from the buyer ZIP.
""")

def proof_of_delivery():
    # A sealed index lists every staged file except the index itself.
    exclusions={V/'Manifest-SHA256.txt'}
    names=[]
    for p in sorted(O.rglob('*')):
        assert not p.is_symlink(),p
        if p.is_dir() or p.name.startswith('.') or p in exclusions:continue
        q=p.relative_to(O).as_posix()
        assert not any(v in q.split('/') for v in ('.git','__pycache__','node_modules'))
        if p.suffix.lower() in ('.md','.json','.tsv','.html','.csv','.css','.js','.txt','.py','.cjs','.vert','.frag'):
            body=p.read_text(encoding='utf-8')
            if p.name not in ('pack.py','seal_report.py'):only_safe(body)
            if p.name in ('Report.md','REBUILD.md'):
                for target in re.findall(r'\]\(([^)]+)\)',body):
                    if not target.startswith(('http://','https://')):
                        candidate=(p.parent/target.split('#')[0]).resolve()
                        assert O in candidate.parents and candidate.is_file(),(q,target)
            if p.name=='Index.html':
                for target in re.findall(r'(?:src|href)="([^"]+)"',body):
                    assert (p.parent/target).is_file(),(q,target)
        if q.startswith('Listing/') and p.suffix.lower() in ('.jpg','.png','.mp4'):
            assert not any(s in p.read_bytes() for s in (b'@gmail.com',b'file:///',b'/Users/',b'/private/var/'))
        names.append((q,sha(p),p.stat().st_size))
    assert len(set(n.casefold() for n,h,count in names))==len(names)
    assert sum(n.endswith('.zip') for n,h,count in names)==1
    assert all(size>0 for n,h,size in names)
    write('Manifest-SHA256.txt','\n'.join(d+'  '+p for p,d,sz in names))
    for row in (V/'Manifest-SHA256.txt').read_text().splitlines():
        digest,f=row.split('  ',1)
        assert digest==sha(O/f)
    print('Verified',len(names),'items,',sum(x[2] for x in names),'bytes, excluding the outer index.')
    print('ZIP',Z.name,sha(Z))
    print('Manifest SHA-256',sha(V/'Manifest-SHA256.txt'))
if __name__=='__main__':
    report()
    proof_of_delivery()
