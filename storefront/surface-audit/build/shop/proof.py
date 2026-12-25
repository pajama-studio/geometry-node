"""Fast proofs for the shape and contact pass."""
from studio import *
def sample(ids,tag):
 clean()
 forms=col('Press run')
 for j,i in enumerate(ids):
  p=BOOK[i-1]
  h=board(p)
  root=install(h,forms,((j-(len(ids)-1)*.5)*.313,0,h.bounds()[1][2]*.001+.0001))
  root.rotation_euler.y=pi
 span=.313*len(ids)+.12
 studio((0,0,.065),(.035,-.14,1.8),span,base=0,paper='Paper',w=int(990*span),h=1220)
 render(tag,8)
def details(i,tag):
 clean()
 p=BOOK[i-1];h=board(p);g=col('Item')
 root=install(h,g,(0,0,h.bounds()[1][2]*.001+.0001));root.rotation_euler.y=pi
 focus=(0,p.axley(1)*.001,root.location.z-p.dia/2000)
 studio(focus,(.33,.55,.32),.315,0,w=1300,h=830)
 render(tag,12)
def profile(ids,tag):
 clean()
 g=col('Study')
 for j,i in enumerate(ids):
  h=board(BOOK[i-1])
  root=install(h,g,(0,(j-(len(ids)-1)*.5)*.412,0),-pi/2)
 studio((0,0,.061),(.13,-2.5,1.44),1.36,0,w=1500,h=int(len(ids)*245))
 render(tag,10)
if __name__=='__main__':
 sample([1,24,46,70,100],'shape-a')
 details(1,'tkp')
 details(54,'surf')
 details(100,'thru')
 profile([1,25,46,72,88,100],'shape-b')
