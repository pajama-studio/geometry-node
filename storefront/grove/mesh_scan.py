"""Surface acceptance of a fresh, independent tree-pack rebuild, with no game checkout."""
from travel import *
import subprocess
a=Path(os.environ['SURFACE'])
rows=[]
def parse(p,v,ix,key):
 T=np.zeros((len(ix),10),dtype='<f4')
 T[:,:9]=v[ix].reshape(-1,9)
 uid=hashlib.sha256(T.tobytes()).hexdigest()[:24]
 T.tofile(a/'meshes'/(uid+'.flat'))
 rows.append([p.name,key,uid,len(ix)])
for k in range(1,101):
 for t in range(3):
  f=destination(k,t);d,_=decode(f);parse(f,d['POSITION'],d['INDICES'],kinds(t))
 f=I/'Trees'/(code(k)+'.glb');d,sets=multi(f)
 for t,ix in enumerate(sets):parse(f,d['POSITION'],ix,'Field '+kinds(t))
for row in (a/'native-trees.jsonl').read_text().splitlines():
 x=json.loads(row);rows.append([x['source'],x['level'],x['id'],x['faces']])
raw=''.join(i+'\n' for i in sorted(set(r[2] for r in rows)))
def run(m,args):
 return subprocess.run([str(a/m),str(a/'meshes'),*args],input=raw,text=True,capture_output=True,check=True).stdout
run('find',[str(a/'results')])
again={s.split(',')[0]:[int(v)for v in s.split(',')[1:]]for s in run('repeat',[]).splitlines()}
for n,lev,i,tri in rows:
 assert again[i]==[tri,0,0,0]
 outcome=np.loadtxt(a/'results'/(i+'.counts'),delimiter=',')
 assert outcome[0]==tri and not outcome[1]and not outcome[3::4].sum(),(n,lev)
for f in ['field-audit','audit']:
 docs=sorted((W/f).glob('*.json'));assert len(docs)==300
 for file in docs:assert all(not seq for seq in json.loads(file.read_text()).values()if type(seq)==list),file
write(R/'Tests'/'Rebuilt-mesh-check.json',dict(measured=rows))
print('No duplicate faces, partial overlaps or close parallel pairs in',len(rows),'tested streams.')
