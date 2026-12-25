"""Common guide sections for the separately authored motion kits."""
from manual import *
def measured(m):
 rows=[]
 for i in m['items']:
  s=i['files']['0']['sweep']
  a,b=s;dim=[b[x]-a[x]for x in [0,2,1]]
  rows.append(f'''<tr><td>{i['id']:03} {esc(i['title'])}</td><td>{dim[0]:.2f}</td><td>{dim[1]:.2f}</td><td>{dim[2]:.2f}</td></tr>''')
 return '<details><summary>Open the motion envelope table</summary><p>Overall width, floor depth and height in metres, rounded to two decimals. This table uses the near model across all 49 animation keys. Allow extra space for rotation between keys. See Motion.csv for signed limits at each detail level.</p><table><thead><tr><th>Model</th><th>W</th><th>D</th><th>H</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></details>'
def timing(m,intro,exercise,scenes,placement,extra='',duration='6 s',focus='the first model'):
 examples=load(paths(int(m['id'][2:]))[0]/'Verification'/'Examples.json')
 assert len(examples)==len(scenes)
 shots=''
 for e,(img,note) in zip(examples,scenes):
  shots+=f"""<h3>{esc(e['title'])}</h3><p>{note}</p><p>{link(e['file'],'Scene GLB',True)} &nbsp; {link(e['file'].replace('.glb','.json'),'Placement JSON',True)}</p>"""
  if img:shots+=pic(img,e['title']+' · '+str(len(e['ids']))+' placed models')
 swap=('<p><b>Near</b> and <b>Mid</b> are separate files. Pick one per instance. Keep the model root at the same transform and use the same normalized animation time when switching. Avoid drawing both levels together. No automatic switching is included.</p>' if m['levels']>1 else '')
 section=f"""<section id="first"><h2>Try a loop</h2><ol>
 <li>Extract the complete folder. Open <a href="START.html">START.html</a> in a desktop browser. Everything runs locally. Use the project names or three-digit numbers to search.</li>
 <li>{exercise}</li>
 <li><b>Loop length</b> changes the duration written into the GLB, from 2 to 18 seconds. <b>First pose</b> offsets the keys in steps of 1/48 of a cycle. Choosing a start pauses the preview at the new beginning. <b>Reverse action</b> plays the curve backwards from that pose. Press Play to check the result.</li>
 <li><b>Export GLB</b> writes the selected model with these timings. The speed under the viewer is for inspection only. Use <b>Original GLB</b> for the unchanged file. <b>Save timing</b> stores your selection and timing locally as a small JSON file. Use <b>Load timing</b> to open it later.</li></ol>
 {pic('Editor','The offline motion editor with '+focus+'. Drag to turn the model, Shift-drag to pan, and scroll to zoom.')}
 {extra}</section>
 <section id="examples"><h2>Start with a scene</h2>
 <p>Open these GLBs in a 3D application. Each example has one combined clip. Its companion JSON lists the placements in metres, rotations in radians, uniform scales, detail levels and starting offsets. These are scene references. The timing editor accepts its own single-model recipes.</p>
 {shots}</section>
 <section id="placement"><h2>Make room for movement</h2>
 <p>Models use metres. In glTF, +Y is up and +Z points towards the viewer. In the native library, +Z is up with the presentation side towards −Y. The default loop is {duration}. The inventory gives the starting size, including moving parts. See <a href="Motion.csv" download>Motion.csv</a> for the footprint relative to each origin.</p>
 {placement}{swap}{measured(m)}
 <h3>Triangles per model</h3>{costtable(m)}
 </section>"""
 return intro,section

