"""Site the working town within the reserved road envelope."""
from fitting import *
from quays import home,vessel,cottages
def extras(a):
 homes=[home(i).spec() for i in range(len(cottages))]
 residents=[];rng=random.Random(34379)
 roads=a['roads']+a['links']
 gates=[]
 for b in a['lots']:
  p,q=b['lane'],b['loc']
  gates+=Route([p,q],False).intervals(.913)
 seq=[(j,r) for j,r in enumerate(a['roads']) if j>1]+[(11+j,r) for j,r in enumerate(a['links']) if not r.get('ocean') and j in (1,2,3,4,6,7,8,9,10,11,12,13,15,16,17,20)]
 limits={2:7,3:9,4:8,5:7,6:6,7:5,8:9,9:4,10:5}
 for i,r in seq:
  course=Route(r['ps'],False);count=0
  choices=[5.5+n*5.3 for n in range(int((course.length-8)/5.3))]
  rng.shuffle(choices)
  for t in choices:
   if count>=limits.get(i,2):break
   p=course.locate(t);ang=course.tangent(t)
   flanks=(1,-1) if i in (2,3) else (-1,1)
   ok=False
   for sign in flanks:
    for attempt in range(3):
     if ok:break
     if i in (2,3) and sign<0 and (p[1]>-24 or p[0]<-130 or p[0]>105):continue
     if i>8 and sign>0 and p[1]>98:continue
     j=rng.choice([3,4,6,8,10,11,15]) if (i in (2,3) and sign<0) or attempt==2 else rng.randrange(16)
     st=homes[j];v,u=st['min'],st['max']
     width=u[0]-v[0]+.604;depth=u[1]-v[1]+.638
     sag=r['width']/2+depth/2+rng.uniform(.994,3.84)
     c=plus(p,xf((0,sag*sign,0),frame(ang)))
     heading=ang+(pi if sign<0 else 0)+rng.uniform(-.123,.123)
     anchor=plus(c,xf((-(u[0]+v[0])/2,-(u[1]+v[1])/2,0),frame(heading)))
     l=dict(id=101+len(residents),home=j,index=i,street=r['name'],district='Village',loc=c,anchor=anchor,rot=heading,w=width,d=depth,station=t,lane=p,ocean=False)
     f=rectangle(l)
     if abs(c[0])>172 or c[1]>115 or (abs(c[0])<35 and c[1]<-5):continue
     if any(sep(f,rectangle(g))<1.758 for g in a['lots']+residents if xylen(l['loc'],g['loc'])<24):continue
     if any(inside(x,y,l,m['width']/2+.581) for m in roads for x,y,z in m['ps'][::2] if abs(c[0]-x)<14 and abs(c[1]-y)<14):continue
     if any(inside(x,y,l,1.283) for x,y,z in gates if abs(c[0]-x)<12 and abs(c[1]-y)<12):continue
     path=Route([c,p],False).intervals(.772)
     if any(inside(x,y,g,1.221) for g in a['lots']+residents if xylen(l['loc'],g['loc'])<24 for x,y,z in path):continue
     if i in (2,3) and any(abs(c[0]-x)<7 and abs(c[1]-y)<6 for x,y,z in [(-23,-19,0),(11,-12,0),(36,-16,0)]):continue
     residents.append(l);gates+=path;count+=1;ok=True
    if ok:break
 print('Local buildings',len(residents),'of',len(set(g['home'] for g in residents)),'kinds')
 a['lots']+=residents
 print('All plot clearances',conflicts(a))
 return a
if __name__=='__main__':
 towns=extras(json.loads((W/'settled.json').read_text()))
 (W/'districts.json').write_text(json.dumps(towns))

