from baycheck import *
import stage6
boxes=list(recompute(6))
def cc(n,name,b):
 j=['AppleBlossom','Waterline','March','FieldGarden'].index(name)
 v=transform(b,0);r=run(b,v,key='six',verbose=False)
 if len(r['self']):
  for a in Counter((r['solids'][m[0]]['palette'],r['solids'][m[0]]['code']) for m in r['self']).items():print('Self',a)
 for i,l,h in boxes[j]:
  bad=[]
  for o in r['solids']:
   x,y,z=o['lo'];a,c,t=o['hi']
   d=np.minimum(h,[a,t,-y])-np.maximum(l,[x,z,-c])
   if min(d)>.00003:bad.append((o['palette'],round((a+x)*.5,3),round((y+c)*.5,3),round(t,3)))
  print(i,np.round(l,3),np.round(h,3),bad)
stage6.emit=cc;stage6.build()
