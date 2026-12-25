"""An offline illustrated field guide and exact local joint references."""
from leaflet import *
def rig_tables(m):
 root,job=paths(10)
 limits=load(root/'Verification'/'Wind-limits.json')
 with (job/'Clearance.csv').open('w',newline='') as fh,(job/'Moving-parts.csv').open('w',newline='') as ft:
  sizes,channels=csv.writer(fh),csv.writer(ft)
  sizes.writerow(['ID','Name','LOD','Min X (m)','Min Y (m)','Min Z (m)','Max X (m)','Max Y (m)','Max Z (m)','Sampled poses','Sway joints'])
  channels.writerow(['ID','Name','LOD','Clip','Node','Parent','Motion','Driver','Skin joint','First local X (m)','First local Y (m)','First local Z (m)','Notes'])
  for x in m['items']:
   k=f"{x['id']:03}"
   for l,item in x['files'].items():
    meta=limits[k+'-'+l];lo,hi=meta['bounds'];p=job/item['path']
    assert meta['source']==sha(p)
    sizes.writerow([k,x['title'],l,*[f'{q:.6f}'for q in lo+hi],meta['samples'],meta['channels']])
    d=doc(p);byid=d['nodes'];parent={i:n['name']for n in byid for i in n.get('children',[])}
    joints=set(q for s in d.get('skins',[])for q in s['joints'])
    for a in d['animations']:
     for c in a['channels']:
      i=c['target']['node'];n=byid[i];local=n.get('translation',[0,0,0]);e=n.get('extras',{})
      channels.writerow([k,x['title'],l,a['name'],n['name'],parent.get(i,''),c['target']['path'],e.get('wind',''),i in joints,*[f'{r:.6f}'for r in local],e.get('use','')])
