"""Deliver editable prints, aligned registration masks and a local, lazy model cache."""
import csv,base64,gzip,shutil,re
from axles import *
guide=K/'Guide';guide.mkdir(parents=True,exist_ok=True)
def template(p):
 b=Maker('blank')
 blank(b,p);m=b.layers['Body']
 from collections import Counter
 # The exact lower UV panel and the true inner mortises from the indexed mesh.
 count=Counter()
 for face,col in zip(m.f,m.codes):
  if col==p.deckmat:
   for x,y in zip(face,face[1:]+face[:1]):count[tuple(sorted((x,y)))]+=1
 edges={e for e,n in count.items() if n==1}
 adj={}
 for x,y in edges:
  adj.setdefault(x,[]).append(y);adj.setdefault(y,[]).append(x)
 scale=600/p.W;length=round(p.L*scale)
 def tr(i):
  x,y,_=m.v[i];return f'{300-x*scale:.3f} {length*(.5-y/p.L):.3f}'
 paths=[]
 while edges:
  x,y=min(edges);edges.remove((x,y));loop=[x,y]
  while y!=loop[0]:
   links=[v for v in adj[y] if v!=x];assert len(links)==1
   t=links[0];edges.remove(tuple(sorted((y,t))))
   if t!=loop[0]:loop.append(t)
   x,y=y,t
  paths.append('M'+'L'.join(map(tr,loop))+'Z')
 assert len(paths)==9+p.thru*2
 head=f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="{length}" viewBox="0 0 600 {length}"><title>{p.label} | Print guide, nose up</title>'
 head+='<g id="Ink_boundary_and_holes" fill="none" stroke="#ed4337" stroke-width="2"><path d="'+' '.join(paths)+'"/></g>'
 head+='<g id="Hardware_envelopes" fill="#2c79c2" fill-opacity=".15" stroke="#2c79c2" stroke-width="2" stroke-dasharray="9 7">'
 for s in [-1,1]:
  u=300-28*scale;y=length*(.5-(p.centre(s)+37)/p.L)
  head+=f'<rect x="{u:.2f}" y="{y:.2f}" width="{56*scale:.2f}" height="{74*scale:.2f}"/>'
  y=length*(.5-(p.axley(s)+p.dia/2)/p.L)
  head+=f'<rect x="1" y="{y:.2f}" width="598" height="{p.dia*scale:.2f}"/>'
 head+='</g><g id="Centre" stroke="#55818c" stroke-width="1" stroke-dasharray="8 9"><path d="M300 0V%dM0 %.2fH600"/></g></svg>'%(length,length/2)
 return head
def main():
 notes=(D/'captions.txt').read_text().splitlines()
 assert len(notes)==len(set(notes))==len(BOOK)
 index=[];pmap={q['id']:q for q in json.loads((W/'model-counts.json').read_text())}
 folder=guide/'Cache';folder.mkdir(exist_ok=True,parents=True)
 for p in BOOK:
  mm=pmap[p.ident]
  path=K/'Boards'/(p.slug+'.glb')
  payload=path.read_bytes()
  encoded=base64.b64encode(gzip.compress(payload,compresslevel=8,mtime=0)).decode('ascii')
  (folder/(p.ident+'.js')).write_text('BoardwalkCache("'+p.ident+'","'+encoded+'")\n')
  raw=K/'Artwork'/p.slug;raw.mkdir(parents=True,exist_ok=True)
  for base,name in [('prints','Print'),('tops','Grip')]:
   shutil.copyfile(W/base/(p.slug+'.svg'),raw/(name+'.svg'))
  (raw/'Registration.svg').write_text(template(p))
  rec=dict(**p.json(),tri=mm['triangles'],min=mm['min'],max=mm['max'],pieces=mm['layers'],bytes=len(payload),sha=hashlib.sha256(payload).hexdigest(),file='Boards/'+path.name)
  rec['shapeNote']=rec['note'];rec['note']=notes[p.n-1]
  index.append(rec)
 (guide/'Catalog.js').write_text('window.BoardwalkList='+json.dumps(index,separators=(',',':'))+';\n')
 (W/'catalog.json').write_text(json.dumps(index,indent=1))
 with (K/'Board-index.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow('ID,Design,Shape,Family,Graphic series,Truck,Equipment,Deck length mm,Deck width mm,Axle span mm,Axle midpoint offset mm,Wheel diameter mm,Wheel width mm,Track mm,Tail rise mm,Nose rise mm,Platform bow mm,Side rise mm,Body thickness mm,Triangles,Mesh parts,Bytes,GLB,SHA-256'.split(','))
  for q in index:w.writerow([q[k] for k in 'id name cut use series gear extra L W span shift dia breadth track tail nose arch crown thickness tri'.split()]+[len(q['pieces']),q['bytes'],q['file'],q['sha']])
 editor_files={p.ident:[(K/'Artwork'/p.slug/(tag+'.svg')).read_text() for tag in ['Registration','Print']] for p in BOOK}
 editor_files['CSV']=(K/'Board-index.csv').read_bytes().decode('utf8')
 (guide/'Stencils.js').write_text('window.BoardwalkArt='+json.dumps(editor_files,separators=(',',':'))+';\n')
 print(len(index),'boards',sum(r['bytes'] for r in index),'GLB bytes',sum(r['tri'] for r in index),'drawn triangles')
if __name__=='__main__':main()
