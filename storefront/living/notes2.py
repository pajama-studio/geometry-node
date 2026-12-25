from leaflet import *
def guide(m):
 return timing(m,
  'It starts with one drop. The newsagent winds out an awning. A dog shakes both ears. Beneath a bench, a cat makes absolutely sure the puddle is wet.',
  'Choose <b>001 Last edition</b>. Set <b>Loop length</b> to 9 seconds and <b>First pose</b> to 22. The awning starts open. Try a different starting pose for a second stall so the two shops close at different times.',
  [('Tram','A newsstand, route board and florist share the back of an 8.88 × 4.37 m walk. Each has its own root in the scene. The bench cat is number 021.'),
   ('Yard','A laundry pulley, boot dryer and rug wringer work on a 7.72 × 4.33 m deck. The dog sits clear of the sliding rug.'),
   ('Garden','Seven small encounters on a 5.97 × 3.34 m plinth. Follow the copper cups to the bowl, then watch the carp tip into the trough.'),
   ('Cafe','An example built from Mid files on a 6.46 × 5.12 m terrace. Drag an individual model into your own scene for a smaller starting point.')],
  """<p><b>Placement.</b> Place the individual root at floor level. The sidewalk pieces include their own paving. Keep them above your ground plane or cut a recess for the tile. The examples use a decorative base with its walking surface at Y = 0.17 m. The dimensions above are the deck sizes before trim. For instance, set 021 to X = −2.131, Y = 0.17, Z = 1.181 and yaw −3° on Tram Walk. For extra copies, use the space listed below and include the forward reach of the awning.</p>
  <p><b>One action in a larger project.</b> For the canopy on 001, keep the roll, sliding sheet and leading beam together. Scrub the first 2.25 seconds to extend it, hold that pose for shelter, then play the last part to close. For the boot dryer, turn the BootCradle node with both boots attached. On 021, the TestPaw and Tap rings are timed together. Offset the whole clip when making copies.</p>
  <p><b>How the rain works.</b> Water, drops, ripple rings and spray use solid painted shapes with baked transforms. Keep the two-sided paths of the mat and laundry clear. The five animals belong to their vignettes and use moving object pivots. There is no weather system, rainfall overlay, cloth solver, live fluid or character control rig. Reversing a drop makes it rise. Use forward playback when gravity matters.</p>""",
  pic('Awning','001 in the same view before, during and after extension.')+pic('Bench','021 tests the shallow edge of a puddle.'))