def guide(m):
 rig_tables(m)
 intro,body=timing(m,
  'A corner of a map lifts from a bench. Two carp catch the next gust. Across the quay, the laundry stirs. Give 25 miniature props a shared breeze, one place at a time.',
  'On <b>006 Post boat ensign</b>, choose <b>Light</b>, then <b>Gust</b>. Follow the ripple from the rings to the two tips. Try <b>008 Carp day</b> and turn on <b>Rig</b> to see the two chains bending independently. Move the pointer over a joint to see its name. This overlay stays in the viewer.',
  [('Meadow','Six Near props. Set the ground at Y 0.218 m. The red cap mill occupies the back of the green with a path up to its door. The woodpecker uses scale 0.804.'),
   ('Slip','Six Near props on a pier at Y 0.280 m. Put 008 at (−1.417, 0.280, −1.054) m with heading −1°, scale 1 and first pose 45. Its flags start three keys behind 006. The hanging sailboats use scale 0.841.'),
   ('Yard','Eight Near props in a tailor’s court. Stand the curtain frame at (0.812, 0.200, −1.241) m, facing forward. It shares the row behind the dress form with the clothesline and shell curtain.'),
   ('News','Five Mid props. Place the bench at (−1.136, 0.200, 1.163) m, heading +4° and first pose 47. A parcel holds down the map at one end. The loose corner lifts clear of the seat.')],
  """<p>Place the whole assembly at the ground, with Y equal to the surface height. The prop’s origin can lie beside its centre, directly under a pole for example. The individual files use the root name Windward followed by the three-digit ID. The editor’s heading turns about +Y. In a placement JSON, convert the value in <b>rotate</b> from radians to degrees by multiplying it by 180/π. Use the listed <b>size</b> as a uniform scale and <b>phase</b> as the start key out of 48.</p>
  <p>Keep all scene roots and the skin hierarchy when importing. In a row or scene, the numbered groups place the skeletons. Skinned surfaces can appear as separate roots because they follow those joints. Move the whole imported scene with a common parent. If you only need one piece, import the matching model from <b>Models</b>.</p>
  <p>For a custom layout, read the widest signed bounds in <a href="Clearance.csv" download>Clearance.csv</a>. They combine all available sway settings for that model. The limits in Motion.csv and the table below use the original loop. A turning sail, swinging arm or cloth corner can extend past the footprint of its base. Leave a little extra space between samples and when placing props next to scenery.</p>
  <h3>Where the movement lives</h3>
  <p>IDs 006–015, 017 and 021–024 use weighted skins. The other ten move rigid parts at named pivots. <a href="Moving-parts.csv" download>Moving-parts.csv</a> lists the parent, channel and local position at the first key for each animated node. The editor scales <b>flutter</b> rotations. <b>Revolution</b> and <b>driven</b> tracks keep their full travel. In an engine, start the embedded clip on the complete imported scene and loop the 0–6 second interval without repeating the last pose.</p>
  <p>These are animated display models. The mill is an exterior and the window is a freestanding curtain frame. The bell has a translucent shell. The appearance of glass, shadows and surface colour depends on the application. There is no simulated weather, loose cloth solver, moving air volume or room interior.</p>"""
  +pic('Crank','002 · The turning crank, connecting rod and pump plunger share one action.')
  +pic('Fish','008 · The streamers turn at the bridle. The two tails bend separately under the same breeze.')
  +pic('Detail','008 · Mid uses fewer faces and simpler painted patterns with the same joint layout.'),
  """<h2>Set a travelling gust</h2>
  <ol><li>Choose <b>Wind row</b> and select <b>One flag, six times</b>. Set <b>Loop length</b> to 6 seconds and <b>Delay per step</b> to 4. Each flag now starts half a second behind its left neighbour. A negative delay sends the wave the other way. Zero ties all start keys together. The formula is loop length × delay ÷ 48. Reversing playback also reverses the apparent travel.</li>
  <li>Click a flag in the viewer or select its numbered place. Click 008 in the library to replace it. <b>Heading</b> turns only that place, from −180° to +180°. The row recentres on X as you change it. Use + or − to duplicate or remove the selected place, keeping two to six models.</li>
  <li>Set <b>Clearance</b> between 10 and 140 cm. The tool spaces the sampled motion bounds of the rotated pieces, so the visible gap can be larger. The detail, sway, delay and loop settings apply to the row. <b>Export row GLB</b> saves the result as one animation without a plinth. <b>Original</b> gives you just the selected, unchanged prop.</li></ol>"""
  +pic('Wind-row','Harbour signals · Each numbered place can hold a different prop. Choose Near or Mid for the whole row.')
  +"""<h3>Air movement</h3>
  <p><b>Light</b> pairs 30% sway with 12 seconds. <b>Brisk</b> uses 70% and 8 seconds. <b>Gust</b> uses 100% and 6 seconds. Sway ranges from 10% to 100% in steps of 10 on 21 models. It scales selected joint angles. It has no effect on the mill, wind pump, pinwheel box or woodpecker. Change the duration to speed those up or slow them down.</p>"""
  +pic('Joints','006 · The named joints follow the direction of the cloth. This display is available on skinned pieces.')
  +"""<h3>Load a ready-made row</h3>
  <p>Click <b>Load recipe</b>, open the <b>Recipes</b> folder and pick one of the five JSON files. Use <b>Save recipe</b> to keep a new version. The file remembers the model selection and exported settings. Camera, playback position, preview speed and the Rig overlay stay in the viewer.</p>
  <ul><li>01 Headland pairs a mill and pump with a tethered kite.</li><li>02 Flags at dusk sends a soft wave back through six Mid ensigns.</li><li>03 Washday ties the curtains and laundry to a longer loop.</li><li>04 Mobile stall alternates five hanging displays.</li><li>05 Storm edition stirs the music, map and news sheets in quick succession.</li></ul>"""
  +pic('Map','023 · A corner of the map rises while the other end stays tucked beneath a parcel.')
  +"""<p><b>Save image</b> records the viewer, including the Rig overlay if enabled. Orbit with a drag, pan with Shift-drag and scroll to zoom. Use Fit view to restore the camera.</p>""",
  focus='the post boat ensign')
 body=body.replace('<b>Save timing</b>','<b>Save recipe</b>').replace('<b>Load timing</b>','<b>Load recipe</b>')
 body=body.replace('Open these GLBs in a 3D application.','Choose <b>Scenes</b> in the editor or open a scene GLB directly. The four furnished examples use fixed layouts and detail levels. Choose a different breeze or timing and use <b>Export scene GLB</b> to keep the change. Select a library card to inspect a single model.').replace('These are scene references. The timing editor accepts its own single-model recipes.','These four placement files are references for rebuilding the layout elsewhere. Use <b>Load recipe</b> with files from <b>Recipes</b> or your own saved settings.')
 return intro,body

