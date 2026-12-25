"""Render the shipped files. The only overrides are the camera, frame and sample budget."""
from assemble import *
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
PICS=W/'photos';PICS.mkdir(exist_ok=True)
MOTION=W/'motion';MOTION.mkdir(exist_ok=True)
def load(label,frame):
 bpy.ops.wm.open_mainfile(filepath=str(K/'Blender'/(label+'.blend')),load_ui=False,use_scripts=False)
 ctx.scene.frame_set(frame);ctx.view_layer.update()
def points():
 cache={};packs=[]
 for o in ctx.scene.objects:
  if o.type!='MESH' or o.name.startswith('Paper floor') or o.hide_render:continue
  if o.data.name not in cache:
   arr=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',arr)
   cache[o.data.name]=arr.reshape(-1,3)
  m=np.asarray(o.matrix_world);packs.append(cache[o.data.name]@m[:3,:3].T+m[:3,3])
 return np.concatenate(packs)
def fit(direction,box,w,h,pts=None):
 if pts is None:pts=points()
 q=(-Vector(direction)).to_track_quat('-Z','Y');rot=np.array(q.to_matrix());xy=pts@rot
 a,b=np.min(xy,0),np.max(xy,0);mid=(a+b)*.5
 l,t,r,bottom=box
 dx,dy=b[:2]-a[:2];span=max(dx/(1-r-l),dy/(1-t-bottom)*w/h)
 mid[0]-=(l-r)*span*.5;mid[1]-=(bottom-t)*span*.5*h/w
 target=rot@mid
 camera(tuple(target),tuple(Vector(direction).normalized()*151),float(span),w,h)
 scale=w/span
 x=(xy[:,0]-mid[0])*scale+w*.5;y=h*.5-(xy[:,1]-mid[1])*scale
 edge=[x.min()/w,y.min()/h,1-x.max()/w,1-y.max()/h]
 assert min(edge)>.024,edge
 print('Projected margins',w,h,' '.join(str(round(f,4)) for f in edge))
def snap(key,delta,pad,w,h,n=16):
 fit(delta,pad,w,h);render(key,n,PICS)
def macro(key,target,d,width,w=1760,h=1280,lens=None,n=18):
 camera(target,d,width,w,h,lens);render(key,n,PICS)
def stills():
 load('Tidemarch',14)
 snap('cover',(51,-69,33),(.041,.182,.041,.062),1512,1200,24)
 snap('wide',(51,-69,33),(.32,.077,.027,.074),1920,1080,24)
 snap('square',(51,-69,33),(.04,.179,.04,.064),1360,1360,22)
 snap('full',(51,-69,33),(.053,.059,.053,.074),2072,1536,20)
 ctx.scene.frame_set(1)
 snap('plan',(0,0,90),(.059,.059,.059,.059),1512,1512,16)
 snap('rear',(-38,68,42),(.051,.058,.051,.068),1782,1320,18)
 ctx.scene.frame_set(14)
 for key in ['shop0','shop1','shop2','shop3','shop4','shop5','tender','street','tea','legs','drive']:
  shot(key,None,1536,1116,14)
  (W/'preview'/(key+'.png')).replace(PICS/(key+'.png'))
 macro('lantern',(0,0,37.95),(5,-15,4.52),16.442,1694,1344)
 load('Night-Watch',28)
 snap('night',(51,-69,33),(.051,.068,.051,.068),1918,1420,24)
 macro('beacon',(0,0,37.95),(-7,-15,4.52),16.442,1694,1344,n=28)
 load('Low-Water-Wharf',1)
 snap('wharf',(12,-23,12),(.061,.068,.061,.078),1782,1320,20)
 load('Walker',29)
 snap('walker',(9,-26,6),(.064,.065,.064,.078),1782,1320,18)
 load('Walker',1)
 cloud=[]
 for f in range(1,97,4):
  ctx.scene.frame_set(f);cloud.append(points())
 fit((15,-24,9),(.064,.065,.064,.078),880,752,np.concatenate(cloud))
 for n in [1,17,33,49,65,81]:
  ctx.scene.frame_set(n)
  render('phase-%02d'%n,12,PICS)
def motion():
 load('Tidemarch',1);cloud=[]
 for i in range(1,97,2):
  ctx.scene.frame_set(i);cloud.append(points())
 fit((52,-67,26),(.043,.052,.043,.057),960,720,np.concatenate(cloud))
 for i in range(1,97):
  ctx.scene.frame_set(i);render('%03d'%i,5,MOTION)
def tests():
 load('Tidemarch',14)
 for key,delta,l,r in [('front',(0,-88,14),0,0),('port',(83,0,22),0,0),('back',(0,87,20),0,0),('below',(-32,-56,-8),0,0)]:
  if key=='below':bpy.data.objects['Paper floor'].hide_render=True
  snap(key,delta,(.045,.05,.045,.055),1056,792,6)
if __name__=='__main__':
 for task in sys.argv[sys.argv.index('--')+1:]:{'stills':stills,'motion':motion,'tests':tests}[task]()
