"""Build the ten source files, example, catalogue and self-contained GLBs."""
import sys,os,re,json,hashlib,time,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exchange import *
from library import presentation
from directory import groups
from dataclasses import asdict
def team(n):
    return '%02d-'%n+'-'.join(groups[n-1].replace('&',' ').title().split())
def subset(p):return 'Teams/'+team(1+p.id//10)+'.blend'
def source(p):return KIT/subset(p)
def roster():
    index=[]
    for p in entries:
        index.append(dict(number=p.id+1,code=p.code,person=p.name,job=p.role,kit=p.tool,
            team=p.group,fit=p.fit,grip=fits[p.fit],hand=('Left' if p.hand==1 else 'Right' if p.hand==-1 else 'Both'),
            uniform=p.outfit.replace('_',' ').title(),hair=p.hair.replace('_',' ').title(),swatch=p.palette.title(),
            layers=list(['Face','Hair and hat','Coat','Trousers','Sleeves','Shoes','Neck','Left hand','Right hand','Equipment']),
            filename=subset(p),collection=p.code,model='Characters/'+p.code+'.glb',prop='Equipment/'+p.code+'.glb',icon='Portraits/'+p.code+'.jpg'))
    return index
def save_index():
    (KIT/'Catalogue.json').write_text(json.dumps({'title':'Town at Work','version':'1.0.0','roles':roster()},indent=1,ensure_ascii=True)+'\n')
def tags(o,p):
    o.asset_mark()
    o.asset_data.author='Pajama Miniatures'
    o.asset_data.description=p.name+' | '+p.role+' with '+p.tool.lower()+'. '+fits[p.fit]+'. 57 skin joints, native pose controls.'
    for k in ['Town at Work','Miniatures',p.group,p.role,p.tool,fits[p.fit],'Rigged']:o.asset_data.tags.new(k)
    o['tw_code']=p.code
def group_file(n=0):
    clean()
    allchars=[]
    if n:
        chosen=entries[(n-1)*10:n*10]
        path=source(chosen[0]);title=groups[n-1]
    else:
        chosen=[entries[q-1]for q in (1,11,21,6)]
        path=KIT/'First-Shift.blend';title='First shift'
    ctx.scene.name=title
    for i,p in enumerate(chosen):
        c=col(p.code)
        if n:
            # Modest separation between rows, all roots on the floor. No extra plinth travels with an actor.
            x=(i%5-2)*1.106+(.093 if i>=5 else -.093);y=1.723 if i>=5 else -1.723
            a=10 if (i%2) else -9
        else:
            x=(i-1.5)*1.107;y=.093*cos(3*i);a=[15,-17,4,-14][i]
        r=person(p,c,(x,y,0),radians(a),True)
        assert r.name==c.name==p.code
        r['tw_fit']=p.fit
        r['tw_main_hand']=p.hand
        r['tw_wardrobe']=p.id+1
        r['tw_tool_id']=p.id+1
        r['tw_face']=p.id+1
        r['tw_hair']=p.id+1
        r['tw_version']='1.0.0'
        for o in r.children:
            o.data['tw_groups']=json.dumps(list(o.vertex_groups.keys()))
            for mat in o.data.materials:
                mat['tw_key']=mat.name.split(' | ')[-1].split('.')[0]
        tags(c,p)
        print('Made',p.code,flush=True)
        allchars.append(r)
    if n:studio((0,-.074,.959),(0,-7.2,4.59),6.08,-.0007,'Parchment',2048,1536,8.9)
    else:studio((0,-.12,.899),(0,-7.38,1.91),4.432,-.0007,'Parchment',2304,1152,5.9)
    presentation(allchars)
    path.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    print('Completed',path.name,path.stat().st_size,flush=True)
def open_roles(n):
    path=KIT/'Teams'/(team(n)+'.blend') if n else KIT/'First-Shift.blend'
    bpy.ops.wm.open_mainfile(filepath=str(path))
    ctx.view_layer.update()
    people=sorted([o for o in ctx.scene.objects if o.type=='ARMATURE'],key=lambda r:r.name)
    return people
def to_glb(n):
    people=open_roles(n)
    for r in people:
        r.location=(0,0,0);r.rotation_euler=(0,0,0)
        ctx.view_layer.update()
        write(r,KIT)
def draw_singles(n):
    people=open_roles(n)
    sheet=WORK/'duets'
    detail=WORK/'palms'
    sheet.mkdir(exist_ok=True);detail.mkdir(exist_ok=True)
    candidates=set(os.getenv('PICK','').split())
    for r in people:
        for item in r.children:item.hide_render=True
    for r in people:
        p=entries[r['tw_number']-1]
        if candidates and str(p.id+1) not in candidates:continue
        views=os.getenv('SHOTS','pair hand').split()
        # Both views use the exact source mesh in the supplied pose.
        r.location=(0,0,0);r.rotation_euler=(0,0,0)
        for item in r.children:item.hide_render=False
        ctx.view_layer.update()
        front=11*p.hand if p.fit=='C' else 7*p.hand if p.fit=='A' else -13 if p.hand>0 else 13
        rear=180-21 if p.id%2 else 201
        height=max(v.co.z for child in r.children for v in child.data.vertices)*p.height
        tall=max(2.04,height*1.148)
        wide=tall*.63
        r.location=(-wide*.5,0,0);r.rotation_euler.z=radians(front)
        ctx.scene.objects['Paper floor'].hide_render=False
        if 'pair' in views:
            others=[]
            t=Matrix.Translation(Vector((wide*.5,0,0)))@Matrix.Rotation(radians(rear),4,'Z')@Matrix.Scale(p.height,4)
            for item in r.children:
                o=put(ctx.scene.collection,'Reverse study',item.data)
                o.matrix_world=t
                others.append(o)
            ctx.view_layer.update()
            camera((0,-.082,height*.512),(0,-7.56,1.72),tall*1.26,1056,838)
            render(p.code,12,sheet)
            for o in others:bpy.data.objects.remove(o,do_unlink=True)
        if 'hand' in views:
            r.location=(0,0,0);r.rotation_euler.z=0
            ctx.view_layer.update()
            m=Matrix([r['tw_socket_matrix'][4*j:4*j+4]for j in range(4)])
            c=r.matrix_world@m.translation
            look=Vector((p.hand*3.15,-4.11,1.54))
            if p.fit=='B':look=Vector((-.83,-4.78,-1.172))
            if p.fit=='A':look.z=-1.
            if p.fit=='D':look=Vector((p.hand*1.19,-4.4,1.26))
            if p.fit=='C':look=Vector((-p.hand*2.42,-4.2,.9))
            ctx.scene.objects['Paper floor'].hide_render=True
            camera(c,look,(.61 if p.fit=='B' else .398)*p.height,696,522)
            render(p.code,10,detail)
        for item in r.children:item.hide_render=True
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    op=args[0]
    if op=='source' and (not args[1:] or not (KIT/'Catalogue.json').exists()):save_index()
    for n in (list(map(int,args[1:])) or list(range(0 if op=='source' else 1,11))):
        {'source':group_file,'glb':to_glb,'portraits':draw_singles}[op](n)

