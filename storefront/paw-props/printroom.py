"""Flat local field guide, illustrated sheets and searchable landing page."""
import csv,shutil
from bookbind import *
from html import escape
def pages():
 data=json.loads((W/'compact.json').read_text())
 assert len(data)==100 and sum(q['ropeSpans']for q in data)==35
 T=BASE/'templates'
 def text(f):return (T/f).read_text()
 skin=W/'type';skin.mkdir(exist_ok=True)
 subprocess.run(['node','-e','require("../pajama-ui/bundle.cjs").buildTokens("build/type","../boardwalk/build/type")'],check=True)
 shutil.copy2(skin/'FONT-LICENCES.txt',DATA/'Guide/FONT-LICENCES.txt')
 subprocess.run(['node','thumbs.cjs'],check=True)
 css=(skin/'Pajama.css').read_text().replace('/* Pajama Studio core palette. Offline snapshot of the public home page, 2026-12-21. */','')
 style=text('paper.css');mark=text('mark.svg').strip()
 groups=[]
 for i in range(0,100,10):
  row=data[i:i+10]
  title=escape(row[0]['group'])
  items=''.join(f'''<a class="item" href="START.html#{q['id']:03d}"><img src="Guide/Thumbnails/{q['id']:03d}.jpg" alt=""><div class="cap"><span class="number">{q['id']:03d}</span>{escape(q['title'])}</div></a>'''for q in row)
  groups.append(f'''<section id="sheet{i//10+1:02d}" class="page"><div class="headline"><div><div class="label">PAJAMA MINIATURES &nbsp; / &nbsp; PAW ISLAND</div><h2>{title}<span class="accent">.</span></h2></div><span class="slug">{i+1:03d}–{i+10:03d}</span></div><div class="row">{items}</div><div class="colophon"><span>PAW ISLAND &nbsp; / &nbsp; {i//10+1:02d} OF 10</span><span>ANIMATED CAT PROPS &nbsp; · &nbsp; BLENDER + GLB</span></div></section>''')
 for page in ['START.html','GUIDE.html','CONTACT.html']:
  content=text(page).replace('__PAJAMA__',css).replace('__STYLE__',style).replace('__MARK__',mark)
  content=content.replace('__GROUPS__','\n'.join(groups)).replace('__STOCK__',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')).replace('__JS__',text('cards.js'))
  assert not re.search(r'__[A-Z]+__',content)
  writefile(DATA/page,content)
 inventory=io.StringIO()
 cw=csv.writer(inventory,lineterminator='\n')
 cw.writerow(['ID','Root','Title','Theme','Action','Clip','Seconds','Rest width (m)','Rest depth (m)','Rest height (m)','Full triangles','Lite triangles','Rope spans','GLB','Lite','Blender','Rig JSON','Front','Back','Travel width (m)','Travel depth (m)','Travel height (m)'])
 for q in data:
  w,h,d=q['dimensions']
  cw.writerow([f"{q['id']:03d}",q['key'],q['title'],q['group'],q['action'],q['clip'],round(q['duration'],6),w,d,h,q['triangles'],q['liteTriangles'],q['ropeSpans'],q['file'],q['lite'],q['source'],q['interface'],q['preview'],q['reverse'],q['occupied'][0],q['occupied'][2],q['occupied'][1]])
 writefile(DATA/'Guide/Inventory.csv',inventory.getvalue())
 writefile(DATA/'SOURCES.txt',text('SOURCES.txt'))
 writefile(DATA/'README.txt',"""Paw Island · 100 Animated Cat Props
Pajama Miniatures · Local review edition 1.0.0

Extract the whole folder first. Open START.html in your browser for the local catalogue. GUIDE.html explains playback and controls. CONTACT.html contains ten illustrated sheets to print or save. No server is needed.

For one example, import GLB/008-FishLatch.glb and play FishLatchDemo. Open Blender/008-FishLatch.blend to adjust the Open property on the root or select the saved action in the Action Editor.

For the whole collection, open Library/Paw-Island.blend and choose the Asset Browser in Current File. Keep blender_assets.cats.txt next to the project. Read the Blender section in GUIDE.html to bring one editable collection into your own scene.

The GLB and Lite folders contain two levels of the same 100 props. Use one level at a time. Models use metres. Each Rig JSON documents animation limits and parent-relative pivots. The optional Generator folder can rebuild the collection. Guide/Inventory.csv and index.json list the contents. Guide/Travel.json gives measured space at each installation. Guide/Lines.json and Guide/Lift-lines.json give the individual rope endpoints. Sheets holds ten illustrated reference sheets.

The models use keyed part motion. Game code, collision bodies, realtime dynamics, characters and sounds are outside this set. Sources and dependency notes are in SOURCES.txt. This review build does not grant a sales or redistribution licence.
""")
 print('Local catalogue built',len(data),'models',len(groups),'sheets')
if __name__=='__main__':pages()
