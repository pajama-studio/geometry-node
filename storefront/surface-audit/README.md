# Surface check for standalone GLBs

This is a private studio QA tool. Run in a fresh working directory using Node 22, a C++17 compiler and a little-endian host. Three.js r180 and glTF Validator 2.0.0-dev.3.10 were used here. Install the listed packages with `npm install --ignore-scripts` if needed.

```sh
node inspect-glb.cjs /path/to/your/GLBs --out ./inspection
node inspect-glb.cjs /path/to/one.glb --frames 8 --strict --out ./motion-check
```

The tool expands visible indexed and unindexed triangles, node transforms, reflected transforms, instancing and sampled skinned geometry into a separate stream for **every** scene. Never concatenate alternative scene or LOD streams. Embedded images are ignored. External references and non-triangle primitives stop the run. The tool uses metres. It does not run an application-specific deformation shader or guess which surfaces should be welded. Frame sampling is optional, spaced evenly over each clip, excluding the repeated end. For dense animation, add targeted poses around contact frames. Do not point the output at a source directory.

Report.json has one row per inspected stream. `fullSame` and `fullOpposite` compare entire triangles within 0.002 mm. `partialSame` and `partialOpposite` record coplanar patches. `closeSame` and `closeOpposite` flag parallel overlaps within 0.2 mm. Areas are per pair in square metres and can count a region multiple times. `bitSame` and `bitOpposite` independently check identical coordinates, including reindexed triangles. The strict option fails on complete overlaps, zero area or validator warnings. The operator must still examine partial and close pairs. Use `--retain` to keep intermediate triangle streams if needed. This can take considerable disk space. Use `--geometry-only` only for a separately validated input.

Each geometry ID has a CSV of pair evidence, with zero-based triangle numbers and object numbers. Look up the object names and first triangle offsets in the named objects JSON. CSV column order is type (0–5, as listed above), face A, face B, object A, object B, projected overlap area, normal separation, three centre coordinates, three normal components and visibility evidence. Read find.cpp for exact thresholds and clipping details. repeat.cpp is independent of the clipping implementation. Always verify both sides, front, rear, roof and underside, switching distances, live loading, UVs, colours and draw order. A small isolated contact patch can be structurally correct.

## Internal evidence

The Studio directory contains the run-specific analysis code as a record, independent of the generic reader. It expects a read-only snapshot of the original game's private sources, exported models, the Grove release and intermediate stage inputs defined through MW, OUT, GH, QA and W. These sources are not distributed here. Earlier sweeps are evidence of a dated snapshot and are not a universal build command. Use prepare-review.py at the root of the report to produce a separate, input-verified trial overlay. Never run an old staging script against an existing working delivery.

Run the independent geometry smoke checks from a scratch copy of this directory. Python requires NumPy.
```sh
mkdir -p build/meshes build/results
c++ -O3 -std=c++17 find.cpp -o build/find
c++ -O3 -std=c++17 repeat.cpp -o build/repeat
python3 test.py
```
