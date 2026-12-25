"""Offline buyer instructions. No private records enter this tree."""
from prep import *
import csv,html,hashlib,struct
esc=html.escape
T=Path('templates')
def text(job,name,s):
 p=job/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def read(p):return p.read_text(encoding='utf-8')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def load(f):return json.loads(read(f))
def doc(f):
 with open(f,'rb') as stream:
  size=struct.unpack_from('<I',stream.read(20),12)[0]
  return json.loads(stream.read(size))
def link(h,s,dl=False):return '<a '+('download ' if dl else '')+'href="'+esc(h)+'">'+esc(s)+'</a>'
def pic(name,caption):return f'<figure><a href="Guide/{name}.jpg"><img loading="lazy" src="Guide/{name}.jpg" alt="{esc(caption)}"></a><figcaption>{esc(caption)}</figcaption></figure>'
def sizes(i):
 return ' × '.join(f'{abs(a-b):.3f}' for a,b in zip(*i['bounds']))
def count_tri(d):
 return sum(d['accessors'][p['indices']]['count']//3 for o in d['nodes'] if 'mesh'in o for p in d['meshes'][o['mesh']]['primitives'])
def inventory(src,job,m):
 v=src/'Verification'
 with (job/'Inventory.csv').open('w',newline='')as stream:
  w=csv.writer(stream)
  w.writerow(['ID','Name','Group','Action','LOD','Model or scene','Root','Clip','Seconds','Nodes','Triangles','Rest size X x Y x Z (m)','Bytes','SHA-256'])
  for r in m['items']:
   for l,f in sorted(r['files'].items()):
    d=doc(job/f['path'])
    assert count_tri(d)==f['triangles']
    w.writerow([f"{r['id']:03}",r['title'],m['groups'][r['group']],r['story'],l,f['path'],r['root'],r['clip'],f['seconds'],f['nodes'],f['triangles'],sizes(f),f['bytes'],f['sha256']])
  if m['id']=='LW09':
   for record in load(v/'State-Models.json'):
    i=record['id'];r=m['items'][i-1]
    w.writerow([f"{i:03}",r['title'],m['groups'][r['group']],record['label']+' pose','0',record['path'],r['root'],'',0,record['nodes'],record['triangles'],'',record['bytes'],record['sha256']])
  if (v/'Examples.json').is_file():
   for e in load(v/'Examples.json'):
    d=doc(job/e['file']);a=d.get('animations',[])
    w.writerow(['',e['title'],'Layout','','',e['file'],d['nodes'][d['scenes'][0]['nodes'][0]].get('name',''),a[0].get('name','')if a else '',max((d['accessors'][sam['input']]['max'][0]for animation in a for sam in animation['samplers']),default=''),len(d['nodes']),count_tri(d),'',e['bytes'],e['sha256']])
  for f in sorted((job/'Source').glob('*.blend')):
   w.writerow(['',m['name'],'Library','','',f.relative_to(job),'','','','','','',f.stat().st_size,sha(f)])
 if 'sweep' in m['items'][0]['files']['0']:
  keyed=load(v/'Footprints.json')['models']
  with (job/'Motion.csv').open('w',newline='') as stream:
   w=csv.writer(stream)
   w.writerow(['ID','Name','LOD','Min X (m)','Min Y (m)','Min Z (m)','Max X (m)','Max Y (m)','Max Z (m)','Keys sampled'])
   for i in m['items']:
    for l,f in i['files'].items():
     lo,hi=f['sweep'];w.writerow([f"{i['id']:03}",i['title'],l,*[f'{v:.5f}'for v in lo+hi],keyed[f"{i['id']:03}-{l}"]['samples']])
def licences(job,m):
 title=m['name'].upper()
 text(job,'ART-LICENCE.txt',read(T/'art.txt').replace('%NAME%',title))
 text(job,'SOFTWARE-LICENCE.txt',title+""" | SOFTWARE LICENCE

The MIT licence below covers Pajama Miniatures' original viewer and utility code, interface styles and layout logic. This licence applies independently of the art assets.

The models and embedded copies, action and pose data, individual designs, authored scenes, preset placement data, pictures, catalogue descriptions and exported artwork are covered by ART-LICENCE.txt. They are not distributed under the software licence.

For Three.js and its extensions see Guide/THIRD-PARTY.txt. See Guide/FONT-LICENCES.txt for the interface fonts. Blender and your web browser are separate applications and retain their own terms.

"""+read(T/'mit.txt'))
def tile(r,m):
 name=esc(r['title']);num=f"{r['id']:03}"
 links=''.join(link(f['path'],['Near','Mid','Far'][int(l)] if m['levels']>1 else 'GLB',True) for l,f in sorted(r['files'].items()))
 if m['id']=='LW09':
  links='<div>Loop · '+links.replace('</a><a','</a> <a')+'</div><div>Still · '+' '.join(link('Poses/'+p+'/'+r['files']['0']['file'],p,True) for p in ('Broken','Separated','Repaired'))+'</div>'
  links+='<div>'+link('Guide/States/'+num+'.jpg','Compare three views')+'</div>'
 return f'''<div class="card"><a href="Guide/Thumbs/{num}.jpg"><img width="247" height="247" loading="lazy" src="Guide/Thumbs/{num}.jpg" alt="{name}"></a><span><em>{num}</em> {name}</span><small>{esc(r['story'])}</small><div class="links">{links}</div></div>'''
def atlas(m):
 s='<section id="index"><h2>Visual index</h2><p>Choose a file link to take just that model. Every thumbnail is rendered from the supplied geometry.</p><nav>'
 for g,group in enumerate(m['groups']):s+=link('#group'+str(g),group)
 s+='</nav>'
 for g,group in enumerate(m['groups']):
  s+=f'<h3 id="group{g}">{g+1:02} &nbsp;{esc(group)}</h3><div class="grid">'+''.join(tile(r,m) for r in m['items']if r['group']==g)+'</div>'
  s+='<p><a href="#index">All groups ↑</a></p>'
 return s+'</section>'
def price_cost(m):
 stats=[]
 for l in range(m['levels']):
  ts=[r['files'][str(l)]['triangles'] for r in m['items']]
  ss=sorted(ts);k=len(ss)
  stats.append((min(ts),(ss[k//2]+ss[(k-1)//2])/2,max(ts),sum(ts)))
 return stats
def costtable(m):
 a='<table><thead><tr><th>Triangles</th><th>Smallest</th><th>Median</th><th>Largest</th></tr></thead><tbody>'
 for l,info in enumerate(price_cost(m)):
  name=['Near','Mid','Far'][l] if m['levels']>1 else 'One model'
  a+=f'<tr><td>{name}</td>'+''.join(f'<td>{t:,.0f}</td>' for t in info[:3])+'</tr>'
 return a+'</tbody></table>'
def windows(m):
 intro="A paw inches towards the daisies. Across the street, a paper harbour unfolds. Build a row of lit windows and decide which rooms are still awake."
 s=f'''<section id="first"><h2>Meet the neighbours</h2>
 <ol><li>Extract the entire ZIP. Open <a href="START.html">START.html</a> locally in a recent desktop browser. Keep the folders together.</li>
 <li>Choose <b>001 Not the vase</b>. Drag to orbit, Shift-drag to pan and scroll to zoom. Pause and scrub the timeline to follow the cat’s paw. Try <b>Cutaway</b> to inspect the room.</li>
 <li>Switch to <b>Build a wall</b> and choose <b>Quay at twilight</b>. Select the lower middle slot, find <b>005 Goldfish hour</b> and click its card. Change the time to 22:00. Set <b>Lights on</b> to 50% for three lit rooms.</li>
 <li>Choose <b>Save layout</b> to save a small JSON recipe for later. Choose <b>Export wall GLB</b> for a self-contained model with the active actions. Reopen the JSON with <b>Load layout</b>.</li></ol>
 {pic('Editor','The selected slot is purple. The small lime dot identifies a lit room. The rows read from the pavement upwards.')}
 <p><b>Original GLB</b> gives you a single unmodified model at the selected detail level. <b>Save image</b> captures the current viewport. Orbit, preview fill, cutaway, playback speed and the playhead stay in the viewer. They do not change the exported model.</p></section>
 <section id="examples"><h2>Three streets to start with</h2>
 {pic('Arrangements','The night shift. Twelve rooms share a single six-second timeline. Nine are lit and eight are moving.')}
 <table><tr><th>Open as GLB</th><th>Grid</th><th>Setting</th><th>Recipe</th></tr>'''
 for file,g,desc in [('Quay-at-twilight','3 × 2','Dusk, near detail'),('The-night-shift','4 × 3','Late evening, mid detail'),('Day-shift','4 × 1','Daylight, mid detail')]:
  s+=f'<tr><td>{link("Examples/"+file+".glb",file.replace("-"," "),True)}</td><td>{g}</td><td>{desc}</td><td>{link("Examples/"+file+".json","JSON",True)}</td></tr>'
 s+='''</table><p>Each example is already assembled. Load its JSON recipe to replace a room or resize the wall. One to four columns and one to three rows are supported per export. Shuffle replaces the subjects. You can join multiple exports on the same grid.</p></section>
 <section id="placement"><h2>Set a window into a street</h2>
 <div class="columns"><div><h3>Face</h3><p>Use a 3 × 3 m grid. The origin is the bottom centre of the front grid plane. The GLB faces +Z with +Y up. Step 3 m along X, then 3 m up Y. The 2.996 m panel leaves a 4 mm shadow joint.</p></div>
 <div><h3>Depth</h3><p>Reserve at least 2.15 m behind the front plane and 0.51 m outside for details such as ledges and canopies. Cut an opening or remove the host wall behind the insert. An unbroken wall will block the view.</p></div>
 <div><h3>Edges</h3><p>Finish the ends with your own returns, storey bands or corner trim. A vignette has a floor, returns, ceiling and back. It represents a furnished slice of a room for street views. It has no walkable floor plan, roof or street mesh.</p></div></div>'''
 s+=pic('Section','The same module from the side, with front elements hidden for inspection, and from behind.')+'''
 <h3>Time and occupancy</h3><p>Time of day sets two directional lights. It is a visual preset, independent of the playhead and the number of rooms that are lit. The sliders round to whole rooms. Lit rooms include local light nodes. The animation slider determines which rooms contribute action tracks. A 0% animation export is intentionally static. Stagger offsets the loops between rooms.</p>
 <p>Renderers handle <code>KHR_lights_punctual</code>, transparent materials and exposure differently. Give the street a little sky illumination. Enable alpha blending for the glass if your importer makes a pane opaque. If you combine wall exports, keep one pair of directional lights and remove the rest. Reduce shadow-casting lights on slower devices.</p>'''
 s+=pic('Light','The same camera and geometry in two studio lighting setups. Your engine supplies the sky, reflections, tone mapping and shadows.')+'</section>'
 s+='<section id="detail"><h2>Pick a detail level</h2>'+pic('Detail','001 at near, mid and far detail, viewed from the same point.')+costtable(m)+'''
 <p>Each story has three separate animated GLBs. Near keeps the mouldings and small objects, mid simplifies the cabinetry and surfaces, and far keeps the silhouette and the central action. Choose one at a time. Place alternatives at the same origin and match the clip time if you build a distance switch in your engine. Stacking all three causes overlapping surfaces.</p>
 <p>All files use metre units and a six-second loop. Use the numbered collections in the near-detail native library to change forms and materials. In Blender, X goes right, Z goes up, the front faces −Y and depth runs along +Y.</p></section>'''
 return intro,s


def guide(n):
 out,job=paths(n);m=load(out/'Verification'/'Index.json')
 inventory(out,job,m);licences(job,m)
 title=esc(m['name']);native='Source/'+job.name+'.blend'
 intro,s=windows(m) if n==1 else importlib.import_module('notes'+str(n)).guide(m)
 desc=esc(m['subtitle'])
 head=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
 <title>{title} · Field guide</title><link rel="stylesheet" href="Tool/Pajama.css"><link rel="stylesheet" href="Guide/Reader.css"></head>
 <body id="top"><header><span>Pajama Miniatures &nbsp; / &nbsp; Field guide</span><a class="button" href="START.html">Open {title} →</a></header>
 <main><h1>{title}<em>.</em></h1><div class="label">{desc} &nbsp; · &nbsp; Edition 1.0.0</div><p class="intro">{intro}</p>
 <nav><a href="#first">Quick start</a><a href="#examples">Examples</a><a href="#placement">Placement</a><a href="#source">Blender</a><a href="#files">Files &amp; rights</a><a href="#index">Visual index</a></nav>'''
 end=f'''<section id="source"><h2>Make it your own</h2>
 <p>Open {link(native,job.name+'.blend',True)} in <b>Blender 5.0.1</b>, the version used to save and check this library. Use the scene menu to switch chapters. Select a numbered collection in the Outliner. Its top object moves the entire assembly. For a new project choose <b>File → Append</b>, enter the library, open <b>Collection</b> and select the numbered collection. Reset the imported top object’s location to the origin before placement.</p>
 <p>Press Space in the default keymap to play. The 24 fps timeline runs from frame 0 through 143 with a closing key at 144. Switch to Material Preview or render a frame to see colour. For independent edits to shared materials, make them single-user before changing them. Studio lights and cameras are separate from the numbered model collections.</p>
 {pic('Library','One chapter of the editable library, rendered with its studio camera.')}
 <p>For an individual model in another application, import a GLB with glTF 2.0 animation support and play its clip with looping enabled. Keep the parent hierarchy intact. Rebuild collision proxies, gameplay interactions and any runtime logic in your project. No engine project, audio or physics simulation is included.</p></section>
 <section id="files"><h2>Inside the download</h2>
 <p><b>Models</b> contains the standalone GLBs. <b>Examples</b> holds ready-made arrangements. <b>Source</b> contains the editable library. The <b>Guide</b> and <b>Tool</b> folders sit beside this page. Keep them in place for local viewing. See <a href="Inventory.csv" download>Inventory.csv</a> for file names, scales, clips, model sizes, triangle counts and checksums.</p>
 <p><b>Offline viewer.</b> Tested after extraction in desktop Chromium. JavaScript, WebGL 2 and browser gzip decompression are required for the interactive local view. If local scripts are blocked or the preview is slow, use the visual index below to pick individual GLBs. The GLBs and Blender file work separately from the viewer. Rendering and import settings vary between applications.</p>
 <p><b>Licence.</b> Use and modify the art for personal or commercial finished projects. Credit is optional. Do not redistribute or sell the source artwork on its own or in an asset library. The art terms also apply to exported art. See the <a href="ART-LICENCE.txt">art licence</a> and <a href="SOFTWARE-LICENCE.txt">separate software licence</a>. <a href="Guide/THIRD-PARTY.txt">Viewer credits</a> and <a href="Guide/FONT-LICENCES.txt">font licences</a> are included.</p></section>'''
 if n==9:end=end.replace('<b>Models</b> contains the standalone GLBs.', '<b>Models</b> contains animated loops. <b>Poses</b> holds still Near GLBs in Broken, Separated and Repaired subfolders. Use a matching number to swap a prop while keeping its anchor.').replace('For an individual model in another application','For an animated model in another application').replace('Press Space in the default keymap to play.','Use frames 0, 36 and 72 for the three states. Press Space in the default keymap to play.')
 text(job,'Guide/Reader.css',read(T/'guide.css'))
 text(job,'Guide.html',head+s+end+atlas(m)+f'</main><footer><b>{title}</b> · Pajama Miniatures &nbsp; <a href="#top">Back to top ↑</a></footer></body></html>')
 print(m['id'],price_cost(m),len(m['items']))
if __name__=='__main__':guide(int(sys.argv[1]))

