"""Photograph the reopened native files. No painted backgrounds or external props."""
from workshop import *
OUT=W/'photos';OUT.mkdir(exist_ok=True)
def reopen(j):
 path=K/'Blender'/(file_name(j)+'.blend')
 bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 ctx.scene.cycles.device='CPU'
 ctx.scene.render.filepath='//Render/Longwind.png'
 ctx.scene.frame_set(1)
 ctx.view_layer.update()
def image(label,w=1680,h=1239,samples=12):
 render(label,int(os.getenv('LW_SAMPLES',samples)),OUT,w,h)
def scene(j):
 reopen(j);s=ctx.scene
 image(file_name(j),1728,1274,13)
def macro(j,point,offset,span,name,fr=1,w=1540,h=1100,roof=False):
 reopen(j);ctx.scene.frame_set(fr)
 if roof:
  for o in ctx.scene.objects:
   if o.name.endswith(' | Roof'):o.hide_render=True
 camera(point,offset,span,w,h)
 image(name,w,h,16)
def details(j):
 if j==1:
  macro(0,(-.886,.119,1.392),(3.336,-8.6,3.178),4.19,'Counter',1,1584,1120)
  macro(0,(4.118,-.004,.955),(-3.624,-9.67,4.014),2.614,'Resin',1,1392,1112)
 if j==2:
  macro(1,(2.639,.888,1.929),(6.228,-11.768,7.769),8.69,'Brine',34,1664,1168)
  macro(1,(-1.328,.865,1.535),(-2.981,-7.321,3.244),2.545,'Balance',1,1344,1056)
 if j==3:
  macro(2,(.115,-.253,1.416),(6.419,-6.62,4.745),5.475,'Relay',29,1680,1176)
  macro(2,(-2.571,-.213,1.198),(3.742,-10.286,13.91),7.692,'Relay-Open',1,1680,1248,True)
 if j==4:
  macro(3,(-.238,.428,2.244),(4.989,-16.751,9.788),15.136,'Meadow',53,1824,1200)
  macro(3,(4.03,-3.113,.734),(4.19,-6.672,4.229),5.869,'Rows',76,1570,1044)
 if j==5:
  macro(4,(-3.047,-2.116,1.218),(4.053,-9.719,4.579),9.676,'Last-Post',70,1840,1184)
  macro(4,(-1.731,-2.751,.748),(5.551,-7.61,5.022),4.94,'Trolley',53,1540,1112)
PICKS={
 'Postbox':(0,(-.642,.051,1.472),(-2.199,-9.388,3.498),3.953,1),
 'Spout':(0,(4.144,.062,1.053),(-1.063,-9.586,2.56),2.552,1),
 'Pump':(1,(3.381,1.289,2.422),(5.519,-10.181,6.199),8.319,1),
 'Wheel':(2,(.025,-.242,1.343),(10.423,-1.823,5.951),4.777,57),
 'Paddles':(2,(.015,-.298,1.329),(9.162,-4.812,4.825),4.481,26),
 'Farm':(3,(-.203,.304,2.389),(4.471,-15.959,8.52),19.187,57),
 'Platform':(4,(-3.744,-2.136,1.362),(3.177,-11.754,4.86),10.543,90),
 'Beam':(4,(-2.107,-3.543,.813),(3.32,-9.349,5.145),4.54,65),
 'Trestle':(4,(-3.467,-3.316,.386),(3.46,-13.57,4.704),6.876,43),
 'Ravine':(2,(3.214,2.846,1.108),(-4.281,-6.792,6.756),6.366,1),
}
def studies(short,labels):
 for name in (labels or list(PICKS)):
  j,p,d,span,fr=PICKS[name];reopen(j);ctx.scene.frame_set(fr)
  w,h=(546,382)if short else (1680,1176)
  if name=='Paddles':
   # Reveal the wheel by removing three foreground assets on the other bank.
   for obj in ctx.scene.objects:
    if obj.name.startswith(('045-','049-','053-')):obj.hide_render=True
  camera(p,d,span,w,h)
  render(name,4 if short else 16,W/'preview' if short else OUT,w,h)
def main():
 args=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else ['full']
 if args[0] in ['studies','retakes']:return studies(args[0]=='studies',args[1:])
 for j in seq(args[1:]or['1-5']):
  if args[0]=='full':scene(j-1)
  elif args[0]=='details':details(j)
  elif args[0]=='review':
   reopen(j-1);render('Review'+str(j),4,W/'preview',756,558)
if __name__=='__main__':main()
