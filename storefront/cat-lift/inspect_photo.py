from photo import *
from verify import import_lift,ladder_state
def wire(key,quick):
 f,unroll,opt=SHOTS[key]
 import_lift()
 ladder_state(unroll);ctx.scene.frame_set(f-1);ctx.view_layer.update()
 lights()
 height=bpy.data.objects['Basket'].location.z
 if key not in ('Wheel','Ladder','Back'):
  place_cat('PipSeat'if key=='Loft'else'Pip',(0.,.008,height+FLOOR),.091)
 if key=='Through':place_cat('BootsStay',WATCH,-1.50)
 if key in ('Knot','Partners'):place_cat('Boots',BOOTS,radians(-52))
 shot('Imported-'+key,*opt,quick=quick)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for k in args[1:]:wire(k,args[0]=='quick')

