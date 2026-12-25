"""Exercise the generated browser exports against the matching native Blender character."""
import sys,os,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bank_test import *
from town_at_work import cast,load_performance
from collections import Counter
def paints(r):
    result={}
    for o in r.children:
        if o.type!='MESH':continue
        result[o['tw_layer']]={o.data.materials[k].get('tw_key')for k in set(p.material_index for p in o.data.polygons)}
    return result
def trial(path,settings):
    n,f,h,c,l,t=settings['recipe']
    samples={}
    for mode,times in [('MOMENT',[1,peak(cards[n]),70]),('WALK',[7,18])]:
        clean()
        root=cast(ctx,KIT,n,f,h,c,l,max(t,0),t!=-1)
        if mode=='MOMENT':colors=paints(root)
        load_performance(ctx,root,KIT,mode,True)
        for k in times:
            ctx.scene.frame_set(k)
            samples[(mode,k)]=snapshot(root)
    assert sha(path)==settings['sha256']
    r=import_model(path)
    assert len(r.pose.bones)==57 and len(bpy.data.actions)==2
    differences={}
    colors2=paints(r)
    for layer in colors:
        if colors2[layer]!=colors[layer]:differences[layer]=[sorted(colors[layer]-colors2[layer]),sorted(colors2[layer]-colors[layer])]
    assert not differences,(path.name,differences)
    count=sum(len(ob.data.loop_triangles)for ob in r.children if ob.type=='MESH')
    assert count==settings['triangles']
    table={}
    for (mode,k),pts in samples.items():
        r.animation_data.action=None
        for t0 in r.animation_data.nla_tracks:t0.mute=True
        for pb in r.pose.bones:pb.matrix_basis=Matrix.Identity(4)
        label=cards[n].title if mode=='MOMENT' else 'Walk'
        action=next(a for a in bpy.data.actions if a.name.endswith(label))
        r.animation_data.action=action
        r.animation_data.action_slot=action.slots[0]
        ctx.scene.frame_set(k-1)
        a=measure(pts,snapshot(r))
        mm=max(a.values())*1000.
        table[mode+'-'+str(k)]=round(mm,6)
        assert mm<.16,(path.name,k,mm,a)
    print('BROWSER',path.stem,max(table.values()),flush=True)
    return dict(**settings,worst_mm=max(table.values()),frames_mm=table)
def verify(location):
    tests=json.loads((location/'cases.json').read_text())
    select=sys.argv[sys.argv.index('--')+1:]
    scores={}
    for name in select or list(tests):
        scores[name]=trial(location/(name+'.glb'),tests[name])
    if not select:
        title='Browser-clicks' if location.name=='clicks'else 'Builder-assemblies'
        (CHECK/(title+'.json')).write_text(json.dumps(dict(code=sha(KIT/'Builder/cast.js'),tests=scores),indent=1))
if __name__=='__main__':verify(WORK/os.getenv('CASES','casts'))

