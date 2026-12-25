# Room to Talk 1.0.0 · private production files

These are the production sources, separate from the deliverable. The public package includes the optional GPL software and its source. It does not contain production scripts, private receipts or backup links.

## Environment

The release used Blender 5.0.1 with its bundled Python, Python 3.14 for pack checks, Node 26 with sharp 0.34.5 and Playwright 1.62.1, Chromium 153 and Assimp 6.0. The production renders used Metal on Apple silicon. The layout scripts use local system typefaces. Colors, typography and binary encodings can differ between platforms. No scene requires an external image file. Local UI tests restrict requests to the generated folder and its object URLs.

## Run from the source folder

Use fresh, separate directories outside this folder. Make the Node packages available to the command line and place Assimp on PATH. Chromium may use the Playwright-managed browser. Supply an executable with --browser to choose a different local copy.

    python3 rebuild.py --blender /path/to/blender --out ../release --work ../build

Append --cpu for a CPU render. Use --list with the same arguments to see step names. A failed managed build can continue with --resume followed by its first unfinished step. Production calls are listed in rebuild.py. They use an isolated Blender profile. The optional --previous path supplies a prior Items.json for a geometry comparison. It supplies no meshes to this release.

- Room-specific files define geometry and poses. Registry and layouts define the nine collections, pivots and scene recipes.
- Build writes the models. Icons creates the 400 thumbnail renders. Photography creates the assembled images. All runs use the same geometric definitions.
- Atlas, the add-on template and the Studio files create both local tools. Test scripts check them via actual installation, exported files and local browser interactions.
- The guide, listing text, press sheets and acceptance notes are generated locally. The final ZIP contains only the Room-to-Talk folder. The archive is extracted and the on-disk checks run again.
- backup.py is an optional local staging helper for a split private recovery copy. It does not upload anything. A normal rebuild needs no store account or cloud connection.

Verify the new release by its freshly generated checksums. Blender saves and GPU renders are not byte-deterministic. Do not replace an already released binary during a rebuild.
