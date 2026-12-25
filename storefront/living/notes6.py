from leaflet import *
def jointmap(m):
 out,job=paths(6)
 with (job/'Joints.csv').open('w',newline='')as stream:
  w=csv.writer(stream)
  w.writerow(['ID','Name','Joint','Parent','Animation channels','Near joint index','Mid joint index'])
  for item in m['items']:
   close,wide=(item['files'][str(l)]for l in [0,1])
   L,H=(doc(job/f['path'])for f in (close,wide))
   def names(d):return [d['nodes'][i]['name']for i in d['skins'][0]['joints']]
   assert names(L)==names(H)==close['joints']
   parent={L['nodes'][k]['name']:n['name']for n in L['nodes']for k in n.get('children',[])}
   names1=names(H)
   for i,name in enumerate(names(L)):
    w.writerow([f"{item['id']:03}",item['title'],name,parent.get(name,' '),' / '.join(close['tracks'].get(name,[])),i,names1.index(name)])
def guide(m):
 jointmap(m)
 intro,text=timing(m,
  'Two little red doors open and a second pair of wings slips out. Look under those doors, follow a leafcutter through the orchard or build a miniature garden of your own. Each of the 100 insects has its own skeleton, skin and six-second action.',
  'Choose <b>001 Seven-spot ladybird</b> and pause at 2.5 seconds. Click <b>Rig</b>. Point at the joints to identify <code>Cover.L</code> and <code>FlightWing.L</code>. Scrub back to the start and play at ¼× to watch the hinge motion. Turn the rig overlay off to see the markings. The overlay stays out of exported models.',
  [('Orchard','Six Near visitors, including a hovering glasswing. The bees and petal-legged mantis land on the front blossoms.'),
   ('Pond','Six Near insects. A whirligig and a water strider skim the pond at Y 0.119 m. The lily pads sit at Y 0.151 m.'),
   ('Nest','Seven Near placements on two wood ledges. The leafcutters at the front share one model and carry at different phases.'),
   ('Field','Six Mid insects on the sawn log stage. Try the same stage in the garden tool with four other starting arrangements.')],
  """<h3>Scale the whole insect</h3><p>These are enlarged tabletop figures. Species names describe the inspiration. Proportions, colours, poses and the tempo of a wing beat are stylized. For the orchard’s butterfly, import Near 012 at X −0.016, Y 0.531 and Z −0.390 m, rotate 2° around Y, use uniform scale 1.14 and start at key 7 of 48. The four plinths measure 2.477 × 1.812 m at the base. Use uniform scale on the entire scene to shrink it.</p>
  <p>The model root sits on the surface below the body. Some insects hover above this plane for their entire loop. Others launch or hop and settle again. Walks are in place. Add your own travel path, sound, input and collision logic if needed. Set up a light or environment for the GLBs. Use vertex colour and transparency for the clear wings.</p>
  <h3>Work with the armature</h3>
  <p>Each level has one glTF skin and 22 to 33 named joints per insect. A rigid shell follows a single joint at full weight. This keeps the cases and legs crisp. The pose animation uses baked local transforms. In the native file, select the armature, enter Pose Mode, pick a bone and change its rotation. Insert a key at the current frame to keep it. Duplicate the action before making a variation. Use <a href="Joints.csv" download>Joints.csv</a> for the parent names, channels and zero-based skin indices. Each pair of detail levels shares its joint names. The skeleton varies across designs.</p>
  <p>In a garden GLB each insect has a numbered placement node. The skinned surfaces are stored at scene origin and follow their joints. Move the whole imported scene together, or change just the placement node of one rig. A reader that ignores skinning will display the wrong pose and layout. Use the standalone models for new placements. These are FK joint rigs. No IK handles, humanoid retargeting or real-time constraints are required or supplied.</p>"""+pic('Joints','001 · The Rig overlay follows the animation. The original colours remain on the exported insect.')+pic('Grasp','081 Orchid mantis · Watch, open, reach and close.')+pic('Detail','021 Luna moth, filmed at the same angle and key at both levels.'),
  pic('Opening','001 · The protective covers and the flight wings have separate hinges.')+
  """<h2 id="garden">Build a garden</h2>
  <ol><li>Click <b>Build a garden</b> and choose Early arrivals, Moon garden, Orchard patrol or Now you see me. Use <b>Save garden</b> to keep your changes before trying another preset.</li>
  <li>Click the insect or select its numbered place. Pick a new one from the library. Turn it with <b>Direction</b>. <b>Size</b> ranges from 40% to 100% of the fitted size. A fitted insect uses no more than 0.292 m of horizontal radius across its sampled poses. Small models can grow to 1.4 times their individual size.</li>
  <li>Choose Early arrivals and set <b>All loops</b> to 12 seconds. Select the ladybird and choose <b>Once</b> under <b>Actions per loop</b>. Give the leafcutter <b>Three times</b>. The ant now completes three walks while the ladybird opens and closes once. <b>First pose</b> and <b>Reverse action</b> are local to one place. <b>Detail</b> and <b>All loops</b> apply to the garden.</li>
  <li><b>Remove</b> or <b>Put back</b> up to five insects. <b>Export garden GLB</b> includes the base, the visible insects, their separate skins and a combined clip. <b>Original</b> gives you the selected insect alone. Use <b>Load garden</b> for a saved JSON recipe.</li></ol>"""+pic('Garden','Back row at Z −0.374 m, with heights 0.341, 0.417 and 0.329 m. The front row at Z 0.374 m has heights 0.206, 0.186 and 0.229 m. The three columns are at X −0.748, 0 and 0.748 m.'))
 return intro,text.replace('The timing editor accepts its own single-model recipes.','The editor accepts its own garden and timing recipes. Example placement files are reference data.')
