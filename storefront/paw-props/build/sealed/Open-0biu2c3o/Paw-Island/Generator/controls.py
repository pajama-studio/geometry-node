"""The transport is data only. All GLBs are clean, poseable objects."""
from joinery import *
def control(lo,hi,info,rest=0):
 return dict(min=lo,max=hi,rest=rest,help=info)
def bind(node,field,control,gain=1.,interval=None):
 return dict(node=node,field=field,control=control,gain=gain,**(dict(interval=interval)if interval else{}))
RIGS={}
DEMO={}
EYES={}
TIMES={}
def defs(key):
 if key in RIGS:return RIGS[key]
 if key=='ScratchTree':
  return dict(Lift=control(0,.78,'Stowed at 0.78 m. Use zero for the 1.14 m landing.'),Pull=control(0,.08,'Scratch stroke down the guides, in metres.'),Release=control(0,1,'Open the catch before lifting. Close at the lower stop.')),[
   bind('Shuttle','position.y','Lift'),bind('ScratchPad','position.y','Pull',-1),
   bind('Counterweight','position.y','Lift',-1),bind('Sheave','rotation.x','Lift',-1/.15),
   bind('LoadLine','scale.y','Lift',-1/1.024),bind('ReturnLine','scale.y','Lift',1/.356),
   bind('Pawl','rotation.x','Release',-.61)]
 if key=='SlidePad':
  return dict(Slide=control(0,.42,'Draw the ribbed sled towards the cat, in metres.')),[
   bind('Sled','position.z','Slide')]
 if key=='RopePost':
  return dict(Turn=control(-pi,pi,'Swivel the yardarm, in radians.'),Sway=control(-.61,.61,'Swing the cork along a tangent, in radians.')),[
   bind('Yardarm','rotation.y','Turn'),bind('Cork','rotation.x','Sway')]
 if key=='Hammock':
  return dict(Rock=control(-.29,.29,'Roll the canvas around its two pins, in radians.')),[
   bind('Sling','rotation.x','Rock')]
 if key=='SpringBoard':
  return dict(Tilt=control(-.235,.235,'Positive angles lower the front, in radians.')),[
   bind('Rocker','rotation.x','Tilt')]
 if key=='BoxTunnel':
  return dict(Flap=control(0,1,'Lift the flap out towards +Z and above head height.')),[
   bind('Hatch','rotation.x','Flap',-1.78)]
 if key=='YarnBall':
  return dict(Roll=control(-.85,.85,'Advance along Z in metres. The thread ball turns on X.')),[
   bind('Ball','position.z','Roll'),bind('Ball','rotation.x','Roll',1/.164)]
 if key=='FishLatch':
  return dict(Open=control(0,1,'Slide the fish for the first quarter, then swing the gate inwards.')),[
   bind('Fish','position.x','Open',.196,[0,.25]),bind('Gate','rotation.y','Open',-1.57,[.25,1])]
 raise KeyError(key)
def motion(b,controlValues):
 controls,bindings=defs(b.root)
 out={}
 for k in bindings:
  key=k['control'];c=controls[key];u=controlValues.get(key,c['rest'])
  assert c['min']-1.e-7<=u<=c['max']+1e-7
  if 'interval'in k:
   lo,hi=k['interval'];u=clamp((u-lo)/(hi-lo))
  n=k['node'];axis='xyz'.index(k['field'][-1]);mode=k['field'].split('.')[0]
  r=out.setdefault(n,{})
  t=u*k['gain']
  if mode=='position':
   p=list(gl(b.nodes[n]['p']));p[axis]+=t;r['translation']=p
  elif mode=='rotation':
   q=[0.,0.,0.,cos(t*.5)];q[axis]=sin(t*.5);r['rotation']=q
  else:
   v=[1.,1.,1.];v[axis]+=t;r['scale']=v
 return out
def matrices(b,values):
 pose=motion(b,values)
 matrices={}
 for key,n in b.nodes.items():
  state=pose.get(key,{})
  t=state.get('translation',gl(n['p']))
  x,y,z,w=state.get('rotation',(0,0,0,1))
  s=state.get('scale',(1,1,1))
  mat=np.eye(4)
  mat[:3,:3]=np.asarray([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],
  [2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])*np.array(s)[None,:]
  mat[:3,3]=t
  matrices[key]=matrices[n['par']]@mat if n['par']else mat
 return matrices
def evaluate(b,values):
 mats=matrices(b,values); result={}
 for k,m in b.layers.items():
  a=np.asarray(m.v)[:,[0,2,1]]*[1,1,-1]
  v=a@mats[k][:3,:3].T+mats[k][:3,3]
  result[k]=v[:,[0,2,1]]*[1,-1,1]
 return result
def example(key,t):
 if key in DEMO:return DEMO[key](t)
 # Bounds and timing are shared by the optional offline preview and action proofs.
 if key=='ScratchTree':
  start=.10;interval=.68/6
  i=clamp((t-start)/interval,0,6)
  n=min(5,int(i));u=i-n
  percent=(n+smooth((u-.08)/.54))/6
  return dict(Lift=.78*(1.-percent+smooth((t-.885)/.113)),Pull=.08*smooth(u/.56)*(1.-smooth((u-.6)/.4)),Release=1.-smooth((t-.782)/.04)+smooth((t-.847)/.035))
 if key=='SlidePad':return dict(Slide=.42*(smooth((t-.08)/.36)-smooth((t-.6)/.31)))
 if key=='RopePost':return dict(Turn=.904*sin(TAU*t),Sway=.58*sin(TAU*3*t))
 if key=='Hammock':return dict(Rock=.265*sin(TAU*t))
 if key=='SpringBoard':return dict(Tilt=.235*sin(TAU*2*t))
 if key=='BoxTunnel':return dict(Flap=smooth((t-.044)/.31)-smooth((t-.625)/.32))
 if key=='YarnBall':return dict(Roll=.736*sin(TAU*t))
 if key=='FishLatch':return dict(Open=smooth((t-.035)/.39)-smooth((t-.56)/.4))
 raise KeyError(key)
def motion_clip(b,length=5,fps=24):
 ticks=round(length*fps)
 return [(b.root+'Demo',[i/fps for i in range(ticks+1)],[motion(b,example(b.root,i/ticks))for i in range(ticks+1)])]
