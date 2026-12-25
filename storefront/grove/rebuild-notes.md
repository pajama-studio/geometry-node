# Bellwater Grove | Private production source

The fixed species table is in data/atlas.json. The geometry comes from the plant recipes, branching code, cut leaf profiles and surface ridges. The final pruning list is version-specific. Preserve the order of generated pieces. Keep this directory private.

## Recovery

Use a clean copy of Source on macOS. The reference build used Python 3.11, NumPy 2.4.6, SciPy 1.17.1, zstandard 0.19.0, Node 22, a C++17 compiler, Blender 5.0.1 and Playwright Chromium. Install the pinned packages with `npm install`, then `npx playwright install chromium` if needed. The original embedded fonts and their notices are in assets. The optional film requires FFmpeg with x264.

Run `bash rebuild.sh sample` for one example from each of the ten families. Run `BL="/path/to/blender" bash rebuild.sh` to make the full set. Use a new working copy, or set W and H to new absolute paths for scratch and release. The default outputs are build and rebuilt. Set MOVIE=1 to add the 192-frame silent clip. Run the full verification pass on the resulting archive before distributing anything. This is a local build only. No upload code or account configuration is included.

## What can be repeated

The program rebuilds 300 buyer tree files, the private game geometry, static garden, native collection, browser content, render plates, guides and buyer archive. It exercises all three tiers, support, geometry, browser downloads, colour data, custom attributes, the extracted Blender scene and native imports. The scan covers individual meshes, the native collection, and nine evaluated native garden frames. The game-specific distance, placement and wind tests in the original records require the corresponding outside game snapshot. Those results are historical evidence, separate from this standalone rebuild.

The native save and render hashes can vary with the renderer, font system and software versions. Compare observed geometry and images. The original archived product is authoritative for the release checksum. Changing the plant recipes can invalidate the versioned pruning indices. Review generated examples again when changing those recipes. Use the product-specific art licence for assets. Respect the separate software and font notices in the customer download.
