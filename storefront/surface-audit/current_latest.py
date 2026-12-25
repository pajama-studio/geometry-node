"""Reuse previous immutable pair tests by full arguments, run fresh for new placements or changed mesh streams."""
from report import *
from itertools import product
from subprocess import run
import hashlib
def build(mode):
 proposed=mode in ('repair','replacement','clean')
 trees=mode in ('legacy','study','replacement','clean','game-ready')
 sets={'legacy':'live-trees','study':'grove','replacement':'field','clean':'live-trees','game-ready':'field'}
 baseline={'buildings':'structures','repair':'assembled','legacy':'live','study':'grove','replacement':'proposed-field','clean':'live','game-ready':'field'}[mode]
 jobs=json.load(open(W/('after-mainland.json'if proposed else 'latest.json')))['pairs']
 out=W/('checked-'+mode)
 db=collections.defaultdict(list)
 for tag in (['candidate','inland']if proposed else['game','mainland'])+([sets[mode]]if trees else []):
  for e in data(tag):
   if e['level'].startswith('Motion'):continue
   for alias in (e['aliases']+[e['source']]if tag=='live-trees' else e['aliases']):db[alias].append((e['id'],e['level']))
 work=[];base=collections.defaultdict(list)
 oldtext=W/('cross-'+baseline+'.txt');stats=oldtext.with_suffix('.stats')
 if stats.exists():
  with oldtext.open()as f,stats.open()as result:
   for n,(row,rt)in enumerate(zip(f,result,strict=True)):
    parts=row.split()
    d=rt.strip().split(',')
    assert int(parts[0])==n==int(d[0])
    base[tuple(parts[2:])].append([int(v)for v in d[5::4]])
 stats=collections.Counter(); examples=[]; byclass=collections.Counter();total=np.zeros(6,dtype='i8');fresh=np.zeros(6,dtype='i8')
 def note(n,a,b,delta,origin='new'):
  nonlocal stats,total,fresh
  stats[origin]+=1;total+=delta
  if origin=='new':fresh+=delta
  p=jobs[n]; byclass[('works' if p['a'][0].startswith('works/')or p['b'][0].startswith('works/')else'placed')]+=1
  if sum(delta):examples.append([n,p['city'],p['a'][0],a,p['b'][0],b,origin,*delta])
 for i,p in enumerate(jobs):
  a,s,t=p['a'];b,r,v=p['b'];x,y,z=p['rel'];sy=1.
  if b.startswith('tree/')!=trees:continue
  if proposed and b=='garden/Arch-Trellis'and p['city']=='0,0':
   assert a=='rail/Tea-House';x,y,z=6.25,0.,-3.;r=.84;v=np.pi/2
  if mode=='study':
   _,k,variant=b.split('/');b='%03d'%(int(k)+1);sy=1.027 if int(variant)else .973
  assert db[a]and db[b],(a,b)
  for (ma,la),(mb,lb)in product(db[a],db[b]):
   key=ma+'-'+str(s)+'-'+str(t)
   fields=[ma,s,t,mb,r,v,sy if mode in ('study','legacy','game-ready') else 1,x,y,z]
   ref=tuple(map(str,fields))
   if ref not in base and sy==1.:
    alt=list(ref);alt[6]='1' if alt[6]=='1.0'else'1.0';ref=tuple(alt)
   if ref in base:
    vs=base[ref];assert all(t==vs[0]for t in vs)
    note(i,la,lb,vs[0],'repeat')
   else:work.append([key,*fields,i,la,lb])
 work.sort();print(mode,len(work),'new',stats['repeat'],'unchanged',flush=True)
 with out.with_suffix('.txt').open('w') as inp, out.with_suffix('.jobs').open('w') as meta:
  for n,x in enumerate(work):print(n,*x[:11],file=inp);print(*x[11:],file=meta)
 if work:
  with out.with_suffix('.txt').open()as inp:run([str(W/'contact'),str(W/'meshes'),str(out)],stdin=inp,check=True)
  with out.with_suffix('.stats').open()as f:
   for n,(a,rt)in enumerate(zip(work,f,strict=True)):
    d=rt.strip().split(',');assert int(d[0])==n
    note(*a[11:],[int(v)for v in d[5::4]])
 with out.with_suffix('.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['pair','centre','a','aLevel','b','bLevel','reference','same','reverse','partial','interface','nearSame','nearReverse']);w.writerows(examples)
 result={'streams':sum(stats.values()),'tested':dict(stats),'byClass':dict(byclass),'pairs':total.tolist(),'changedInputs':fresh.tolist(),'sourceLayouts':hashlib.sha256((W/('after-mainland.json'if proposed else'latest.json')).read_bytes()).hexdigest()}
 out.with_suffix('.json').write_text(json.dumps(result,indent=2))
 print(mode, result,flush=True)
if __name__=='__main__':
 for m in sys.argv[1:]:build(m)
