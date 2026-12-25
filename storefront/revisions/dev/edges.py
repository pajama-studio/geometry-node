"""Avoid a collapsed inset when a bevel consumes a very short source edge."""
import bpy,bmesh
def limit_bevels(objs):
    ctx=bpy.context
    ctx.view_layer.update()
    graph=ctx.evaluated_depsgraph_get()
    data=[(o,m,float(m.width))for o in objs if o.type=='MESH' for m in o.modifiers if m.type=='BEVEL']
    def broken(o):
        me=o.evaluated_get(graph).data
        return any(t.area<1.0e-11 for t in me.loop_triangles)
    options=[.925,.831,.717,.606,.493,.379,.274,.192,.146,.1,.065,.038]
    for factor in options:
        data=[v for v in data if broken(v[0])]
        if not data:return
        for o,m,w in data:
            print('Clearance',o.name,round(factor,4),flush=True)
            m.width=w*factor
        ctx.view_layer.update()
    for o,m,w in data:
        if broken(o):print('Small surface',o.name,flush=True)
def polish(me):
    if not any(t.area<1.0e-11 for t in me.loop_triangles):return
    bm=bmesh.new()
    bm.from_mesh(me)
    # Only shorten edges of the same face. Never weld neighbouring solids by proximity.
    bmesh.ops.dissolve_degenerate(bm,dist=.000003,edges=list(bm.edges))
    bm.to_mesh(me);bm.free();me.update()
    n=sum(t.area<1e-14 for t in me.loop_triangles)
    if n:print('Check after transform',me.name,n,flush=True)

