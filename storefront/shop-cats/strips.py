"""Live-action selector stills, rendered from each cat's own file."""
from moves import *
def strip(p,mug_only=False):
 root,obs=openfile(K/'Blender'/(p.label+'.blend'))
 c=col('Mug');mug=place(c,'Tea-mug')
 path=json.loads((W/'cup'/(p.code+'.json')).read_text())
 mug.scale=(path['sx'],abs(path['sx']),path['sz'])
 s=ctx.scene;s.render.use_persistent_data=True
 for j,t in enumerate(FRAMES[:1] if mug_only else FRAMES):
    switch(root,j,t);mug.hide_render=j!=0;mug.location=(path['x'],path['y'][t],0)
    ctx.view_layer.update()
    a=[.96,.65,.97,.74,.84,-.31,.788,.563,.926,.75,.92,.798][j]
    fit(obs+([]if j!=0 else [mug]),(a*p.turn,-1,.327),.075,234,194)
    photo(W/'strips'/p.code/f'{j}.png',6)
 print('STRIP',p.code,flush=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for i in range(int(args[0]),int(args[1])+1):strip(profile(i),'mug' in args)
