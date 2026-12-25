from portraits import *
FRAMES=[34,38,8,12,25,27,17,21,36,46,46,51]
def moves(raw=False):
 p=profile(1);root,obs=openfile(K/'Blender'/'001-Pip.blend');s=ctx.scene
 c=col('Mug');mug=place(c,'Tea-mug')
 path=json.loads((W/'cup'/(p.code+'.json')).read_text())
 for i,k in enumerate(FRAMES):
    switch(root,i,k);mug.hide_render=(i!=0);mug.location=(path['x'],path['y'][min(k,132)],0)
    fit(obs+([]if i!=0 else [mug]),(.89,-1,.29),.073,522,486)
    photo(W/'moves'/f'{i:02d}.png',12)
def views(ix,source,kind='blend'):
    p=profile(ix)
    root,obs=openfile(source/(p.label+'.'+kind))
    if kind!='blend':lights(False)
    paper()
    for k,t in [(0,36),(4,29),(5,23),(2,9),(9,45),(7,32)]:
     select_move(root,k,t)
     for key,angle in [('a',(.8,-1,.176)),('b',(1,-.07,.118)),('c',(0,-1,.14)),('d',(-.67,1,.18))]:
       cam((0,.009,.251),angle,.929,562,466)
       photo(W/'proof'/f'v-{p.code}-{kind}-{k:02d}-{key}.png',9)
if __name__=='__main__':
 a=sys.argv[sys.argv.index('--')+1:]
 if 'moves' in a:moves()
 if 'review' in a:views(1,K/'Blender')
 if 'compare' in a:views(1,K/'GLB','glb')

