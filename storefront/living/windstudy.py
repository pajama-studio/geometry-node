import sys,runpy,json
from prep import paths
d=runpy.run_path('studio-photo.py')
out,job=paths(10);s=out/'Verification';root=d['Path']('build/shots/set10')
root.mkdir(exist_ok=True,parents=True)
for label in sys.argv[sys.argv.index('--')+2:]:
 opt=[int(k)for k in label.split('/')]
 i,t,l,w,ang=(opt+[57,0,616,0][len(opt)-1:])[:5]
 src=next((job/f'Models/LOD{l}').glob(f'{i:03}-*.glb'))
 d['shoot'](src,root/('study'+'-'.join(map(str,opt))+'.png'),frame=t,w=w,h=w,samples=5,ambient=.39,paper=(.603,.544,.45),view=[(4.81,-10.,3.051),(-5.8,-10.,5.44),(4.18,10.,6.339),(.01,-10,1.63),(-9.81,1.48,1.344)][ang],margin=1.056)
