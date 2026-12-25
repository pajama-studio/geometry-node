from assemble import *
def compose(b,delta,pad=.171):
 a=Vector(delta).normalized();rot=(-a).to_track_quat('-Z','Y');m=rot.inverted().to_matrix()
 p,q=bounds(m@Vector(v) for obj in b.layers.values() for v in obj.v)
 center=rot@Vector([(x+y)/2 for x,y in zip(p,q)])
 size=max(q[0]-p[0],q[1]-p[1])*(1+pad)
 return center,a*size*2.18,size
def portrait(b,id,out,width=360):
 clean();mesh=col('Model');install(b,mesh)
 angle=(3.96,-8,3.094)
 if id in (11,12,14,19,27,29,30,31,32,33,34,37,38,39,40,46,51,52,55,56,58,59,71,72,75,80,87,88,94,97,99):
  angle=(3.18,-5.83,7.62)
 if id in [1,2,7,8,9,13,15,16,17,41,42,43,44,45,46,50,82,83,90,96,100]:angle=(3.52,-8.43,2.869)
 if id in [23,25,26,27,57,61,62,63,64,65,70,72,77]:angle=(-3.904,-8.026,3.148)
 if id in [4,5,21,28]:angle=(6,-7.5,3.119)
 if id in [11,18]:angle=(4.181,-8.94,-3.789)
 if id in [51,52]:angle=(-4.121,-7.063,3.724)
 if id==12:angle=(3.47,-7.914,4.78)
 target,delta,span=compose(b,angle)
 g=studio(target,delta,span,base=b.bounds()[0][2]-.0004,paper='Paper',w=width,h=width)
 # A separated transparent cutout for the contact sheet and asset browser.
 bpy.data.objects['Paper floor'].hide_render=True
 scene=ctx.scene;scene.render.film_transparent=True
 scene.render.image_settings.color_mode='RGBA'
 scene.cycles.max_bounces=5;scene.cycles.transparent_max_bounces=9
 render('%03d'%id,7,out)
if __name__=='__main__':
 out=W/'portraits';out.mkdir(exist_ok=True)
 args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
 for i,b in models().items():
  if not args or str(i) in args:portrait(b,i,out)
