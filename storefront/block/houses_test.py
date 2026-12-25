import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compose import *
from check import data,BVHTree,np
from portable import GLB
def trees(obs):
    vertices=[]; faces=[]
    for o in obs:
        v,f=data(o,{})
        faces.extend((f+len(vertices)).tolist())
        vertices.extend(v.tolist())
    return BVHTree.FromPolygons(vertices,faces,all_triangles=True)
def house(name):
    bpy.ops.wm.open_mainfile(filepath=str(D/(name+'.blend')))
    ctx.view_layer.update()
    root,=[o for o in ctx.scene.objects if o.get('part_code')]
    assert root.name==name and root.location.length<1e-5
    layer={o['layer']:o for o in root.children if o.type=='MESH'}
    lights=[o for o in root.children if o.type=='LIGHT']
    if name==BOAT: assert len(lights)==4
    glass=[o for k,o in layer.items() if 'glass' in k.lower()]
    assert glass
    for o in glass:
        for m in o.data.materials:
            assert m.get('thin_glass') and m.node_tree.nodes['Material Output'].inputs['Surface'].links[0].from_node.type=='MIX_SHADER'
    body=trees([o for k,o in layer.items() if k!='Roof'])
    roof=trees([layer['Roof']])
    foundation=trees([layer.get('Foundation') or layer['Masonry']])
    count=0
    for i in range(54):
        for j in range(54):
            x=.38+.0987*i;y=.38+.0987*j
            if name==BOAT and x+y<2*S+K+.018:continue
            r=roof.ray_cast((x,y,15),(0,0,-1),12)[0]
            f=foundation.ray_cast((x,y,-1),(0,0,1),1.01)[0]
            assert r and f and f.z<0 and r.z>3.412,(name,x,y,r,f)
            count+=1
    walls=[]
    for j in range(4):
        hits=0
        for i in range(21):
            p=Vector((.52+i*.246,-2,1.842))
            rotate=Matrix.Rotation(j*pi/2,3,'Z')
            q=rotate@(p-Vector((3,3,0)))+Vector((3,3,0))
            loc=body.ray_cast(q,rotate@Vector((0,1,0)),5)[0]
            hits+=int(loc is not None)
        assert hits>=17,(name,j,hits)
        walls.append(hits)
    poses={ob:ob.matrix_world.copy() for ob in root.children}
    root.location=(12,3,0)
    root.rotation_euler.z=pi/2
    ctx.view_layer.update()
    for ob,before in poses.items():
        assert np.allclose(np.array(ob.matrix_world),np.array(root.matrix_world@before),atol=1e-5)
    assert set(o.type for o in root.users_collection[0].objects)<={'EMPTY','MESH','LIGHT'}
    return dict(layers=list(layer),roof_and_base_pairs=count,hits_per_21_rays=walls,
                glass_polygons=sum(len(o.data.polygons) for o in glass),
                movable_children=len(poses),attached_lights=len(lights))
def extension():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    def add(key,x,y,a):
        before=set(ctx.scene.objects)
        assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(GLB/(key+'.glb')))
        r,=[ob for ob in set(ctx.scene.objects)-before if not ob.parent]
        r.location=(x,y,0);r.rotation_mode='XYZ';r.rotation_euler.z=radians(a)
        ctx.view_layer.update()
        return r
    layout=[(JUNCTION,30,30,0),(ROAD,36,30,0),(ROAD,39,30,0),(ROAD,36,36,90),(ROAD,36,39,90)]
    obs=[add(*x) for x in layout]
    surface=trees([c for r in obs for c in r.children])
    z=[]
    for i in range(2):
        for h in (36,39):
            for off in (-.013,-.0005,.0005,.013):
                for j in range(60):
                    x,y=h+off,30.031+j*.1
                    if i:x,y=y,x
                    hit=surface.ray_cast((x,y,1),(0,0,-1),1.2)[0]
                    assert hit and -.16<hit.z<-.10,(x,y,hit)
                    z.append(hit.z)
    return dict(glb_placements=layout,road_rays=len(z),limits=[min(z),max(z)])
def portable_shot():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(GLB/(BOAT+'.glb')))
    ctx.view_layer.update()
    glass={m.name:round(m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value,4)
       for m in bpy.data.materials if m.name in ('Quay / Crown','Quay / Pane')}
    assert len(glass)==2 and all(0<x<.26 for x in glass.values())
    world(*housecam)
    render('30-GLB-Boat',housecam,1410,1234,21)
    return glass
if __name__=='__main__':
    out={name:house(name) for name in HOUSES}
    out['extension']=extension()
    out['portable_alpha']=portable_shot()
    (D/'house-report.json').write_text(json.dumps(out,indent=2))
    print('BUILDINGS AND GLB ROAD TEST PASSED')

