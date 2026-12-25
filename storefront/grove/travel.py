"""Three alternative scenes, one palette and one shared set of vertex streams."""
from binary import *
from levels import resurface,ringmesh,extremities
import hashlib,sys
def facets(k,streams,rec):
 all_ix=[];parts=[]
 pieces=rec['pieces']
 owner=np.repeat(np.arange(len(pieces)),[p[3] for p in pieces])
 keep=set(owner[extremities(streams['POSITION'])])
 if rec['counts'].get('Flower stalk',0):
  # A twig ending in a flower must keep its broad cup for the flower stem.
  start={tuple(streams['POSITION'][i+n-2]) for key,t,i,n,j,f,closed in pieces if key=='Flower stalk'}
  keep.update(m for m,(key,t,i,n,j,f,closed) in enumerate(pieces) if key=='Shoot' and tuple(streams['POSITION'][i+n-1])in start)

 for level in range(3):
  ix=[];spans=[]
  for m,((key,t,i,n,j,f,solid),typ) in enumerate(zip(pieces,rec['marks'])):
   if t>level:continue
   raw=streams['INDICES'][j:j+f]
   u=raw
   if m not in keep:
    if key in ('Shoot','Sprig') and level<=1 and n==11 and not 11<=k<=20:
     u=ringmesh([[i,i+1,i+2],[i+3,i+4,i+5]],i+n-2,i+n-1)
    elif key in ('Bark streak','Bark fleck','Midrib','Stamen','Fruit scar') and level<2:continue
    elif key=='Midrib' and (not 11<=k<=20):continue
    elif 11<=k<=20 and key in ('Fruit','Leaf','Calyx','Shoot'):
     u=raw if level==2 else resurface(key,i,n,typ,t,level,raw)
    elif key=='Sprig' and k in range(51,61) and n==11:
     u=ringmesh([[i,i+1,i+2],[i+3,i+4,i+5]],i+n-2,i+n-1)
    elif key in ('Trunk','Bough','Aerial root','Fruit'):
     u=resurface(key,i,n,typ,t,max(level-1,0),raw)
    elif key in ('Petal','Leaf','Pinna','Fan leaf','Leaflet','Calyx','Cone scale','Needle','Stamen'):
     # Keep the petiole and the tip. Use simplified leaf rims in tighter game budgets.
     coarse=key in ('Needle','Stamen') or typ and typ[0] in ('long','feather','fine')
     lod=0 if level<2 or coarse else 1
     if typ and typ[0]=='fan':u=raw if level==2 else resurface(key,i,n,typ,t,level,raw)
     elif level==2 and (key in ('Pinna','Fan leaf') or typ and typ[0] in ('needle','long') and m%4==0):u=raw
     else:u=resurface(key,i,n,typ,t,lod,raw)
   spans.append((key,t,len(ix),len(u),solid))
   ix.extend(u)
  all_ix.append(np.asarray(ix,dtype='<u2'))
  parts.append(spans)
 combined=np.concatenate(all_ix)
 remap,sub=np.unique(combined,return_inverse=True)
 attrs={name:a[remap] for name,a in streams.items() if name!='INDICES'}
 out=np.split(sub.astype('<u2').reshape(-1,3),np.cumsum([len(v) for v in all_ix[:-1]]))
 for tier,v in enumerate(out):
  assert np.all(attrs['_BUD'][v,3]<=tier)
  assert set(extremities(attrs['POSITION'])).issubset(set(v.flatten().tolist()))
  assert len(v)>0
 assert len(out[0])<len(out[1])<len(out[2]),(k,[len(q)for q in out])
 return attrs,out,parts
