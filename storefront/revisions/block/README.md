# Quayside · Block production notes

These tools live in the isolated storefront project. They do not require the website, running services, remote assets or add-on installation. Use Blender 5.0.1, Python 3.12 with Pillow, Node and sharp. Use the original archived Quayside-v1.0.1.zip for the earlier storefront. The release script checks its digest and includes its extracted files under Original. It writes one new buyer ZIP. Use a dedicated directory named Quayside-Block.

From the storefront directory, set BLENDER to the Blender executable, LEGACY to the original archive path and OUT to the new output directory. The Verification/Source copy has the same relative layout. Blender references are resolved from the scripts' own directory.

    set -e
    export BLENDER_USER_CONFIG="$PWD/build/config"
    export BLENDER_USER_SCRIPTS="$PWD/build/scripts"
    mkdir -p "$PWD/build/block" "$BLENDER_USER_CONFIG" "$BLENDER_USER_SCRIPTS"
    for step in district catalog compose check portable houses_test openings renders adjacent
    do
      "$BLENDER" -b -t 8 --factory-startup --python-exit-code 1 -P "block/$step.py"
    done
    node block/gallery.cjs
    python3 block/release.py "$LEGACY" "$OUT"
    (cd "$OUT" && shasum -a 256 -c Verification/SHA256SUMS.txt)

The original development previews and before/after design studies are optional history. They are never used for the shop or buyer media. The final render list is in renders.py. For a quick inspection set PROOF=1 and SELECT="24 43 53 54" for that command. Clear them before running the full render. Do not distribute the stacked drafting file Library.blend. The arranged library is Modules.blend.

The geometry checks run on freshly opened scenes. portable.py builds the self-contained GLBs with simplified materials and loads them in fresh Blender scenes. houses_test.py tests independent parenting, roof coverage and the 6 m road extension. openings.py checks cut wall openings, the stairwell, and views through the upper windows of the Blue Rowhouse. adjacent.py places the two layouts on a shared road. The contact sheets use only actual model renders. The media comparison includes a studio-lit reimport of the stand-alone Boat Works GLB.

The generation process can produce different compressed bytes between runs. The ZIP verification and hashes apply to the exact release just built.
