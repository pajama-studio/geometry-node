# Bellwater backyard · Cat lift

One local prototype. The original eight timber and footing components are baked into `stock.json`. The geometry pipeline does not open another product. Only the scale and film proofs need the local cat models.

## Rebuild the editable files

Start in this directory with NumPy available to Python and Blender 5.0.1. By default the output is `build/out/Model`. Choose a fresh `H` directory for a separate revision. The source .blend has four controls on BellwaterLift and requires no external code to open.

```sh
export W="$PWD/build" H="$PWD/build/out" PYTHONDONTWRITEBYTECODE=1
export BL="/Applications/Blender5.app/Contents/MacOS/Blender"
export SD="$PWD/../surface-audit" LW="$PWD/../longwind"
function catlift_blender() {
  nice -n 13 "$BL" -b --factory-startup --disable-autoexec -t 4 --python-exit-code 1 \
    --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
python build.py
catlift_blender native.py
catlift_blender verify.py
python proof.py
```

## Studio-only checks and renders

Set `MW` to the local Mini World checkout, `CAT` to the studio 012-Shop-Cats release folder. Both are read-only references. Set `CATGLB=$CAT/Shop-Cats/GLB/001-Pip.glb`, `CATGAME=$MW/web/public/art/cat-v2`, and `GAIT=$MW/web/gait.js`. The inspection scripts use the studio Three r180 and validator modules. The runtime checks load the game's installed Three 0.185.1, meshoptimizer and glTF Transform modules. Playwright and FFmpeg are used for the final guide and movie tests.

1. Run `node measure.cjs`, `node cats.cjs` and `node idle.cjs`. Keep the resulting cat gauges and poses in the ignored work area. Run `python clearance.py`, `python film_clearance.py`.
2. Run `node mobile.cjs` followed by `CHECK_COMPRESSED=1 node runtime.cjs` and `python packed.py`. Preserve the parent nodes when compressing. The game pair is written only after a successful decode, triangle comparison and forward/reverse motion test.
3. Run `node "$SD/inspect-glb.cjs" "$H/Model" --frames 108 --strict --out "$W/surfaces"`. Repeat with `"$W/mobile"` and `"$W/mobile-check"`, using the native game version of Three.
4. Run `catlift_blender inspect_photo.py -- full Partners Through Loft`, then `catlift_blender film.py -- 0 133`. These use the exported files. The carrier action spans frames 0–108. The ladder state swaps at 114. Keep the renders sequential. Copy `build/film/000.png` to `$H/Preview/Boarding.png`. Encode `build/film/%03d.png` at 24 fps as H.264, Rec.709, yuv420p with fast start to `$H/Preview/LiftOnce.mp4`.
5. Copy `START.html` to `$H/`. Run `python finish.py stage`, `node guide-check.cjs` and `python finish.py`. Check the extracted files with `CHECK_ROOT="$W/unpacked/Bellwater-Cat-Lift" node guide-check.cjs` and reopen the extracted Blender and GLB files using that directory as `H` for `verify.py`.

The handoff contains only this mechanism, its measurements and rendered previews. The game, simulation code and scale cats stay out of it.
