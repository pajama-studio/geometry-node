from gallery import *
DRAFT=os.getenv('DRAFT')=='1'
OUT=W/('sketch'if DRAFT else 'photographs')
def res(w,h):return (round(w*.424),round(h*.424))if DRAFT else (w,h)
def snap(n,target,view,width,w=1800,h=1300,samples=22):
 w,h=res(w,h)
 fit(target,view,width,w,h)
 shot(OUT/(n+'.png'),6 if DRAFT else samples)
def vineyard():
 reopened();C.scene.frame_set(95)
 snap('Reading-Pool',(0,0,2.065),(9.7,-23.91,15.638),20.94,2172,1578,28)
 snap('The-book',(-.79,.31,1.166),(2.4,-9.03,4.49),8.42,1836,1280,30)
 snap('At-the-turn',(-.02,.14,2.063),(-16.34,-13.58,10.55),20.62,1728,1300)
 snap('Garden-detail',(-1.82,-.16,1.471),(.83,-8.21,3.564),5.018,1296,1100,28)
def group():
 clean();setup(8,False,True,2.5)
 g=col('Orchard promenade')
 for k,x,y,s,ang in [(1,-6.535,-.246,1.091,.18),(52,-3.82,.615,.704,.08),(13,-.795,-.35,1.072,-.33),(33,2.573,.234,.967,-.694),(61,6.05,-.275,.813,.36)]:
  o=tree(k,g);o.location=(x,y,0);o.rotation_euler.z=ang;o.scale=(s,s,s)
 snap('Line',(-.28,0,2.574),(0,-18,3.35),18.3,2200,908,32)
def library():
 lib=reopened()
 C.window.scene=lib
 snap('Library',(0,0,2.55),(.01,-30,75),75.8,2460,2380,20)
def studies():
 for k in [1,13,33,52,61,83,77,34]:
  clean();setup(8,False,True,1.1)
  o=tree(k,col('Study'))
  p=spec(k);h=p['h'];d=p['d']
  view=(6,-14,3.76)
  count=code(k)
  if k==13:
   snap('Orchard',(0.09,-.12,h*.526),(4.83,-13.41,3.3),4.862,1536,1460,30)
   snap('Pippin',(.127,-.623,2.015),(5.7,-13.5,1.27),1.91,1460,1130,35)
  if k==1:
   snap('Blossom',(.125,-.735,2.549),(4.118,-14.28,2.104),1.06,1540,1102,36)
   snap('Cherry',(.111,-.051,2.69),(2.8,-14.8,3.67),3.65,1500,1040)
  if k==33:
   snap('Maple',(.54,-.91,2.343),(5.4,-14.3,2.612),1.534,1540,1102,36)
  if k==52:
   snap('Spruce',(.448,-.416,3.741),(5.4,-14.3,2.612),1.467,1540,1102,36)
  if k==61:
   snap('Willow',(.18,-.18,2.768),(2.85,-16.11,2.81),6.173,1350,1430,26)
  if k==83:
   snap('Palm',(-.152,-.565,h*.813),(1.7,-13.78,7.41),4.36,1568,1220,30)
  if k==77:
   snap('Pine',(0,-.2,2.8),(1.65,-14.17,3.2),6.47,1320,1250,24)
  if k==34:
   snap('Fan',(.32,-.744,h*.595),(6.19,-14.55,3.56),1.293,1540,1102,32)
def compare():
 for k in [13,61,52,1,33]:
  for t in (0,1,2):
   portrait(k,t,440 if DRAFT else 964,OUT.name,8 if DRAFT else 24,clear=True)
def video():
 reopened()
 s=C.scene;s.frame_set(1)
 fit((-.863,.118,1.91),(2.08,-9.82,3.767),9.33,1152,816)
 s.render.image_settings.file_format='PNG';s.render.fps=24
 s.cycles.samples=13;s.cycles.adaptive_threshold=.055
 s.render.use_persistent_data=True
 output=W/'frames';output.mkdir(exist_ok=True)
 s.frame_start=int(os.environ.get('FIRST','1'));s.frame_end=int(os.environ.get('LAST','192'))
 s.render.filepath=str(output/'Pool-')
 bpy.ops.render.render(animation=True)
if __name__=='__main__':
 for label in sys.argv[sys.argv.index('--')+1:]:
  dict(group=group,studies=studies,garden=vineyard,compare=compare,library=library,video=video)[label]()
