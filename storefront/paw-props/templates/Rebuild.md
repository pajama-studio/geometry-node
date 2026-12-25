# Rebuild and edit

The GLBs and Blender projects are ready to use. The scripts are optional. Extract the whole set to a writable folder and keep the index one level above this directory.

## GLB and motion maps

Use Python 3.11 with NumPy. The tested environment used CPython 3.11.5 and NumPy 2.4.6. The package contains no Python distribution, installed wheels or executable binaries.

From this directory, install the dependency in your own environment if needed. Then choose files by number, range or root name.

```sh
python -m pip install -r requirements.txt
python make_props.py 001 065-067 KiteWinch
python make_props.py all --replace
```

Output goes to the separate Rebuilt folder next to START.html. Use --replace only to refresh files in Rebuilt. The scripts leave the delivered assets untouched. A different version of Python, zlib or NumPy can change the exact binary output. No network access is needed to build when dependencies are installed.

## Native projects

Blender 5.0.1 includes its own Python and NumPy. Run a new background process from this directory. Replace blender with the path to the application executable if necessary.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python make_blend.py -- 001 065-067 KiteWinch
```

This makes full-detail projects under Rebuilt/Blender. The generator uses the Blender 5 action interface. File compression and internal project data can vary by build. For ordinary edits, open the delivered .blend and work on a copy.

## Combined asset library

To build the overview and the asset catalogues from the same editable functions, run the following in a separate background process.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python make_library.py --
```

The result goes into Rebuilt/Library. Keep both resulting files together. To refresh a previous rebuild, put --replace after the final --. Asset thumbnails use the original Guide/Thumbnails pictures. For your own changed designs you can substitute square JPEGs in a working copy before building. The library's empty display instances share collections. Each collection keeps its own named root, control drivers and stored action.

## Source map

- The shared shape and surface code is in bench.py, joinery.py, parts.py, nature.py, textiles.py and finish.py. The two texture patterns are calculated locally.
- catalog.py links each root name to its model function. The first five use tree.py, wharf.py and rest.py. Entries 006–010 use series01.py. Entries 011–020 use series02.py and so on through series10.py.
- controls.py defines the pose evaluator and clip sampler. Search for the root name in its series file to find the control limits, bindings, camera suggestion and demonstration curve. For the first five controls, see controls.py. Keep the stationary root and match the node hierarchy across both LODs.
- The workshop authors in metres with Z up. Export uses (x, z, -y). Part origins are specified in workshop world coordinates and converted to local coordinates when the assembly is centred. Rig channels already use the exported convention.
- rigging.py records line endpoints. exporter.py writes portable self-contained glTF files. native.py builds the equivalent editable objects and simple drivers.

For a safe first edit, copy the folder, find the `KiteWinch` schedule in series10.py and change the last duration from 6 to 8 seconds. Build 099 again, then use its new Rig JSON and both matching levels together. Rebuilds generate model and control data. The shipped catalogue and photographs stay as a reference to the original set.
