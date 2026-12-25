"""Prepare a compact local viewer directly from the finished binary geometry."""
from gltf import *
from quays import P
from urllib.parse import urlsplit,unquote
import gzip,base64,re
G=K/'Guide';G.mkdir(exist_ok=True)
def dataset():
 docs=json.loads((D/'references.json').read_text())
 pos={l['id']:l for l in json.loads((W/'map.json').read_text())['lots']}
 entries=[]
 for i,info,p in all_files():
  m=dict(id=i,name=info.get('title',info['name']),label=info['label'],family=info.get('kind') if i<=100 else info['category'].split('/')[-1],code=str(i).zfill(3) if i<=100 else 'H%02d'%(i-100),file=str(p.relative_to(K)),size=p.stat().st_size,low=info['min'],high=info['max'],tri=info['triangles'],parts=info['layers'])
  if i<=100:
   q=pos[i];d=docs[i-1];assert d['id']==i and d['local']==info['title'] and d['ref']==info['ref']
   assert 'commons.wikimedia.org'==urlsplit(d['photo']).netloc
   m.update(photo=d['photo'],source=d['reference'],cue=info['cue'],street=q['street'],group=q['district'],at=q['anchor'],angle=q['rot'],lens=info['lamp_center'][2])
  else:m.update(at=[0.,0.,0.],angle=0.,group='Harbour')
  centre=(np.array(m['high'])+m['low'])*.5
  u,v,h=centre;c=cos(m['angle']);s=sin(m['angle'])
  m['centre']=(np.array(m['at'])+[c*u-s*v,s*u+c*v,h]).tolist()
  m['radius']=float(np.linalg.norm(np.asarray(m['high'])-m['low'])*.5)
  entries.append(m)
 assert len(set(e.get('photo') for e in entries[:100]))==100
 return entries
def data():
 records=dataset()
 whole=Model(K/'Beacon-Hill.glb')
 palette=[];angles={};home=[[0,0,0]]+[m['centre'] for m in records]
 counts={};fly=[];allgroups=collections.defaultdict(list)
 def add(key,pts,ix,col,label):
  if col not in palette:palette.append(col)
  k=palette.index(col)
  centre=np.asarray(home[key])
  up=np.array([142.,151.,326.]) if key==0 else np.array([1024.,1024.,1024.])
  v=np.rint((pts-centre)*up);assert abs(v).max()<32766,(key,label,v.min(),v.max())
  code=key*256+k
  use=np.empty((len(pts),4),dtype='<i2');use[:,:3]=v.astype('<i2');use[:,3]=code if code<32768 else code-65536
  mesh=use[ix]
  # Glass is drawn back over solid objects with depth testing.
  glass=col in ('Clear','Glass')
  allgroups[int(glass),key].append(mesh)
 for root,nm,pts,ix,mat in whole.streams():
  key=root.get('extras',{}).get('id',0);add(key,pts,ix,mat,nm)
 for i,b,p in all_files():
  if i>100:
   for root,nm,pts,ix,mat in Model(p).streams():add(i,pts,ix,mat,nm)
 def accumulate(glass=0):
  rows=[];ranges=[];first=0;fit=0
  for i in range(151):
   blocks=allgroups[glass,i]
   num=sum(len(m) for m in blocks)*3
   ranges.append((first,num));rows.extend(blocks);first+=num
   if i==100:fit=first
  ret=np.concatenate(rows,axis=0).reshape((-1,4))
  assert first==len(ret)
  return ret,ranges,fit
 solid,opaque,city=accumulate(0);clear,trans,glass=accumulate(1)
 for i,m in enumerate(records,1):
  m['solid']=opaque[i];m['clear']=[len(solid)+trans[i][0],trans[i][1]]
  assert m['solid'][1]+m['clear'][1]==3*m['tri'],m
 meta=dict(mat=[dict(key=m,rgb=P[m]) for m in palette],length=len(solid)+len(clear),shown=[0,city,len(solid),glass],catalog=records)
 # Compress independent columns for predictable byte runs. Restore the original
 # interleaved shorts with a short browser-side transpose.
 mesh=np.concatenate([solid,clear],axis=0)
 packed=mesh.view(np.uint8).T.copy().tobytes();encoded=gzip.compress(packed,compresslevel=6,mtime=0)
 assert gzip.decompress(encoded)==packed
 (G/'geometry.js').write_text('window.ATLAS_GEOMETRY=[\n'+',\n'.join('"'+base64.b64encode(encoded[n:n+49152]).decode()+'"' for n in range(0,len(encoded),49152))+'\n];\n')
 (G/'index.js').write_text('window.BEACON_INDEX='+json.dumps(meta,separators=(',',':'),ensure_ascii=True)+';\n')
 (W/'atlas-index.json').write_text(json.dumps(meta,indent=1))
 print('Viewer payload',len(packed),len(encoded),'bytes. City triangles',(city+glass)//3,'with',len(palette),'swatches')
if __name__=='__main__':data()
