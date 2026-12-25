"""Build directed 3D vignettes. Examples below are generated from the same dispatch."""
import os,sys,time,json,importlib,re
from pathlib import Path
from art import *
ROOT=Path(os.environ.get('BELL',W/'stage'))
def coords(num):
 d={}
 if num==1:
  from houses import room
  lists='home pantry workshop printroom playroom garden port reading shops stars'.split()
  d=dict(id='LW01',name='After Dark',price=5,subtitle='100 animated miniature windows',tagline='Every window has a story.',levels=3,
   groups=['After supper','Fresh from the oven','The workshop','Paper and thread','Small adventures','The conservatory','At the waterfront','Quiet hours','Late opening','Above the rooftops'])
  stories=[]
  for g,pack in enumerate(lists):
   if not (BASE/(pack+'.py')).exists():continue
   lib=importlib.import_module(pack)
   for j,st in enumerate(lib.STORIES):
    assert len(lib.STORIES)==10
    stories.append((g*10+j+1,g,st))
  return d,stories,room
 mod=importlib.import_module(['','','rain','tide','diner','pier','insects','canal','works','repair','wind'][num])
 return mod.DESCRIPTOR,mod.INDEX,mod.build
def paths(n):
 d,_,_=coords(n);out=ROOT/(d['id']+'-'+slug(d['name']));return out,out/slug(d['name'])
def make(n,ids=None,levels=None,quiet=False):
 d,sts,fun=coords(n);out,job=paths(n);verification=out/'Verification';data=verification/'Inventory'
 t=time.time();assert len(sts)>0
 for i,g,story in sts:
  if ids and i not in ids:continue
  name,title=story[:2];filename=f'{i:03}-'+slug(name)
  cardfile=data/(filename+'.json')
  if cardfile.exists():card=json.loads(cardfile.read_text())
  else:card=dict(id=i,title=name,story=title,group=g,files={})
  card.update(id=i,title=name,story=title,group=g)
  for l in range(d['levels']):
   if levels and l not in levels:continue
   rel=(f'Models/LOD{l}/' if d['levels']>1 else 'Models/')+filename+'.glb'
   try:
    b=fun(i,story,l);rec=b.save(job/rel)
   except Exception:
    print('Error',filename,l,flush=True);raise
   rec['path']=rel;card['files'][str(l)]=rec;card['clip']=b.clip;card['root']=b.root
   if not quiet:print(filename,l,rec['triangles'],rec['bytes'],'Elapsed',round(time.time()-t,1),flush=True)
  dump(cardfile,card)
 return merge(n)
def merge(n):
 d,sts,fun=coords(n);out,job=paths(n);data=out/'Verification'/'Inventory'
 d['items']=[]
 for i,g,story in sts:
  name=story[0];f=data/(f'{i:03}-'+slug(name)+'.json')
  if f.exists():d['items'].append(json.loads(f.read_text()))
 dump(out/'Verification'/'Index.json',d)
 return d
def parse(a):
 s=set()
 for part in a.split(','):
  if part=='all':return
  p=[int(x) for x in part.split('-')];s.update(range(p[0],p[-1]+1))
 return sorted(s)
if __name__=='__main__':make(int(sys.argv[1]),*map(parse,sys.argv[2:4]))
