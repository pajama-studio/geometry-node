from report import *
import subprocess,difflib,hashlib,math
base=Path(os.environ['MW'])
out=QA/'Candidates'/'Tea-House-Lane'
out.mkdir(parents=True,exist_ok=True)
src=base/'tools'/'quay.py';before=src.read_text()
old='("garden/Arch-Trellis", -25.4, -2.6),'
new='("garden/Arch-Trellis", -25.45, -3.0, 0.84, 90),'
assert before.count(old)==1
after=before.replace(old,new)
(out/'Keep-the-lane-clear.patch').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),'a/tools/quay.py','b/tools/quay.py')))
def capture(source):
 env={};result=[];blocks=[]
 exec(compile(source,'quay.py','exec'),env,env)
 def put(n,x,z,s=1,angle=0,h=0):result.append([n,x,z,s,angle,h])
 env['build'](put,lambda *a:blocks.append(a))
 return result,blocks
orig,raw=capture(before);alt,blocks=capture(after)
assert len(orig)==len(alt) and blocks==raw
delta=[i for i in range(len(orig))if orig[i]!=alt[i]]
assert len(delta)==1;idx=delta[0]
actual=json.load(open(base/'web'/'quay.json'))['props']
assert actual.count(orig[idx])==1
rev={'sourceSha256':hashlib.sha256(src.read_bytes()).hexdigest(),'current':orig[idx],'candidate':alt[idx],'otherPropChanges':0,'otherBlockChanges':0}
items=json.load(open(W/'harbour.json'))
a=next(e for e in items if e['key']=='garden/Arch-Trellis')
tea=next(e for e in items if e['key']=='rail/Tea-House')
house=next(e for e in items if e['key']=='house/06-*')
t='garden/Arch-Trellis'
reg=json.load(open(base/'web'/'library.json'))['registry'][t]
x,y,z=reg['min'];X,Y,Z=reg['max'];q=.84
b=dict(a,x=-25.45,y=0,z=-3.0,turn=math.pi*.5,scale=q,x0=-25.45+q*z,x1=-25.45+q*Z,z0=-3-q*X,z1=-3-q*x,y0=q*y,y1=q*Y)
idx=collections.defaultdict(list)
for r in data('game'):
 for key in r['aliases']:idx[key].append([r['id'],r['level']])
jobs=[];labels=[]
for name,e in [('original',a),('revision',b)]:
 close=[o for o in items if o!=a and o['x1']>=e['x0']-.001 and o['x0']<=e['x1']+.001 and o['z1']>=e['z0']-.001 and o['z0']<=e['z1']+.001 and o['y1']>=e['y0']-.001 and o['y0']<=e['y1']+.001]
 rev[name]=dict(nearby=[[o['key'],o['x'],o['z']]for o in close],metres={k:round(e[k],6)for k in ('x0','x1','y0','y1','z0','z1')},westGap=e['x0']-tea['x1'],eastGap=house['x0']-e['x1'])
 assert all('Pavement' in o['key'] for o in close)if name=='revision' else True
 for other in [tea,house]+[x for x in close if x!=tea and x!=house]:
  assert idx[other['key']]
  for (ra,al),(rb,bl) in itertools.product(idx[t],idx[other['key']]):
   jobs.append([len(jobs),name+ra,ra,e['scale'],e['turn'],rb,other['scale'],other['turn'],1.,*[other[p]-e[p]for p in ('x','y','z')]])
   labels.append([name,t,al,other['key'],bl,other['x'],other['z']])
work=W/'arch'
subprocess.run([str(W/'contact'),str(W/'meshes'),str(work)],input=''.join(' '.join(map(str,r))+'\n'for r in jobs),text=True,check=True)
records=np.loadtxt(work.with_suffix('.stats'),delimiter=',')
rev['checks']=[dict(pair=k,counts=[int(x)for x in v[5::4]]) for k,v in zip(labels,records)]
for tag in ['original','revision']:
 s=[x for x in rev['checks']if x['pair'][0]==tag]
 rev[tag]['samePlaneSameFacing']=sum(x['counts'][0]+x['counts'][2]for x in s)
 print(tag,rev[tag])
(out/'Checked-placement.json').write_text(json.dumps(rev,indent=1)+'\n')
