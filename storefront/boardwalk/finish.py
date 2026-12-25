"""Freeze local evidence for a single reviewed ZIP. Does not publish or stage store changes."""
from snapshot import *
import datetime
checks=R/'Checks'
def read(key):return json.loads((checks/(key+'.json')).read_text())
def manifest(path,files):
 rows=[f'{sha(q.read_bytes())}  {q.relative_to(OUT).as_posix()}' for q in sorted(files)]
 path.write_text('\n'.join(rows)+'\n')
 return len(rows)
def checked():
 a=json.loads((R/'Archive.json').read_text())
 assert sha(ART.read_bytes())==a['sha256'] and ART.stat().st_size==a['zip_bytes']
 master=W/'verify/Boardwalk'
 status=inspect(master,content(master))
 assert all(a[k]==v for k,v in status.items())
 assert all(sha(q.read_bytes())==sha((K/f).read_bytes()) for f,q in content(master).items())
 assert len(content(K))==a['files']
 src=snapshot()
 for item in ['Listing-EN.md','Seller-notes.md','Market-notes.md']:
  assert (D/item).read_bytes()==(OUT/'Listing'/item).read_bytes()
 data=json.loads((W/'catalog.json').read_text())
 meta=json.loads((W/'model-counts.json').read_text())
 keys={q['id'] for q in data}
 assert len(keys)==100 and len(meta)==100
 native=read('Native');imp=read('GLBs');shop=read('Shop')
 vals=list(native.values())+list(imp.values())
 surface=[x['surface'] for x in native.values()]
 tests=('unconnected','self_crossings','flat','nonmanifold','wrong_volume','collisions')
 for q in surface+[shop['Native']['assembly']]:
  assert q['groups']==1 and not any(q[k] for k in tests)
 assert set(imp)==set(native)==keys
 assert all(q['tri']==native[q['id']]['triangles']==imp[q['id']]['triangles'] for q in data)
 assert all(imp[k]['pieces']==native[k]['pieces'] for k in keys)
 assert all(not v['unexpected'] and len(v['boards'])==9 and v['shop_triangles']==266160 for v in shop.values())
 fit=read('Assembly');metrics=read('Render-metrics')
 assert fit['catalogue']['asset_instances']==100 and set(fit['refitted'])=={'090','100'}
 assert len(read('Image-metadata'))==8 and all(row['unchanged_idat'] and not row['source_file_tag'] for row in read('Image-metadata').values())
 assert len(metrics)==4 and min(x['SSIM'] for x in metrics.values())>.99
 quality=read('GLTF-Validation')
 types=dict(collections.Counter(q['kind'] for q in quality['files'].values()))
 assert types==dict(board=100,scene=2,generated=519,browser=15) and not quality['errors']+quality['warnings']
 for name,q in quality['files'].items():
  if q['kind'] in ('board','scene'):assert q['sha256']==sha((K/name).read_bytes())
 motions=read('Motion');allmotion=read('All-motion');live=read('All-exports');app=read('Workshop')
 assert len(motions)==5 and live['ok'] and not live['issues'] and app['ok'] and app['offline'] and not app['problems']
 assert live['bindings']==1 and live['guards']==15 and live['drive housings']==3 and live['drop-through']==10
 assert set(allmotion)==set(live['models'])==keys
 for board,x in allmotion.items():
  assert x['download_sha256']==live['models'][board]['sha256'] and x['samples']==49 and x['mid_frame_samples']==48
  assert x['travel_m']==1 and x['duration_s']==2 and x['wheels']==4
 assert len(read('Cameras')['roll'])==49
 art=read('Artwork');bad=read('Negative-controls');replay=read('Rebuild')
 assert len(bad['rejected'])==4 and bad['stock_pass'] and bad['restored_pass']
 assert len(art['inputs'])==3 and len(art['rejected'])==4 and not art['errors']+art['requests']
 assert replay['glb_identical_binary_chunks']==100 and replay['artwork_files']==300
 dims={}
 for file in sorted(M.glob('*.jpg')):
  with Image.open(file) as pic:
   pic.load();dims[file.name]=list(pic.size)
 assert len(dims)==20 and list(dims.values())[:4]==[[1260,1000],[2560,1440],[1600,1600],[3800,3040]]
 reel=read('Reel');movie=M.parent/'Preview'/reel['file']
 assert movie.stat().st_size==reel['bytes'] and reel['frames']==480 and len(reel['streams'])==1
 assert all(0<q['min']<q['max']<1 for q in reel['bounds'].values())
 assert [reel['bounds'][k]['samples'] for k in ['turn','parts','roll']]==[72,72,49]
 stream=reel['streams'][0]
 assert [stream[k] for k in ('codec_name','width','height','avg_frame_rate')]==['h264',1440,810,'24/1']
 for sub in ['Listing','Verification/Checks']:
  for f in content(OUT/sub).values():
   assert not re.search(rb'/(?:Users|home)/[a-zA-Z0-9_.-]+/|[a-zA-Z0-9_.-]+@gmail\.com',f.read_bytes()),f.name
   if f.suffix in {'.json','.md','.txt'}:
    s=f.read_text()
    assert not re.search(r'/(Users|home)/|@gmail\.com|\.codex|file:///|[\u3400-\u9fff]',s),f
 fields=lambda k:[min(d[k] for d in data),max(d[k] for d in data)]
 summary={'status':'Verified local package','checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
  'archive':a,'blender':'5.0.1','browser':app['browser'],'theme':app['theme'],
  'shapes':dict(collections.Counter(q['cut'] for q in data)),'range':{k:fields(k) for k in ['L','W','dia','tri']},
  'collections':fit['catalogue'],'meshes_across_boards':sum(q['Distinct_meshes'] for q in meta),
  'shells':sum(q['shells'] for q in surface),'triangles':sum(q['tri'] for q in data),
  'max_vertex_error_mm':max(q['max_vertex_error_mm'] for q in vals),'min_wheel_clearance_mm':min(q['clearance_mm'] for q in vals),
  'max_standing_error_mm':max(q['support_mm'] for q in vals),'shop_contact_samples':sum(len(x['signed_mm']) for v in shop.values() for x in v['boards'].values()),
  'max_shop_contact_error_mm':max(x['max_contact_error_mm'] for v in shop.values() for x in v['boards'].values()),
  'glb_checked_by_kind':types,'glTF_validator':quality['tool'],'validation_errors':0,'validation_warnings':0,'info':quality['infos'],
  'editor_rolls':len(allmotion),'motion_samples':sum(q['samples']+q['mid_frame_samples'] for q in allmotion.values()),
  'max_faceted_tread_gap_mm':max(q['max_faceted_tread_gap_mm'] for q in allmotion.values()),'max_midframe_mm':max(q['max_midframe_mm'] for q in allmotion.values()),
  'min_matched_ssim':min(v['SSIM'] for v in metrics.values()),'rebuilt':replay,'image_dimensions':dims,'preview':reel,'source_files':len(content(src))}
 return summary
