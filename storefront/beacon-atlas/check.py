from studio import *
def pose(b,w,h,delta,add=.083):
 import mathutils
 a=Vector(delta).normalized()
 cam=(-a).to_track_quat('-Z','Y');mat=cam.inverted().to_matrix()
 r1,r2=bounds(mat@Vector(v) for m in b.layers.values() for v in m.v)
 centre=cam@Vector([(x+y)/2 for x,y in zip(r1,r2)])
 span=max(r2[0]-r1[0],(r2[1]-r1[1])*w/h)*(1+add*2)
 return centre,a*span*2,span
def test(b,suf='',delta=(4,-8,2.61),w=620,h=776,samples=6,folder=W/'proofs'):
 clean();g=col('Asset');install(b,g)
 centre,v,span=pose(b,w,h,delta)
 studio(centre,v,span,paper='CoolPaper',w=w,h=h)
 render(b.name+suf,samples,folder)
if __name__=='__main__':
 a=catalog()
 for arg in sys.argv[sys.argv.index('--')+1:]:
  test(make(a[int(arg)-1]))
