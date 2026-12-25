# Bellwater · Skiff cat saddle

[Editable Blender master](Model/Bellwater-Cat-Saddle.blend) · [Neutral GLB](Model/Bellwater-Cat-Saddle.glb) · [Node coordinates](Model/anchors.json)

![Pip on the centre thwart](Preview/Sitting.png)

## Fit in the boat

1. Use the centre of the underside as the origin. GLB axes are +Y up, +Z bow, +X port. Units are metres. Blender uses +Z up and −Y bow.
2. Replace the existing courier seat or temporary board in a test copy. Parent the saddle alongside the aligned hull. Use local position **(0, 0.416, 0)** in the boat group, identity rotation and unit scale. The sampled hull has its top face at 0.41589783 m. Use this exact height for surface matching in the DCC. The hull's 1.13 scale and −90° yaw apply to the hull only.
3. Match the rider’s foot origin to **PawPlane**. It is 0.122 m above the mount, giving a nominal height of 0.538 m in boat coordinates. Keep the hull’s waterline unchanged. Use **TailExit** for the centre of the stern scoop and **Bow** to check orientation.

| Measurement | Value |
| --- | --- |
| Width × length | 630 × 710 mm |
| Side allowance in a centred 650 mm opening | 10 mm each side |
| Flat contact area | X −140 to +140 mm, Z −230 to +290 mm |
| Highest point between Z −440 and −200 mm | 122 mm, level with the pad |
| Highest point of the side cheeks | 161.83 mm |

## Edit

The pan, port and starboard cheeks, canvas pad, piping, keeper and copper fittings are separate meshes. Moving the pad also moves the piping and its two markers. The fastening is attached to the port cheek. The copper caps share one editable mesh. Both files carry the wood and fabric maps internally.

The GLB has seven mesh primitives and 7,212 triangles. Preserve vertex colours, UVs, materials and named empty nodes on import. This is the detailed art master. Its silhouette and shading can differ from the procedural fleet seat.

[Isolated seat](Preview/Seat.png) · [Stern opening](Preview/Tail.png) · [Whole skiff](Preview/Installed.png) · [Fabric and hardware](Preview/Seams.png) · [Checks](Checks/Verification.json)

The boat and Pip appear only in the renders. The fit checks used studio animation samples aligned to the pad. Live controls, the network and secondary motion are outside this handoff.
