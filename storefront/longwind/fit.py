from contact import *
from layout import *
import functools
def vectorized(ax,theta):
 mat=np.eye(3)
 j=(ax+1)%3;k=(ax+2)%3;mat[j,j]=mat[k,k]=cos(theta);mat[j,k]=sin(theta);mat[k,j]=-sin(theta)
 return mat
@functools.lru_cache(240)
def static(b,k):
 d=b.layers[k]
 idx,owner,src=triangles(d)
 return np.array(d.v)[idx]
def element(row,k,phase):
 b=row['b'];v=static(b,k);a=b.axes.get(k,{}).get('motion')
 if a and phase:
  pivot=b.axes[k];anchor=np.asarray(pivot['at']);theta=np.interp(phase,*zip(*angles(a)))
  q=vectorized('XYZ'.index(pivot['axis']),theta)
  v=((v-anchor)@q)+anchor
 return v@vectorized(2,row['ang'])+np.array(row['at'])
def write(flat,rows,phase,per=True):
 out=[];each=[]
 with flat.open('wb')as file:
  for row in rows:
   b=row['b']
   for k in b.layers:
    if k in row.get('hide',[]):continue
    m=element(row,k,phase)
    q=np.empty((len(m),10),np.float32)
    q[:,:9]=m.reshape(-1,9)
    q[:,9].view(np.int32)[:]=len(out);q.tofile(file)
    out.append(row['tag'].split('-')[0]+'.'+row['tag'].split(' ')[-1]+':'+k if 'id'in b.info else 'Site:'+k)
    each.append([len(m),m.min(axis=(0,1)).round(4).tolist(),m.max(axis=(0,1)).round(4).tolist()])
 return out,each
def short(name):
 return name.split(':')[0]if not name.startswith('Site')else name
def scan(label,rows,phase=0,quiet=False,guests=False):
 folder=W/'fit';folder.mkdir(exist_ok=True,parents=True)
 path=folder/(label+'.flat')
 out,each=write(path,rows,phase)
 subprocess.run([tool(),str(folder),'pairs'],input=label+'\n',text=True,check=True)
 path.unlink()
 edges=[[out[int(k)]for k in ls]for ls in csv.reader((folder/(label+'.link')).open())]
 d=collections.defaultdict(set);crossings=[]
 for a,e in edges:
  if short(a)!=short(e):
   d[short(a)].add(short(e));d[short(e)].add(short(a))
   if not a.startswith('Site'):crossings.append((a,e))
 groups={short(k)for k in out if not k.startswith('Site')}
 touch=set(k for k in d if k.startswith('Site'))
 for j in range(len(groups)):
  nxt=touch.union(*(d[k]for k in touch))
  if nxt==touch:break
  touch=nxt
 loose=sorted(groups-touch)
 if not quiet:
  print(label,len(out),'loose:',loose,flush=True)
  for a,e in crossings:print(' ',a,e)
 return dict(label=label,time=phase,crossings=crossings,loose=loose,layers=dict(zip(out,each)),edges=edges)
if __name__=='__main__':
 for j in seq(sys.argv[1:]or['1-5']):
  sc=Display(j-1,int(os.getenv('LW_L',0)))
  label=sc.name+'-'+str(sc.lod)
  q=scan(label,sc.rows)
  (W/'fit'/(label+'.json')).write_text(json.dumps(q))
