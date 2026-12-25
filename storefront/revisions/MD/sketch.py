from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from studio import *
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['stands']
if 'stands' in args:
    clean()
    import market_day as gen
    gen.register()
    for i,key in enumerate(PRESETS):
        ctx.scene.cursor.location=[(-1.63,-1.12,0),(1.63,-1.12,0),(-1.63,1.12,0),(1.63,1.12,0)][i]
        assert bpy.ops.mesh.market_day_stand(**standard(key))=={'FINISHED'}
        o=ctx.active_object
        print(o.name,o['stand_width'],o['stand_count'],len(o.children),sum(len(c.data.loop_triangles) for c in o.children))
    gen.unregister()
    studio((0,0,1.12),(4,-8,5),8.65,w=1120,h=828)
    render('stands')
    camera((-1.63,-1.12,1.13),(2.71,-7,2.9),3.95,980,810)
    render('stand')

if 'cast' in args or 'pair' in args:
    from cast import figurine
    clean()
    for i in range(4 if 'cast' in args else 2):
        b=figurine(Builder(),i)
        label=['Ada','Theo','Viola','Porter'][i]
        pos=((-2.12+i*1.415,0,0) if 'cast' in args else ((-.631,-1.,0),(.627,-1.012,0))[i])
        r=([.38,-.181,.182,-.325][i] if 'cast' in args else [radians(58),radians(-58)][i])
        o=assemble(col(label),label,b.pack(label),pos,r)
        print(label,sum(len(c.data.loop_triangles) for c in o.children))
    if 'cast' in args:
        studio((.015,0,.87),(0,-6,1.83),5.49,w=1410,h=622)
        render('cast',12)
        camera((.015,0,.87),(0,6,1.71),5.49,1410,622)
        render('cast-rear',8)
    else:
        b=stand(Builder())
        assemble(col('Stand'),'Stand',b.pack('Orchard'))
        studio((.035,-.64,1.14),(1.12,-8,2.74),3.74,w=1110,h=996)
        render('pair',12)
        camera((0,-1.09,1.235),(0,-6,1.147),1.872,830,558)
        render('hand-off',14)

if 'hall' in args:
    from architecture import *
    clean()
    g=col('Market')
    b=hall(Builder())
    root=assemble(g,'Hall',b.pack('Hall'))
    print('Hall triangles',sum(len(o.data.loop_triangles) for o in root.children))
    for i,key in enumerate(PRESETS):
        opts=standard(key)
        opts['width']=min(2.495,opts['width'])
        b=stand(Builder(),**opts)
        meshes=b.pack('Stand')
        for s in (-1,1):
            assemble(g,'Stall',meshes,(4.5+s*3.118,.294+(i+.5)*2.853,0),-s*pi/2)
    studio((4.5,6,2.055),(10,-18,10),17.338,w=1280,h=975)
    render('hall',10)
    camera((4.5,3.1,2.232),(.61,-15,3.92),11.52,1120,840)
    render('hall-end',12)
    for o in root.children:
        if o['md_layer']=='Roof':o.hide_render=True
    camera((4.5,6,1.798),(-10,-14,19),18.92,1040,822)
    render('hall-cut',8)

for code in ('cider','dairy','florist','bakery'):
    if code not in args:continue
    from architecture import *
    clean()
    g=col('Shop')
    b=globals()[code](Builder())
    root=assemble(g,'Shop',b.pack('Shop'))
    print(code,sum(len(o.data.loop_triangles) for o in root.children))
    studio((3,3,2.16),(8.3,-13,7.32),10.36,w=978,h=850)
    point(g,(2.877,2.023,2.492),152)
    point(g,(3.133,4.09,2.448),123)
    render(code,10)
    camera((3,3,2.196),(-9.976,11,6.51),10.483,906,792)
    render(code+'-rear',8)
    for o in root.children:
        if o['md_layer'] in ('Roof','Gables'):o.hide_render=True
    camera((3,3,1.21),(5.92,-8,20.32),9.87,904,846)
    render(code+'-cut',8)

for name in ('First-Sale','Stocked-Hall','Hall-Square','Open-Street','Modules'):
    if name not in args:continue
    from district import *
    clean()
    roots=create(PLANS[name](),name=='Modules')
    print(name,len(roots),'parts,',sum(len(m.loop_triangles) for m in bpy.data.meshes),'stored triangles')
    if name in ('Hall-Square','Open-Street'):
        studio((13.5,13.5,.974),(28,-42,34),67.645,-.347,w=1544,h=1188)
        render(name,8)
        camera((13.5,13.5,.01),(0,0,84),48.239,1100,1100)
        render(name+'-plan',7)
    if name=='First-Sale':
        studio((0,.18,1.196),(2.911,-9,4.638),7.672,-.347,w=1060,h=859)
        render(name,8)
        camera((-.093,.1,1.21),(-1.845,-7.9,2.976),5.85,1090,776)
        render(name+'-cut',10)
    if name=='Modules':
        studio((11.732,5.229,1.332),(6.781,-28.29,29.765),39.38,-.356,w=1220,h=930)
        render(name,8)
    if name=='Stocked-Hall':
        studio((4.5,6,1.759),(9.474,-14.31,9.181),18.39,-.347,w=1050,h=839)
        render(name,8)
        camera((4.5,5.02,1.664),(0,-8,1.349),5.78,1080,795,lens=23)
        render(name+'-aisle',12)
