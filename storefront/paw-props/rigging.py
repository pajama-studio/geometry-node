"""Named string geometry with two independent driver nodes per segment."""
from joinery import *
def spans(b,*rows):
 b.ropes=getattr(b,'ropes',[])
 for node,a,c,load,radius,kind in rows:
  assert node in b.layers and all(i in b.nodes for i in (a,c,load))
  length=norm(sub(b.origins[a],b.origins[c]))
  assert length>.01
  b.ropes.append(dict(node=node,fromNode=a,toNode=c,loadNode=load,radius=radius,mode=kind,restLength=round(length,8),
    localStart=[round(i,8)for i in gl(sub(b.origins[a],b.origins[node]))],localEnd=[round(i,8)for i in gl(sub(b.origins[c],b.origins[node]))]))
