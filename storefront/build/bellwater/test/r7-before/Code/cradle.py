"""Check the two nonparallel saddles against the actual skiff in the truck, launch trolley and boat store."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from proof_views import *
def probes(on_boat,on_support,base,shift,dist):
    rows=[]
    for s in [-1,1]:
        # Sample a grid on each chock. Keel camber at the bow differs by ~21 mm.
        for x in [-.028,-.014,0.,.014,.028]:
            for y in [-.216,-.135,0,.135,.216]:
                p=Vector((s*dist+x+shift,y,base))
                bot=on_boat.ray_cast(p-Vector((0,0,.07)),(0,0,1),.123)[0]
                top=on_support.ray_cast(p+Vector((0,0,.074)),(0,0,-1),.119)[0]
                assert bot and top,(p,bot,top)
                rows.append([s,round(p.x,6),y,round((bot.z-top.z)*1000,6)])
    gaps=[v[-1] for v in rows]
    print('chock',len(gaps),min(gaps),max(gaps),flush=True)
    assert min(gaps)>-.094 and max(gaps)<.001,(min(gaps),max(gaps))
    return dict(rays_per_surface=len(gaps),min_mm=min(gaps),max_mm=max(gaps),samples=rows)
def inspect(roots):
    results=[]
    for i,r in enumerate(roots):
        k=r['bw_code']
        if k==LAUNCH:
            y=select_geo(r,lambda a,b:a=='Rescue dinghy',True)
            x=select_geo(r,lambda a,b:a=='Boat cradle' and b=='Bark',True)
            results.append(dict(root=k,**probes(y,x,1.795,Fit(TRUCKS[LAUNCH]).mid,.57)))
        elif k==STORE:
            def isolate(the_name):
                child=layer(r,'Room · '+the_name)
                mesh=child.data
                t=pose(2.844,2.946,Z,-pi/2).inverted()@child.matrix_local
                coords=[t@v.co for v in mesh.vertices]
                return tree(coords,[tuple(q.vertices) for q in mesh.loop_triangles])
            results.append(dict(root=k,**probes(isolate('Launch'),isolate('Slip trolley'),.461,0,.49)))
        elif k=='Slip-trolley':
            x=select_geo(r,lambda a,b:b=='Bark',True)
            hull=layer(next(o for o in roots if o['bw_code']=='Skiff'),'Hull and motor')
            boat=tree([hull.matrix_local@v.co+Vector((0,0,.461)) for v in hull.data.vertices],
                      [tuple(q.vertices) for q in hull.data.loop_triangles])
            results.append(dict(root=k,**probes(boat,x,.461,0,.49)))
    return results
def showcase():
    # Keep the complete boat in one frame and the forward trestle in another.
    output={}
    for glb in (False,True):
        roots=with_studio('Modules',glb)
        mode='GLB' if glb else 'Blend'
        boat=next(r for r in roots if r['bw_code']=='Skiff')
        cart=next(r for r in roots if r['bw_code']=='Slip-trolley')
        truck=next(r for r in roots if r['bw_code']==LAUNCH)
        for r in roots:
            for c in r.children:c.hide_render=r not in (boat,cart)
        origin=cart.location.copy()
        boat.location=origin+Vector((0,0,.461))
        bpy.data.objects['Paper floor'].location.z=-.00029
        ctx.view_layer.update()
        for key,point,delta,span in [('Trolley',(.27,0,.486),(1.19,-2,.69),3.844),('Chine',(.49,-.271,.529),(.846,-1,.064),1.65)]:
            proof('Keel-'+mode+'-'+key,[origin+Vector(point),Vector(delta).normalized()*9,span,1180,865],output,18)
        for c in list(boat.children)+list(cart.children):c.hide_render=True
        for c in truck.children:c.hide_render=False
        pt=truck.location+Vector((Fit(TRUCKS[LAUNCH]).mid,0,1.78))
        proof('Keel-'+mode+'-Carrier',[pt,(-6.544,-8,1.424),3.45,1180,865],output,18)
    return output
if __name__=='__main__':
    report={}
    for glb in (False,True):
        rr=opened('Modules',glb)
        record=inspect(rr)
        assert len(record)==3
        report['GLB' if glb else 'Blend']=dict(file=sha(path_for('Modules',glb)),supports=record)
    if 'render' in sys.argv:report['photos']=showcase()
    save_json('Keel-fit.json',report)
