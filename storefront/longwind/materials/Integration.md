# Longwind · Art handoff

All locations in manifest.json resolve under the sibling **Longwind/** folder. Use each row's key, such as `longwind/085`, as the stable ID. The numeric string is three digits. The cn field is for the internal bilingual registry. Keep this folder outside the customer ZIP and out of public builds.

| Route group | Studio zone | Plot reference | IDs | Example |
|---|---|---|---|---|
| Firwood | fir | 2, −2 | 001–020 | 01-Firwood |
| Salt Lake | salt | 4, −2 | 021–040 | 02-Salt-Lake |
| The Glen | glen | 3, −2 | 041–060 | 03-The-Glen |
| Barley Farm | farm | 2, −1 | 061–080 | 04-Barley-Farm |
| Old Railway | rail | 4, −1 | 081–100 | 05-Old-Railway |

The plot pairs identify the proposed regions. They are not world transforms. For a single drop-in example load GLB/Displays/Mid/05-Old-Railway.glb. For individual pieces, the levels array contains near, middle and distant alternatives in that order. Match the detail field exactly and verify the supplied hash when copying. Retain normals, vertex colour, alpha blending and double-sided surfaces. Provide ambient and directional light.

## Placement

- The source placement record uses Blender X, Y, Z in metres. glTF is right-handed Y up. Convert a source point to (X, Z, −Y) for a GLB scene. Rotate azimuth degrees about positive Y in glTF. Most front faces are +Z in glTF.
- The five displays have their own boards with different sizes. Ground elevation is 0 m at the surface. Terrain extends below it. Hide the paper backdrop, lights and camera when working from a native assembly for export.
- For a rebuilt scene, preserve its ground layer and replace the original placements using Route-layouts.json. There are 122 placement records. The larch in Old Railway reuses ID 003. Do not load the full display and add the same pieces over it.
- Use one representation per instance. Swap levels atomically under a single parent, keep the transform and transfer playback time modulo eight seconds. The examples contain no distance controller. Ground and decorations have their own scene meshes. No navigation, collisions or runtime changes are included.
- See Longwind/Guide/Guide.html for 3 m rail joints, the bridge drop, 0.15 m railheads, the hanging bag, the farm gate swing and an example weighing-shed transform. Keep the under-bridge gap clear.

## Interoperability

The straight, trestle, quarter curve and broken end match the existing Juniper Line head profile. In the test set 63 joint pairs and 54 nominal vehicle fits crossed the library boundary. The mixed-library test did not simulate a running train. The forest uses two new route-specific trees with folded leaves and branching. These GLBs contain no Grove wind fields. Keep Grove as a separate library if wind animation is required.

The package lives in its own directory. No repository, production server, deployed scene or account is modified by the handoff.
