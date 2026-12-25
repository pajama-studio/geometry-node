from leaflet import *
def guide(m):
 intro,body=timing(m,
 'Feed a tiny enamel tin into a machine, press its lid, then let a brass finch inspect it. Twenty-five moving stations share one roller height and one line shaft. Put them in a different order and bake the trip into a GLB.',
 'Try <b>001 The reduction train</b>. The 14-tooth pinion drives the 28-tooth wheel. The two turn in opposite directions. Drag the timeline to compare them, then choose <b>004 The Maltese cross</b>. Watch the pin leave its slot as the large wheel comes to a stop.',
 [('Floor','7.2 m · 12 s · Near. A reduction train, a stamp and a clockwork bird. The lid is 1.024 m above the floor at the press.'),
  ('Testing','4.8 m · 6 s · Near. The turntable rotates through a full turn. The slide brings a red tin to the front stop. Select Blue tin to visit the back instead.'),
  ('Floor2','9.6 m · 18 s · Near. Individual treads, a weighing pan, a fork carriage and an inspection lamp. Look behind the fork for its small pinion.'),
  ('Floor3','14.4 m · 27 s · Mid. Follow the indexer, centring guides, scissor lift, wax pad, callipers and the signal attendant.')],
 """<h3>Join any two stations</h3>
 <p>Put the first bottom-centre root at (0, 0, 0) and the next at (2.4, 0, 0). Continue along X. Keep the orientation, scale and clock the same. The front shaft points along X at Y 0.363, Z 0.71. Two ends have a 0.2 mm seam. The work surface is 0.86 m above the floor. The double belt uses moving wooden treads in place of individual rollers. Motion.csv includes every station’s depth and overhead clearance at the exported keys.</p>
 <p><b>Recreate Bluebird.</b> In a new document use 001, 011 and 025, centred at X −2.4, 0 and 2.4 m. To include the tin and its timed return, choose Bluebird finishing line in START.html and press Export line GLB. The three unedited machines can also run side by side with their original six-second clips. The prop tin is included in the line files and builder. The individual machines are empty.</p>
 <p><b>Follow the motion.</b> In glTF, every roller shaft turns about local −Z. The front power shaft turns about +X. The tin has a named Carrier node at its bottom centre. To use an object of your own, keep that transform, replace the meshes below it, and check every tool. The included round tin is 0.418 m across and 0.164 m tall. Keep the track unobstructed. The side slide is 0.36 m each way, the weighing pan drops 0.044 m and the lifts rise 0.529 m and 0.723 m respectively. The tin turns with 008. The full line runs out and returns on the same path.</p>
 <p>Machines on a line share a clock. Each one performs its action on every beat, even while the tin is at a different station. The colour switch checks a single tin at one of two stops and brings it back to the same track. Material, weight, damage and permanent stamping are not simulated. Use the meshes and transforms for scenic loops, cutaways and prototypes. Add any game behaviour, physical constraints, collisions and sound in your own project. The hollow lamp shade contains a local point light. Importer support and lighting will affect its appearance.</p>"""
 +pic('Checking','011 and 025. Close views of the press and the finch at work.')
 +pic('Steps','009. Brass trunnions follow the two lifting arms.')
 +pic('Detail','001. The same gear train and camera at the two available detail levels.'),
 """<h2>Build a line</h2>
 <ol><li>Choose <b>Build a line</b>, then <b>The sorting desk</b>. Press Play. The red tin turns, crosses the joint and travels towards the viewer. Choose <b>Blue tin</b> to sort it towards the rear instead. Try <b>Follow tin</b> and scrub the timeline. <b>Fit view</b> returns to the whole scene.</li>
 <li>Pick a numbered station on the right or click the machine itself. Choose <b>009 The high shelf</b> in the library to replace it. <b>+ Station</b> inserts a double belt to its right. Choose a model to replace that belt. <b>Shift left</b> swaps the selected station with its neighbour. <b>Remove</b> deletes the selection. A line holds two to six machines. Repeats are fine.</li>
 <li><b>Round trip</b> changes the duration of the whole animation from 4 to 60 seconds, including the return. Allow more time as you add stations. Very fast trips can look jerky at low frame rates. Try 18 seconds for four stations. Choose <b>Start from the right</b> to run from the other end. The whole line uses one detail level.</li>
 <li><b>Save line</b> stores your recipe locally. Use <b>Load line</b> to reopen it. <b>Export line GLB</b> bakes the complete line, including the selected tin, into one animated GLB. A layout with several moving belts needs more memory. Try Mid for distant views.</li></ol>"""
 +pic('Line','Select a station by number, then replace it with a machine from the library.')
 +pic('Slide','The sorting desk. The marker on the lid helps show a full revolution.')
 +pic('Follow','Follow tin at the rear stop. Click Fit view to see the whole line.'),
 focus='the reduction train')
 body=body.replace('These are scene references. The timing editor accepts its own single-model recipes.','Use Load line to open any of these four JSON files in the builder. You can also choose the corresponding layout by name.').replace('all 49 animation keys','all 97 or 193 animation keys').replace('The default loop is 6 s.','Each individual machine loops in 6 s.')
 return intro,re.sub(r' · ([0-9]+) placed models',lambda mo:' · '+str(int(mo[1])-1)+' stations and a tin',body)

