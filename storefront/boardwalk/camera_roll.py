"""Product stills, the paired source and reimport proof cameras."""
from boardshop import *
from roundtrip import read,roots,parts
from bpy_extras.object_utils import world_to_camera_view

def letter(q,flipped):
 top=board(q).bounds()[1][2]*.001
 return top+.00008 if flipped else 0.
def isolate(base,nums,gl=False):
 if gl:
  clean()
  for q in nums:
   bpy.ops.import_scene.gltf(filepath=str(base/'Boards'/(BOOK[q-1].slug+'.glb')),import_shading='NORMALS',merge_vertices=False)
  ctx.view_layer.update()
 else:
  read(base/'Blender/Boardwalk-100.blend')
  for g in bpy.data.collections:
   if g.name not in [BOOK[n-1].slug for n in nums]:
    g.hide_render=True;g.hide_viewport=True
  ctx.scene.camera=None
 found=roots()
 return {n:found[BOOK[n-1].ident] for n in nums}
def rolling(base,folder):
 read(base/'Blender/Roll-Study.blend')
 ctx.scene.frame_set(25)
 camera((0,0,.074),(1.73,-.53,1.56),1.744,1870,1340)
 render('Rolling-stock',16,folder)
def shopshots(base,folder,paired=False,gl=False):
 if gl:
  read(base/'Boardwalk-Shop.glb')
  shoplights(1620,1220)
 else:read(base/'Blender/Boardwalk-Shop.blend')
 if paired:
  render('Shop-'+('Import' if gl else 'Blender'),8,folder,width=1134,height=854)
  return
 render('Store',22,folder,width=2430,height=1830)
 camera((-.408,.957,1.628),(.47,-5.65,.65),3.01,2220,1510)
 render('Racks',19,folder)
 camera((-.84,-.277,.872),(1.45,-3.55,2.79),2.03,1920,1280)
 render('Counter',19,folder)
def pairedshots(base,folder,gl):
 tag='Import' if gl else 'Blender'
 ids=[1,37,52,70,90,92,100,45]
 items=isolate(base,ids,gl)
 for i,n in enumerate(ids):
  o=items[n];p=BOOK[n-1];under=n!=90
  # The importer uses quaternion mode. Switch both formats before applying the diagnostic pose.
  o.rotation_mode='XYZ'
  o.location=((i%4-1.5)*.42,.66-1.322*(i//4),letter(p,under))
  o.rotation_euler=(0,pi if under else 0,0)
 studio((0,0,.073),(.032,-.48,5),2.1,base=-.00008,w=1080,h=1490)
 render('Set-'+tag,10,folder)
 for n in ids:
  if n==52:continue
  for o in items[n].children:o.hide_render=True
 q=BOOK[51];o=items[52]
 camera((o.location.x,q.axley(1)*.001+o.location.y,o.location.z-q.dia*.0005),(.31,.48,.36),.41,1160,783)
 render('Surf-'+tag,10,folder)
 shopshots(base,folder,True,gl)
def six(base,folder,ids,name,tilt=False,under=True):
 items=isolate(base,ids)
 for i,n in enumerate(ids):
  o=items[n];p=BOOK[n-1]
  o.location=((i-(len(ids)-1)*.5)*.357,0,letter(p,under))
  o.rotation_euler=(0,pi if under else 0,.175 if tilt else 0)
 studio((0,0,.073),(.06,-.39,5),.357*len(ids)+.168,base=0,w=2280,h=1530,paper='Ceramic')
 render(name,16,folder)
def closer(base,folder,ids):
 items=isolate(base,ids)
 for i,n in enumerate(ids):
  root=items[n];p=BOOK[n-1];h=board(p)
  left=(i-1)*1.65
  root.location=(left,0,letter(p,True));root.rotation_euler.y=pi
 lightset=studio((0,0,.12),(.32,.51,.3),.38,0,w=1800,h=1190,lightsize=1.12)
 for i,n in enumerate(ids):
  p=BOOK[n-1];o=items[n];x=o.location.x
  for lamp in lightset.objects:
   if lamp.type=='LIGHT' and lamp.data.type!='SUN':
    if not 'local' in lamp:lamp['local']=lamp.location.x
    lamp.location.x=lamp['local']+x
  focus=(x,p.axley(1)*.001,o.location.z-p.dia*.0005)
  camera(focus,(.32,.51,.32),.403 if n!=100 else .578,1850,1230)
  render('Hanger-'+p.ident,22,folder)
def terrain(base,folder):
 ids=[90,100]
 items=isolate(base,ids)
 for i,n in enumerate(ids):
  p=BOOK[n-1];o=items[n];o.location=(0,(i-.5)*.575,letter(p,i==1))
  o.rotation_euler=(0,pi if i==1 else 0,-pi*.533)
 studio((0,0,.132),(.54,-1.68,2.26),1.79,-.0001,w=2060,h=1545,lightsize=2.02)
 render('Hill-road',22,folder)
def edge(base,folder):
 ids=[1,19,38,54,68,87,96]
 items=isolate(base,ids)
 for i,n in enumerate(ids):
  o=items[n];p=BOOK[n-1]
  o.location=(0,0,(3-i)*.233+.81)
  o.rotation_euler.z=-pi/2
 studio((0,0,.891),(0,-3.6,.162),1.59,-.247,w=1620,h=1810,lightsize=2)
 render('Profiles',16,folder)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 base,folder=map(Path,args[:2]);folder.mkdir(exist_ok=True,parents=True)
 mode=args[2:]
 if 'room' in mode:shopshots(base,folder)
 if 'racks' in mode:
  read(base/'Blender/Boardwalk-Shop.blend')
  camera((-.408,.957,1.628),(.47,-5.65,.65),3.01,2220,1510)
  render('Racks',19,folder)
 if 'compare' in mode:
  pairedshots(base,folder,False);pairedshots(base,folder,True)
 if 'roll' in mode:rolling(base,folder)
 if 'truck' in mode:closer(base,folder,[1,54,100])
 if 'terrain' in mode:terrain(base,folder)
 if 'mix' in mode:six(base,folder,[4,10,12,19,23,46,93],'Weekend',True)
 if 'deck' in mode:six(base,folder,[6,22,35,42,50,54,88],'Grip',False,False)
 if 'edge' in mode:edge(base,folder)

