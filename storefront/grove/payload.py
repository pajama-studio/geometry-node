"""Consolidate the original indexed geometry once for the offline editor."""
from binary import *
import base64,zlib,sys
def export(k):
 folder=K/'Guide'/'Trees';folder.mkdir(exist_ok=True,parents=True)
 meta=json.loads(track(k).read_text());parts=meta['pieces']
 attrs,_=decode(destination(k))
 n=len(attrs['POSITION'])
 labels={'Leaf','Leaflet','Fan leaf','Needle','Midrib','Pinna'}
 tag=np.repeat([int(p[0]in labels)for p in parts],[p[3]for p in parts]).astype('u1')
 assert len(tag)==n
 raw=bytearray(pack('<IIII',n,*[m for _,m in meta['cuts']]))
 for name in ['POSITION','NORMAL','COLOR_0','_FLEX','_BUD']:raw.extend(attrs[name].tobytes())
 for j in [0,1]:raw.extend((W/'index'/(code(k)+'-'+str(j)+'.idx')).read_bytes())
 raw.extend(attrs['INDICES'].tobytes());raw.extend(tag.tobytes())
 u=base64.b64encode(zlib.compress(raw,6)).decode('ascii')
 (folder/(code(k)+'.js')).write_text('groveData("'+code(k)+'","'+u+'");\n',encoding='ascii')
 x=spec(k)
 coords={key:value for key,value in x.items()if key in ('title','family','h','d')}
 return dict(id=code(k),**coords,counts=[n for m,n in meta['cuts']],blades=sum(1 for a,*_ in parts if a in labels and a!='Midrib'),petals=meta['counts'].get('Petal',0),fruit=meta['counts'].get('Fruit',0))
if __name__=='__main__':
 entries=[export(k)for k in range(1,101)]
 write(W/'web.json',entries)
