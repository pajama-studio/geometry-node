"""Photograph the saved, reopened takes exactly as delivered. No proxy images."""
from scenes import *
def shoot(name,mode):
    r,obs=openfile(K/'Scenes'/(name+'.blend'))
    s=ctx.scene;s.render.use_persistent_data=True
    modes={'high':(2040,1552,36),'frames':(1192,906,14),'draft':(640,486,8)}
    w,h,n=modes[mode];s.render.resolution_x=w;s.render.resolution_y=h
    if mode=='high':frames=MARKS[name]
    elif mode=='draft':frames=[0,*MARKS[name],s.frame_end-1]
    elif mode=='frames':frames=range(s.frame_end)
    for j in frames:
        dest=W/mode/name/f'{j:03d}.png'
        if dest.exists() and dest.stat().st_size>0:continue
        s.frame_set(j+1);photo(dest,n)
    print('STORY',mode,name,s.frame_end,flush=True)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for mode in args[0].split('+'):
      for key in args[1:] or STAGES:shoot(key,mode)
