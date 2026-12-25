from binary import *
from timber import *
a=Mesh()
for i in range(3):a.tube('test',[V(0,0,i),V(.4,0,1+i)],[.4,.2],V(.5,.2,.1),7,i,O,axis=U)
st,cuts,_,_=a.finalize(3,1)
(W/'test.glb').write_bytes(encode(1,2,st,cuts))
print(decode(W/'test.glb')[0]['INDICES'].shape)