def encode_game(k,attrs,sets):
 attrs=portable(attrs)
 x=spec(k);block=bytearray();views=[];accessors=[]
 def stream(a,target):
  isIndex=target==34963
  v=dict(buffer=0,byteOffset=len(block),byteLength=a.nbytes,target=target)
  acc=dict(bufferView=len(views),componentType={'u1':5121,'u2':5123,'f4':5126}[a.dtype.str[1:]],count=a.size if isIndex else len(a),type='SCALAR' if isIndex else 'VEC'+str(a.shape[1]))
  views.append(v);accessors.append(acc)
  block.extend(a.tobytes());block.extend(bytes(-len(block)%4))
  return len(accessors)-1
 a={}
 for key in ['POSITION','NORMAL','COLOR_0','_FLEX','_BUD']:
  a[key]=stream(attrs[key],34962)
  if key=='POSITION':accessors[-1].update(min=attrs[key].min(0).astype(float).tolist(),max=attrs[key].max(0).astype(float).tolist())
  if key=='COLOR_0':accessors[-1]['normalized']=True
 scenes=[];nodes=[];meshes=[]
 for slot,l in enumerate([2,1,0]):
  label=kinds(l)
  scenes.append(dict(name=label,nodes=[slot]))
  nodes.append(dict(name=title(k)+' '+label,mesh=slot,extras=dict(id=code(k),family=x['family'],level=label,height=x['h'],spread=x['d'])))
  meshes.append(dict(name=title(k)+' '+label,primitives=[dict(attributes=a,indices=stream(sets[l],34963),material=0,mode=4)]))
 doc=dict(asset=dict(version='2.0',generator='Pajama Miniatures | Bellwater Grove Field Pack 1.0.0',copyright='Pajama Miniatures 2026'),scene=0,scenes=scenes,nodes=nodes,meshes=meshes,materials=[dict(name='Brush colour',doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.84))],buffers=[dict(byteLength=len(block))],bufferViews=views,accessors=accessors)
 label=json.dumps(doc,ensure_ascii=True,separators=(',',':')).encode('ascii')
 label+=b' '*(-len(label)%4)
 return pack('<4sIII4s',b'glTF',2,28+len(label)+len(block),len(label),b'JSON')+label+pack('<I4s',len(block),b'BIN\0')+bytes(block)
def multi(path):
 b=Path(path).read_bytes();off=28+unpack_from('<I',b,12)[0]
 a,doc=decode(path);del a['INDICES'];ix=[]
 assert [s['name']for s in doc['scenes']]==['Near','Mid','Far']
 for m in reversed(doc['meshes']):
  acc=doc['accessors'][m['primitives'][0]['indices']]
  v=doc['bufferViews'][acc['bufferView']]
  ix.append(np.frombuffer(b,dtype='<u2',count=acc['count'],offset=off+v['byteOffset']).reshape(-1,3))
 return a,ix
def generate(k):
 path=I/'Trees'/(code(k)+'.glb')
 path.parent.mkdir(exist_ok=True,parents=True)
 rec=json.loads(track(k).read_text())
 st=decode(destination(k))[0]
 a,ix,parts=facets(k,st,rec)
 b=encode_game(k,a,ix)
 path.write_bytes(b)
 check,ti=multi(path)
 assert all(np.array_equal(a[n],check[n])for n in check) and all(np.array_equal(e,f) for e,f in zip(ti,ix))
 costs=[len(v) for v in ix]
 print(title(k),costs,len(b),flush=True)
 write(W/'game-pieces'/(code(k)+'.json'),parts)
 entry=dict(id=code(k),variety=k-1,name=spec(k)['name'],title=spec(k)['title'],family=spec(k)['family'],type=spec(k)['shape'],file='Trees/'+path.name,sceneKey='grove/'+str(k-1),variantKeys=['tree/%d/%d'%(k-1,v) for v in [0,1]],h=spec(k)['h'],d=spec(k)['d'],vertices=len(a['POSITION']),triangles={kinds(z):costs[z] for z in [2,1,0]},bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 write(W/'field'/(code(k)+'.json'),entry)
 return entry
if __name__=='__main__':
 entries=[generate(k) for k in which(sys.argv[1:])]
 if len(entries)==100:
  write(I/'manifest.json',entries)
  print('Average',np.array([list(e['triangles'].values())for e in entries]).mean(0))
