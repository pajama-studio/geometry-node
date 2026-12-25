from studio import *
def trail(n,low=False,samples=7,folder=W/'proofs',w=1160,h=718):
 clean();s=ctx.scene
 p=BOOK[n-1];model=board(p);g=col(p.label)
 z=model.bounds()[1][2]*.001
 base=0 if not low else z+.0002
 root=install(model,g,(0,0,base),rot=-pi*.5)
 root.rotation_euler.y=pi if low else 0.
 studio((0,0,z*.46),(1.38,-2.34,2.24),p.L*.00149,base=-.0003,paper='Paper',w=w,h=h)
 render(p.slug+('-under' if low else '-top'),samples,folder=folder)
if __name__=='__main__':
 for n,b in [(90,False),(100,True),(45,True),(85,False),(75,True)]:trail(n,b)
