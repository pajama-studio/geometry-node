# Boardwalk production source

Internal source for the 010 collection. The buyer receives only the single ZIP at the root of Output. The original print and grip artwork, deck templates, fixtures, furniture and motion are generated from the files here. No photographs, reference downloads, online APIs, host applications or prior products are needed as art inputs.

## Build in a fresh folder

Run the shell commands from a writable copy of this directory. The verified production environment used macOS, Blender 5.0.1 with its built-in glTF extension, Chrome 159.0.8154.108, Python 3.11.5, Node 22.22.2 and FFmpeg/ffprobe 9.0.2 with libx264. The commands below install development dependencies in a temporary working directory. Network access is used only during setup. Paths should be absolute. Override BL and BW_CHROME for other application locations. Set BOARD_CPU=1 to render on CPU when needed.

```bash
export BW_SCRATCH="$(mktemp -d)"
python3.11 -m venv "$BW_SCRATCH/venv"
. "$BW_SCRATCH/venv/bin/activate"
python -m pip install numpy==2.4.6 Pillow==10.0.1 zstandard==0.19.0
npm install --no-audit --no-fund --no-save --prefix "$BW_SCRATCH/dependencies" sharp@0.34.5 playwright@1.62.1 esbuild@0.27.3
npm install --no-audit --no-fund --no-save --prefix "$BW_SCRATCH/webdev" three@0.180.0
npm install --no-audit --no-fund --no-save --prefix "$BW_SCRATCH/type" @fontsource-variable/nunito@5.3.1 @fontsource-variable/jetbrains-mono@5.3.1
npm install --no-audit --no-fund --no-save --prefix "$BW_SCRATCH/validate" gltf-validator@2.0.0-dev.3.10
bash build.sh
cd "$BW_SCRATCH/Output"
shasum -a 256 -c Verification/Deliverables.sha256
```

The build refuses to reuse a previous Output or verify directory. The workshop itself has no dependency installation step. Browser checks run in disposable, offline contexts against the local files. No marketplace operations are part of this build.

## Production sequence

1. The press table and drawing code generate a unique underside illustration and a grip pattern for each setup. SVG paths are rasterised locally for embedded textures.
2. The original geometry code works in millimetres. Blender stores metres, with +Y toward the nose and Z up. The export uses the standard glTF Y-up conversion. The first export provides individual models and the part index.
3. Four views of every board provide the catalogue, masks and library tiles. The second export marks 100 collection assets and creates the three-board rolling study. The corner shop is built separately.
4. The editor and field guide are built from local assets. The first browser pass captures the actual controls for guide illustrations. The second checks the completed guide. Reuse the shared Pajama Studio palette and the two licensed fonts for future tools.
5. Archive validation reads a fresh extraction. It inspects unpacked Blender data, caches, links, templates, artwork, names and buyer copy. The main geometry checks reopen the native files and reimport all GLBs from that extraction. The viewer checks exercise real downloads, all 100 rolling clips and the four main viewport widths.
6. The negative controls intentionally break disposable copies in memory. Artwork tests check three image formats and four failure cases. Final media uses the extracted geometry with real 3D transforms. The encode is independently decoded and sampled.
7. The final script collects the results, saves a self-contained source snapshot and writes relative SHA-256 manifests. Inspect the contact sheets and video before approval. File timestamps, Blender session metadata and rendering can differ on another host. A new build produces its own checksums.

## Output boundaries

- Boardwalk/ is the extracted customer folder. Boardwalk-v1.0.0.zip is its only store download.
- Listing/ contains English copy, release guidance, rendered images and a silent preview.
- Verification/ contains build source and test evidence. Keep it private. The contact sheets, QA downloads and videos are excluded from the buyer ZIP.
- The package is a digital scene collection. The wheel checks cover straight spinning and sampled keyframes. They do not test steering, forces or real-world equipment performance.

