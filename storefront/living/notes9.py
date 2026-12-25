from leaflet import *
def guide(m):
 intro,body=timing(m,
 'Welcome to the Bellwater repair shop. A clock has lost its bearings, the tin robot has a bad shoulder and the harbour master can barely see out of his diving helmet. Pick one of 100 jobs. Stage the fault, lay out the parts or carry the repair through to the last turn.',
 'Choose <b>001 The hall clock</b>. Click <b>Broken</b> to spot the tilted twelve. Click <b>Parts</b> to lift the brass rim, the face and the cap out of the clock body. <b>Repaired</b> seats all three. Use <b>Compare</b> to open three reference views.',
 [('Counter','Six Near props. The clock sits on the raised shelf between the radio and fan. Put the matching 001 model at (−0.031, 0.934, −0.373) m, scale 1.02, yaw 0 and first pose 5 to reproduce its placement and timing.'),
  ('Hospital','Seven Near toys, from a horse with a loose rocker to a little red racer with a bent wheel. The robot lives at the front.'),
  ('Harbour','Seven Near nautical props. The largest bench has room for the helmet to come apart without striking the signal horn.'),
  ('Cloth','Seven Mid props. Watch the end rail lift off the loom and the handwheel come away from the sewing machine.')],
 """<h3>Placement and clearance</h3>
 <p>Every prop has a stable root at its support plane. Use that root to place it. Sliding parts can travel sideways or backwards well beyond the base. The front bench tops are at Y 0.757 m and the back shelves at Y 0.934 m. To replace a prop, use its position in the example JSON, check the new footprint, then apply the uniform scale, Y rotation and phase. Check clearance through the full loop.</p>
 <p><b>Three states.</b> At the default speed the fault is at 0 s, parts separate at 1.5 s and the object is restored at 3 s. It comes apart again at 4.5 s and returns to the fault at 6 s. Use the first, second and third states for a broken item on a shelf, a repair puzzle and a returned item. Show just one state at a time to avoid overlapping faces.</p>
 <p>These are illustrative exploded views. A fault can be a subtle twist, tilt or loose fitting. Parts float in the separated pose. Pins, mounts and fittings can overlap as they pass through a joint. The motion depicts the repair itself. A repaired item is a static prop, with no separate operating cycle or internal mechanism. There is no fracture system, physics or game logic. Use your own triggers to advance through the three states.</p>"""
 +pic('Diver','067. Notice the sloping crossbars on the viewing port before the repair.')
 +pic('Robot','049. A loose shoulder on a tin toy.')
 +pic('Detail','081. The same gramophone at both levels of detail.'),
 """<h2>Save a still or a one-way repair</h2>
 <p><b>Fit pose</b> pauses and frames the visible prop or highlighted part. <b>Fit loop</b> restores a wider view for movement. Choose <b>Save pose</b> to freeze the full model at any point on the timeline, including intermediate poses. Highlighting a part does not remove the rest of the model from this file.</p>
 <p><b>Repair clip</b> always runs from the fault through the separated pose to the repair. Its duration is half the chosen loop length, from 1 to 9 seconds. It ignores First pose and Reverse action. In your player, choose play once and hold the final frame. A viewer set to repeat will jump back to the fault. The full loop is symmetrical, so reversing it from an end pose can look identical. Try reversing from Parts instead.</p>"""
 +pic('Camera','004. A folding camera, from slipped lens to fitted bellows. The middle frame also works as a parts display.')
 +"""<h2>Take a part</h2>
 <ol><li>Open <b>001</b>. Choose <b>Dial</b> under <b>Take a part</b> or click its surface in the viewport. The menu opens the parts view. A click keeps the current pose. Use <b>Fit pose</b> to inspect the selection. Choose <b>Show all</b> to clear it.</li>
 <li>Choose <b>Save part</b> for a single static fitting in its repaired orientation. The origin is that part’s own pivot. Separate child fittings stay separate. Repeat to take the bezel or the top cap. Across 100 models there are 218 such groups available in both detail levels on demand.</li>
 <li>See <a href="Fittings.csv" download>Fittings.csv</a> for pivot offsets in the repaired model. The clock dial goes at (0, 0.234, 0.089) m relative to the prop root. Use these coordinates as absolute offsets from that root, even for nested parts. For a local offset under a second fitting, subtract the parent’s offset. If replacing a matching mesh, hide its original to avoid drawing it twice.</li></ol>
 <p>Save timing remembers your model, detail and timing settings. Export a still, a part or an image separately to keep a particular view or selection.</p>"""
 +pic('Single','The dial is selected. The dim body and bezel help you see how it fits.')
 +pic('Clock','001. Each numbered entry in the visual index has a three-view comparison. The camera angle can vary between views to make the pieces easier to find.'),
 focus='the separated clock')
 return intro,body.replace('<b>Export GLB</b>','<b>Export loop GLB</b>').replace('The inventory gives the starting size','The animated entries in the inventory give the starting size')
