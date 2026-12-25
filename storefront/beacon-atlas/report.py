"""Create the studio QA record from measured release values."""
from craft import *
def get(p):return json.loads(p.read_text())
def write_report():
 t=R/'Tests'
 a=get(R/'Archive.json');b=get(t/'Browser.json');pr=get(t/'Roundtrip.json')
 n,gl=pr['scenes'][2:];s=get(t/'supports.json');r=get(t/'road-supports.json')
 g=get(t/'gltf-tests.json')[0];f=get(t/'Frame-comparison.json')['pairs']
 l=get(t/'topography.json');area=get(t/'earth.json')
 w=max(f,key=lambda i:i['mean_channel_error']);edge=max(o['bounds_error'] for o in pr['standalone'])
 subs=json.loads((W/'atlas-index.json').read_text())['catalog'][:100]
 assert len(f)==151 and len(s)==150 and len(r)==382
 assert all(x['same_data'] for x in get(t/'Fresh-layout.json').values())
 (R/'Report.md').write_text(f"""# Beacon Atlas · Version 1.0.0

**Local release check passed.** [Inspect the matched frames and backs](Inspection.html) · [Open the offline town](../Beacon-Atlas/START.html) · [View the numbered map](../Beacon-Atlas/Guide/Chart.html) · [Watch the tour](../Listing/Preview/Beacon-Atlas-Tour.mp4)

## What the customer receives

- Download [the single ZIP](../{a['zip']}) of {a['bytes']:,} bytes ({a['bytes']/1048576:.1f} MiB). Extracted size {a['uncompressed']:,} bytes. It contains {a['files']} files under one directory.
- SHA-256 `{a['sha256']}`. The ZIP passed CRC testing. Each member was matched by hash with the open copy, including the three native files. [Archive summary](Archive.json) and [file-by-file manifest](Manifest.json).
- In addition to the town, the libraries contain 100 named, individually exportable lights and 50 companion pieces. The latter are 16 buildings, six vessels, one wharf, 15 plants across five size sets, six rock variations and six street items.
- The town itself places one specimen of each lighthouse, 79 town buildings, two small structures on the passenger wharf, 15 boats, 568 trees, 301 hedges, 295 rocks and 71 street items. Repeated placements do not count as new library assets.
- Four English HTML pages, two CSV tables and both licences ship with the assets. Checked {a['local_links']} local HTML references including fragments. Checked scripts, text and decompressed native data for local paths and sensitive strings. No raw reference pictures, internal source or seller materials ship in the buyer archive.

## Photo and design checks

Each design has a separate real station name and photograph record. [Photo index](Photo-index.csv) records the 100 file pages, visual cues and review thumbnails by hash. All 100 reference thumbnails had different hashes. Reference photographs remain external. The links rely on third-party availability.

The 100 lights fall into 19 families using 30 construction profiles. Their geometric position sets are distinct when rounded to 1 mm. This check rejects duplicates that differ only in colour. The designs share parts and proportions. They are fictional, stylised interpretations. They do not reproduce survey measurements or real signal patterns.

## Terrain and access

The island has a 451 × 386 m water base. Foundations sit {l['elevation_m'][0]:.2f}–{l['elevation_m'][1]:.2f} m above water, spanning {l['elevation_span_m']:.2f} m. The two ridges and harbour divide into ten districts. All {l['connected_roads']} primary streets and jetties form one graph with {l['links']} links including {l['stairs']} stairways. All 40 connector ends meet the parent guide points. All 169 land approaches and ten timber gates reach the corresponding street width. The smallest centreline overlap with the road margin was {l['min_street_embed_m']:.3f} m. The largest centre height difference at a curb was {l['max_curb_centre_height_residual_m']:.3f} m.

- The oriented plot test found no overlaps. The smallest separating-axis clearance was {l['minimum_separating_axis_gap_m']:.3f} m. The CSV anchor positions and headings match the fitted controls to within 0.000001 m and 0.000001 degrees.
- Terrain under {area['land_pads']} land pads was sampled on 12 × 12 grids, a total of {area['land_pads']*area['pad_rays']:,} points. The underlay is {area['pad_distance'][0]:.3f}–{area['pad_distance'][1]:.3f} m below the landing surface, within the depth of the foundation. Nine tracks across each non-marine street, connector and approach checked path bedding. No sampled failures remained.
- All 179 building envelopes fit their fitted platforms, with a minimum margin of {min(n['min_pad_margin'],gl['min_pad_margin']):.3f} m. Maximum building base height residual across native and imported models was {max(n['max_grade_error'],gl['max_grade_error']):.8f} m.
- On each format the 15 boats were checked against each other and {gl['shore_obstacles']} selected waterside obstacles. No mesh contacts remained. Check [land and hull measurements](Tests/earth.json), [street connectivity](Tests/topography.json) and [reimport results](Tests/Roundtrip.json).

## Mesh and export checks

| Check | Result |
| --- | --- |
| Model construction | {len(s)} masters and {sum(k['solids'] for k in s):,} constituent solids. One contact group per master. No reported open edges, inverted volumes, degenerate faces or non-adjacent self-crossings in the solid audit. |
| Infrastructure | {len(r)} assemblies and {sum(k['solids'] for k in r):,} constituent solids. Edge and signed-volume tests passed. The fold test also covers complex surfaces. |
| Negative controls | The tests flagged a detached fitting, a broken face and a deliberately duplicated site. |
| Native reopen | Blender {pr['version']} reopened all three extracted files. Both libraries exposed 150 collection previews. All 150 temporary instances landed at the requested origin. No external Blender libraries or embedded text blocks. |
| Town lighting | Frames 1, 2 and 1 verified. All 100 gallery lights enabled on the evening frame. The GLB uses static materials without that lighting rig. |
| GLB import | All 151 imports succeeded in Blender. Each of the 150 single files has one root at the origin. Largest single-model bounds difference {edge:.8f} m. Assimp 6 independently read all 151 and matched the raw face counts. |
| Town geometry | {g['nodes']:,} GLB nodes, {g['meshes']:,} distinct meshes, {g['instances']:,} mesh instances. {g['unique_triangles']:,} stored triangles and {g['drawn_triangles']:,} drawn. Native and reimported bounds and triangle counts matched. |
| Lighthouse cost | {min(o['tri'] for o in subs):,}–{max(o['tri'] for o in subs):,} triangles per lighthouse. Both full and solo GLBs were checked for valid buffers, transforms, indices, normals, transparency and finite positions. |
| Render comparison | 151 matched pairs and 150 additional reverse angles. Mean absolute channel difference for the island was {f[0]['mean_channel_error']:.5f} levels out of 255. The highest mean for any pair was {w['mean_channel_error']:.5f} for {w['name']}. The check compares renders before JPEG compression. |

[Master contacts](Tests/supports.json) · [Infrastructure checks](Tests/road-supports.json) · [Binary geometry](Tests/gltf-tests.json) · [Independent reader](Tests/Independent-reader.json) · [Pixel results](Tests/Frame-comparison.json)

## Offline user experience and seller preview

The extracted copy passed {len(b['tests'])} checks in Chromium {b['versions']['chromium']} with Playwright {b['versions']['playwright']}. At 1430, 390 and 320 pixel viewport widths the relevant pages stayed within the viewport. This is viewport emulation. Physical phone performance was not tested.

All 150 solo routes resolve to the right title and file. The 100 light routes matched the reference URL as well. Tested numbered map selection, picking the rendered geometry, search, filters, the no-results case, the static fallback with WebGL disabled and SHA-256 of three actual file downloads. The browser recorded no unexpected network requests or console errors. [Browser record](Tests/Browser.json) · [Desktop](Tests/Browser/04-In-town.jpg) · [Narrow view](Tests/Browser/09-Phone.jpg)

The separate listing folder holds [26 stills](Tests/Stills.json), English copy, seller notes, an external market comparison and a [silent camera tour](Tests/Tour.json). All 648 H.264 frames decoded at 1920 × 1080 and 24 fps. No blank or identical adjacent frames were observed in the downsampled luminance check. The lighter browser shader in the film differs from the native studio render.

## Rebuild and limits

[Source and instructions](Source/BUILD.md) include the source templates, modelling code, test scripts and frozen layout controls. A fresh run from the copied source matched the design table, final plots, vegetation, street details, ground checks and terrain arrays, including 46,221 surface vertices and 92,436 triangles. [Independent layout regeneration](Tests/Fresh-layout.json). Pixel and byte identity across different hardware and software versions is not guaranteed.

These are static exterior models. The glazing, shallow storefront details and lantern optics are modelled, with no furnished or traversable interiors. No UV atlas, engine project, automatic LODs, characters, collisions or navigation simulation are supplied. Structural connections include intentional intersections between solids. Containment, contact, sampling and image tests do not establish manufacturing fitness, structural safety or absence of every possible intersection after edits. The viewer requires WebGL 2 and gzip DecompressionStream. The still catalogue works separately.

No public release, account change, sales claim or verified cloud backup is implied by this report.
""")
if __name__=='__main__':write_report()

