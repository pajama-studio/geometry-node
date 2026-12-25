"""Fit real courier clips to the physical basket and trigger. Coordinates here are Blender XYZ."""
from bonds import *
def distance_tool():
 target=STAGE/'distance'
 if not target.is_file()or target.stat().st_mtime<Path('distance.cpp').stat().st_mtime:
  subprocess.run(['c++','-O3','-std=c++17','-I',os.getenv('SD'),'-I',os.getenv('LW'),'distance.cpp','-o',str(target)],check=True)
 return str(target)
def gaps(rows):
 data=''.join(a+' '+b+' '+' '.join(str(s)for s in delta)+'\n'for a,b,delta in rows)
 out=subprocess.run([distance_tool(),str(STAGE)],input=data,check=True,text=True,capture_output=True)
 return [tuple(map(float,line.split(',')))for line in out.stdout.splitlines()]
def send(k,g):g.tofile(STAGE/(k+'.flat'))
def readcat(key,deg=0.,base=Z):
 d=json.loads((W/(key+'.json')).read_text())
 result=[];a=radians(deg)
 block=[]
 for n,(name,q) in enumerate(d['parts'].items()):
  v=np.asarray(q['v'],dtype=float).reshape(-1,3)
  x,h,z=v.T
  vp=np.stack([x*cos(a)+z*sin(a),x*sin(a)-z*cos(a),h-d['lo'][1]],axis=1)+np.asarray(base)
  ix=np.asarray(q['ix']).reshape(-1,3)
  sub=np.empty(len(ix),dtype=FMT)
  sub['v']=vp[ix];sub['object']=n
  result.append(sub)
  mid=v[ix].mean(axis=1)
  block.append((mid[:,0]*(-1 if key=='Boots'else 1)>.045)&(mid[:,2]>.211)&(mid[:,1]<.139)&(name=='Torso'))
 return np.concatenate(result),np.concatenate(block),list(d['parts'])
def aimed(b,q,knot_drop=0.):
 atoms,_,geo=flatten(b,q,0,knot_drop,False)
 loop=next(i for i,o in enumerate(atoms)if o['layer']=='PullKnot'and o['id']==1)
 select=geo['object']==loop
 send('loop',geo[select])
 send('restLift',geo[~select])
 return atoms
def candidates(key='Boots',knot_drop=0.,verbose=True):
 b,q=create()
 atoms=aimed(b,q,knot_drop)
 loc=b.table(0,knot_drop)['PawTarget']['at']
 cases=[]
 for deg in ([-82,-77,-72,-67,-62,-57,-52,-47,-42,-37,-32,-27]if key=='Boots'else[-46,-52,-58,-64,-70,-76,-82,-88,-94,-100,-106,-112,-118,-124,-130,-136,-142,-148,-154,-160,-166,-172]):
  cat,front,layers=readcat(key,deg);t=f'{key}{-deg}'
  send(t,cat);send(t+'paw',cat[front]);send(t+'body',cat[~front])
  paw=cat['v'][front].reshape(-1,3)
  toe=paw.mean(0)
  for x in np.arange(-.096,.112,.012):
   for y in np.arange(-.076,.072,.012):
    delta=(loc[0]+x-toe[0],loc[1]+y-toe[1],0.)
    if delta[0]>.94 and delta[1]<-.14:cases.append((t,delta,deg))
 direct=gaps([('loop',t+'paw',d)for t,d,_ in cases])
 # Make the final contact by a horizontal approach. Aim for < 0.3 mm without penetration.
 choices=[]
 for index,(row,case) in enumerate(zip(direct,cases)):
  if row[0]<.010:
   t,delta,deg=case
   if row[1]==0:choices.append(case)
 near=gaps([(v,p,delta)for t,delta,deg in choices for v,p in [('restLift',t),('loop',t+'body')]])
 keep=[]
 for j,(t,delta,deg)in enumerate(choices):
  a,c=near[j*2:j*2+2]
  if a[1] or c[1]or min(a[0],c[0])<.003:continue
  keep.append((deg,delta,min(a[0],c[0])))
 if verbose:print('Coarse',key,knot_drop,len(cases),len(choices),len(keep))
 if not keep:return []
 # Reduce gap along the direction of the nearest point, holding both hind feet planted.
 for _ in range(3):
  distances=gaps([('loop',key+str(-deg)+'paw',d)for deg,d,c in keep])
  updated=[]
  for (deg,d,c),r in zip(keep,distances):
   x,y=r[2]-r[5],r[3]-r[6]
   den=x*x+y*y
   if den<1.e-14:continue
   mul=min(2.2,(r[0]-.000108)*r[0]/den)
   target=(d[0]+mul*x,d[1]+mul*y,0.)
   updated.append((deg,target,c))
  keep=updated
 all_rows=gaps([(v,p,delta)for deg,delta,c in keep for t in [key+str(-deg)]for v,p in [('restLift',t),('loop',t+'body'),('loop',t+'paw')]])
 good=[]
 for j,(deg,delta,_)in enumerate(keep):
  a,c,p=all_rows[j*3:j*3+3]
  if a[1]or c[1]or p[1]or p[0]>.0006:continue
  score=min(a[0],c[0])-.0001*abs(deg+64)
  if score<.003:continue
  good.append(dict(score=score,deg=deg,pos=delta,collision=p[1]+a[1]+c[1],pawGap=p[0],loopBodyGap=c[0],bodyGap=a[0],onLoop=p[2:5],onFur=p[5:8],other=atoms[int(a[8])]['layer'],catPart=layers[int(a[9])]))
 good.sort(key=lambda q:-q['score'])
 if good and verbose:
  print(len(good),'options',good[0])
 return good
if __name__=='__main__':
 for key in ['BootsLeft','PipPaw','Boots']:
  for mm in [0,26]:
   rows=candidates(key,mm*.001)
   (W/f'{key}{mm}.json').write_text(json.dumps(rows,indent=1))