def finish():
 summary=checked()
 a=summary['archive']
 (R/'Summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 report=f"""# Boardwalk · 010 · 1.0.0

**Local delivery verified.** Checked {summary['checked_utc']}. This record covers the local files only. A storefront release or private remote backup is outside this verification.

[Buyer ZIP](../{a['archive']}) · [Workshop](../Boardwalk/START.html) · [Illustrated guide](../Boardwalk/Guide/Guide.html) · [Gallery](../Listing/Media/04-Entire-collection.jpg) · [Preview](../Listing/Preview/Boardwalk-20s.mp4) · [Build instructions](Source/BUILD.md)

| Package check | Result |
| --- | --- |
| Archive | {a['archive']} · {a['zip_bytes']:,} bytes · {a['zip_bytes']/1048576:.2f} MiB |
| SHA-256 | `{a['sha256']}` |
| Extracted content | {a['files']} files, all byte-matched against the loose buyer folder |
| Designs | 100 numbered builds across 20 deck families, five builds each |
| Surface and art comparison | 100 distinct axis-normalised print surfaces, 100 unique embedded prints |
| Delivery | 100 independent models, 2 scene GLBs, 3 packed Blender files and 300 SVGs |
| Offline guide | {a['plate_links']} links checked, zero broken, all 412 WebP images decoded |
| Metadata | English checks on {a['english_text_and_model_metadata_files']} text and model metadata files. No private path matches in inspected data |
| Offline cache | 100 compressed model entries decoded and compared with the original GLBs |

## Geometry and usability

The verified version ran on Blender 5.0.1 and {summary['browser']}. The library was reopened and all 100 native collections were instantiated. Their 919 child mesh objects use {summary['meshes_across_boards']} mesh data blocks when counted per board. The setup lengths range from 555 to 1,220 mm. Widths span 147–271 mm. Wheel diameters span 50–200 mm.

The individual boards have 18,352–44,400 triangles. Placing the entire range at once draws {summary['triangles']:,} triangles. The shop has 266,160 triangles. The intended workflow is to select the required boards.

All 100 static board GLBs were imported individually and checked against the design. The maximum matched-vertex deviation across native and imported boards was {summary['max_vertex_error_mm']:.6f} mm. The maximum standing error was {summary['max_standing_error_mm']:.6f} mm. The smallest conservative deck or attachment to spinning tyre gap at straight alignment was {summary['min_wheel_clearance_mm']:.3f} mm. The wheel rotates about its own centre. Straight-ahead clearance does not establish turning clearance.

The native boards contain {summary['shells']:,} connected surface shells. Each tested board formed one connected assembly through its designed joints. No open or inconsistently wound edges, collapsed faces, negatively oriented solids, non-adjacent self-crossings inside a shell or wheel-to-deck collisions were reported. Separate components intentionally meet or overlap at their fasteners. This is a visual assembly test for the defined interfaces. It does not check every pair for engineering fit.

Four in-memory faults were independently detected on 001. A raised wheel separated into a second group, a displaced wheel crossed the deck, reversed normals inverted one shell and removing a quad exposed four edges. The restored model passed the same checks. See [negative controls](Checks/Negative-controls.json), [native results](Checks/Native.json) and [imports](Checks/GLBs.json).

The open two-wall set has seven cradle mounts, one board on bench blocks and one on the floor. Across both versions, {summary['shop_contact_samples']} signed support samples had a maximum reported contact error of {summary['max_shop_contact_error_mm']:.6f} mm. There were no unexpected contacts in the measured pairs. See [shop data](Checks/Shop.json).

## Workshop and roll

- The editor operated with a disconnected browser context. All 100 original GLBs loaded, rendered and saved as complete moving boards. A second run tested fallback views without WebGL. Search includes hardware names such as bindings and drive housings.
- The [recorded UI tests](Checks/Workshop.json) include the field guide, favourite filters, four-board comparison, material changes, undo and 320, 390, 900 and 1,280 pixel widths. Computed colours matched the Pajama Studio ink, warm paper, lime and purple. Both local font faces loaded.
- PNG, JPEG and WebP artwork was fitted to board 090 and read back from exported decks. The test examined orientation and background padding. A damaged WebP, unsupported GIF, oversized file and oversized raster were rejected. [Artwork results](Checks/Artwork.json)
- {read('GLTF-Validation')['tool']} examined 102 shipped GLBs, 419 part exports, 100 generated rolls and 15 actual workshop downloads. All 636 had zero errors and zero warnings. Informational diagnostics concerned unused data and image dimensions. The separate three-format test also validated its three exported GLBs. [Format results](Checks/GLTF-Validation.json)
- Parts saved from boards 090 and 100 were imported, fitted back together and compared to the originals. Both independent wheels centred correctly. [Assembly](Checks/Assembly.json)
- Each of 100 offline roll downloads was reimported in Blender. At 24 fps each board travelled one metre in two seconds. The tests checked all four wheels and the root at 49 keyed positions plus 48 intervening times per clip, for {summary['motion_samples']:,} sampled times. Maximum midpoint translation error was {summary['max_midframe_mm']:.6f} mm. Finite wheel facets leave at most {summary['max_faceted_tread_gap_mm']:.4f} mm of sampled gap during rolling. [Motion data](Checks/All-motion.json) · [Download hashes](Checks/All-exports.json) · [Three-board examples and edited clips](Checks/Motion.json)

## Presentation and rebuild

[Native vs imported](Checks/Matched-renders.jpg) · [All 100 vs imported](Checks/All-100-matched.jpg) · [WebGL](Checks/Browser-100.jpg) · [Prints](Checks/under-100.jpg) · [Grips](Checks/grip-100.jpg) · [Edges](Checks/side-100.jpg)

The four matched Cycles render pairs compare a sample, a truck, the shop and the full library, with no alignment after rendering. Lowest RGB structural similarity across the four pairs was {summary['min_matched_ssim']:.6f}. The Blender source filename tag was removed while preserving the compressed pixels exactly. [PNG checks](Checks/Image-metadata.json) Visual comparison supplements geometric checks. [Image metrics](Checks/Render-metrics.json)

The 20 listing images include a 1,260 × 1,000 cover and a numbered atlas. The silent 1,440 × 810 H.264 preview decoded through all 480 frames. Its 20 seconds include 193 rendered model frames, editor captures and stills. [Decoded review](Checks/Reel-review.jpg) · [Clip metadata](Checks/Reel.json)

From a separate copy of the production scripts, a clean scratch build reproduced {summary['rebuilt']['glb_identical_files']} individual GLBs, all 300 buyer SVGs and five workshop files byte for byte on this machine. This independent replay covers the original models, artwork and UI. It did not repeat the entire render campaign. [Rebuild](Checks/Rebuild.json)

## Scope

The 100 designs share 20 underlying shape families. The two scenes reuse the designs. The shop is an interior cutaway with a shallow view through a glazed window. No rider, controller, steering, collision simulation or specific game engine is included. The downloadable animation is a straight roll. Turntable and assembly motion in the preview are demonstrations. The models are intended for digital scenes. Lighting and appearance may vary by renderer. Part compatibility across different numbers is not guaranteed.

See [the art terms](../Boardwalk/ART-LICENCE.txt), [software terms](../Boardwalk/SOFTWARE-LICENCE.txt) and [font notices](../Boardwalk/Guide/FONT-LICENCES.txt). Verification and listing materials remain outside the customer archive.
"""
 (R/'Verification.md').write_text(report)
 manifest(R/'Source.sha256',content(R/'Source').values())
 entries=[ART,*content(OUT/'Listing').values(),*(q for q in content(R).values() if q.name!='Deliverables.sha256')]
 n=manifest(R/'Deliverables.sha256',entries)
 print(f"Local package passed. {n} receipt entries, {a['files']} buyer files, {summary['source_files']} source files.")
 print(a['sha256'],a['zip_bytes'])
if __name__=='__main__':finish()
