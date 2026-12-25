"""Dimensioned whitebox parts. Blender space is X right, Y down the course, Z up."""
from common import *
from dataclasses import dataclass
from types import SimpleNamespace
import csv
LIB={}
CATS={}
ctx=None
def add(key,category,size,notes,origin='base',**extra):
    global ctx
    if key in LIB:raise KeyError(key)
    ctx=SimpleNamespace(key=key,mesh=Mesh(),info=dict(key=key,group=category,size=list(size),origin=origin,note=notes,**extra),shapes=[])
    ctx.info['collision']=ctx.shapes
    LIB[key]=ctx
    return ctx
def collision(c,sz):
    ctx.shapes.append(dict(box=[*map(lambda n:round(n,6),c),*map(lambda n:round(n,6),sz)]))
def block(c,sz,colour='Chalk',bevel=.015,physics=True,bands=None):
    x,y,z=c;w,d,h=sz
    if physics:collision(c,sz)
    a=w/2;b=d/2;t=z-h/2;u=z+h/2
    bev=min(bevel,a*.17,b*.17,h*.115)
    if bev<.0001:
        ctx.mesh.box(c,sz,colour);return
    def ring(h,r):
        x1=a-r;x2=a-bev*1.28;y1=b-r;y2=b-bev*1.28
        return [(x+X,y+Y,h) for X,Y in [(x1,y2),(x2,y1),(-x2,y1),(-x1,y2),(-x1,-y2),(-x2,-y1),(x2,-y1),(x1,-y2)]]
    rows=[(t,bev,colour),(t+bev,0,colour)]
    for dz,col in sorted(bands or []):
        if bev+.0001<dz<h-bev-.0001:rows.append((t+dz,0,col))
    rows.extend([(u-bev,0,colour),(u,bev,colour)])
    ctx.mesh.solid([ring(v,r) for v,r,k in rows],[k for v,r,k in rows],smooth=False)
def decal(points,z,mat):
    vs=[(x,y,z) for x,y in points]
    area=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(vs,vs[1:]+vs[:1]))
    ctx.mesh.quad(vs if area>0 else vs[::-1],mat)
def rect(x,y,z,w,h,col):
    a=w/2;b=h/2
    decal([(x-a,y-b),(x+a,y-b),(x+a,y+b),(x-a,y+b)],z,col)
def on_front(x,y,z,w,h,col):
    a=w/2;b=h/2
    ctx.mesh.quad([(x-a,y,z-b),(x+a,y,z-b),(x+a,y,z+b),(x-a,y,z+b)],col)
def grid(w,d,z,colour='Grid',spacing=1,x0=0,y0=0):
    n=round(w/spacing);m=round(d/spacing)
    for i in range(1,n):
        x=x0+i*spacing-w/2
        rect(x,y0,z+.0016,.013,d-.035,colour)
    for j in range(1,m):
        y=y0+j*spacing-d/2
        rect(x0,y,z+.0019,w-.035,.013,colour)
def ticks(w,d,z,ink='Edge'):
    # The staggered corner registration marks show the actual module boundary.
    for s in (-1,1):
        for t in (-1,1):
            rect(s*(w*.5-.15),t*(d*.5-.066),z+.0026,.2,.026,ink)
            rect(s*(w*.5-.062),t*(d*.5-.15),z+.0026,.026,.15,ink)
def platform(key,w,d,h=.25,z=0,group='Decks',note='',col='Chalk'):
    add(key,group,(w,d,h),note or 'Walkable grid slab. The pivot is on its upper face.','top' if not z else 'base')
    block((0,0,z-h/2),(w,d,h),col,.011,True,[(.025,'Pen'),(.06,'Edge'),(h*.61,'Cloud'),(h-.038,col)])
    grid(w,d,z)
    ticks(w,d,z)
def arrow(cx,cy,z,colour='Amber',s=1.):
    for d in (-1,1):
        decal([(cx+x*d*s,cy+y*s) for x,y in [(0,-.09),(.53,-.45),(.53,-.135),(0,.24)]],z,colour)
def tag_box(x,y,z,w,h,c,side):
    if side=='flat':rect(x,y,z,w,h,c)
    else:on_front(x,y,z,w,h,c)
# Original seven-row plate lettering. Never require an external font.
LETTERS={'0':'0E11131519110E','1':'040C040404040E','2':'0E11010204081F','3':'1E01010E01011E',
 '4':'02060A121F0202','5':'1F10101E01011E','6':'0E10101E11110E','7':'1F010204080808','8':'0E11110E11110E',
 '9':'0E11110F01010E','.':'00000000000606','M':'111B1515111111','H':'1111111F111111','W':'11111115151B11',
 'A':'0E11111F111111','B':'1E11111E11111E','C':'0F10101010100F','D':'1E11111111111E','E':'1F10101E10101F',
 'F':'1F10101E101010','G':'0F10101311110F','I':'0E04040404040E','J':'0702020212120C','K':'11121418141211',
 'L':'1010101010101F','N':'11191515131111','O':'0E11111111110E','P':'1E11111E101010','Q':'0E11111115120D',
 'R':'1E11111E141211','S':'0F10100E01011E','T':'1F040404040404','U':'1111111111110E','V':'111111110A0A04',
 'X':'11110A040A1111','Y':'11110A04040404','Z':'1F01020408101F',' ':'00000000000000','+':'0004041F040400','-':'0000001F000000'}
def write(label,x,y,z,height=.22,mat='Chalk',side='front'):
    cell=height/7
    for index,ch in enumerate(label):
        code=bytes.fromhex(LETTERS[ch])
        offset=x+(index-(len(label)-1)/2)*cell*6
        for j,row in enumerate(code):
            start=None
            for i in range(6):
                ink=i<5 and row&(16>>i)
                if ink and start is None:start=i
                if not ink and start is not None:
                    px=offset+((i-1+start)*.5-2)*cell
                    k=cell*(3-j)
                    tag_box(px,y+(k if side=='flat' else 0),z+(0 if side=='flat' else k),(i-start)*cell,cell,mat,side)
                    start=None
def stair(key,w,d,rise,count):
    dy=d/count;dz=rise/count
    add(key,'Stairs',(w,d,rise),f'{count} treads. Rise {dz:.3f} m each, going {dy:.3f} m. Ascend along +Y in Blender.',step=round(dz,5),going=round(dy,5))
    # Split the side into trapezoids and triangles. A single stair-shaped
    # n-gon would let FBX readers form zero-area triangles along the rake.
    sides=[]
    for x in (-w/2,w/2):
        def at(i,j):return ctx.mesh.vertex((x,i*dy-d/2,j*dz))
        b=[at(i,0) for i in range(count+1)]
        u=[b[0]]+[at(i,i) for i in range(1,count+1)]
        v=[at(i,i+1) for i in range(count)]
        sides.append((b,u,v))
        def face(*ids):ctx.mesh.polygon(ids if x<0 else ids[::-1],'Cloud')
        for i in range(count):
            if i==0:face(b[i],v[i],u[i+1],b[i+1])
            else:
                face(b[i],u[i],u[i+1],b[i+1])
                face(u[i],v[i],u[i+1])
    (b,u,v),(B,U,VV)=sides
    for i in range(count):
        y=-d/2+i*dy;z=(i+1)*dz
        collision((0,y+dy/2,z/2),(w,dy,z))
        rect(0,y+.046,z+.002,w-.06,.055,'Ink' if i==0 or (i+1)%5==0 else 'Ash')
        for s in (-1,1):rect(s*(w/2-.1),y+dy*.57,z+.002,.068,dy-.14,'Amber')
        ctx.mesh.polygon([u[i],U[i],VV[i],v[i]],'Line')
        ctx.mesh.polygon([v[i],VV[i],U[i+1],u[i+1]],'Chalk')
        ctx.mesh.polygon([b[i+1],B[i+1],B[i],b[i]],'Line')
    ctx.mesh.polygon([u[-1],U[-1],B[-1],b[-1]],'Line')
    if w>1.75 and rise>=.7:
        for i in (-1,1):rect(i*(w/2-.3),d/2-dy*.5,rise+.003,.12,.12,'Amber')
def slope(key,w,d,h):
    angle=math.degrees(math.atan(h/d))
    add(key,'Ramps',(w,d,h),f'Rise {h:g} m over {d:g} m. {angle:.1f} degrees. Ascend along +Y in Blender.',slope_degrees=round(angle,5))
    pts=[(x,y,z) for x in (-w/2,w/2) for y,z in [(-d/2,0),(d/2,0),(d/2,h)]]
    ctx.shapes.append(dict(hull=pts))
    ids=[ctx.mesh.vertex(p) for p in pts]
    for face,col in [((0,2,1),'Cloud'),((3,4,5),'Cloud'),((0,1,4,3),'Shadow'),((1,2,5,4),'Line'),((0,3,5,2),'Chalk')]:
        ctx.mesh.polygon([ids[i] for i in face],col)
    def stripe(x,y,a,b,c,offs=.002):
        ctx.mesh.quad([(X,Y,(Y+d/2)*h/d+offs) for X,Y in [(x-a/2,y-b/2),(x+a/2,y-b/2),(x+a/2,y+b/2),(x-a/2,y+b/2)]],c)
    for i in range(1,int(d)):stripe(0,i-d/2,w-.031,.019,'Edge')
    for x in (-1,1):stripe(x*(w/2-.088),0,.086,d-.1,'Pool',.003)
    for i in range(1,int(w)):stripe(i-w/2,0,.015,d-.05,'Grid',.00165)
def obstacle(key,w,d,h,cat='Cover',desc=None):
    add(key,cat,(w,d,h),desc or f'{h:g} m high. Compare eye lines from either side.')
    ink='Midnight' if cat=='Walls' else 'Amber'
    block((0,0,h/2),(w,d,h),'Cloud',.018,True,[(.054,'Edge'),(.094,'Cloud'),(h-.13,ink),(h-.052,'Chalk')])
    if d>=1 and w>=1:grid(w,d,h,'Line')
    if h>=.6 and w>=1:
        for v in range(1,round(h*4)):
            z=v/4
            if z<h-.14:on_front(-w/2+.175,-d/2-.0015,z,.2 if v%4==0 else .092,.019,'Pen')
        if d>=.4 and w>1.1:
            for s in (-1,1):rect(s*(w/2-.15),0,h+.002,.05,d-.15,'Ash')
def gate(key,w,height,depth=.4,frame=3.6,kind='height',full=None):
    total=full or (max(height+.36,2.48) if depth<1 else height+.26)
    panel=(frame-w)/2
    add(key,'Passages',(frame,depth,total),f'{w:g} m clear width, {height:g} m clear height. Centred opening.',clear_width=w,clear_height=height)
    for s in (-1,1):
        x=(w+panel)/2*s
        block((x,0,height/2),(panel,depth,height),'Cloud',.012,True,[(.08,'Edge'),(.17,'Cloud'),(height-.165,'Denim'),(height-.08,'Cloud')])
        on_front((w/2+.048)*s,-depth/2-.002,height*.5,.049,height-.08,'Pool' if kind=='width' else 'Amber')
    block((0,0,(height+total)/2),(frame,depth,total-height),'Chalk',.013,True,[(.052,'Midnight'),(.11,'Chalk')])
    label=('W ' if kind=='width' else 'H ')+format(w if kind=='width' else height,'.2f')
    write(label,0,-depth/2-.003,height+(total-height)*.53,min(.227,(total-height)*.5),'Ink')
    if depth>1:grid(frame,depth,total)
def solidwall(key,w,d,h):
    add(key,'Walls',(w,d,h),'Straight barrier with a dark registration line.')
    block((0,0,h/2),(w,d,h),'Chalk',.012,True,[(.064,'Ash'),(.114,'Cloud'),(h-.17,'Denim'),(h-.09,'Cloud')])
def distance(key,w,d,h,style='rise'):
    add(key,'Platforms',(w,d,h),f'Climb or step onto a {h:g} m platform.')
    block((0,0,h/2),(w,d,h),'Cloud',.012,True,[(h*.12,'Ash'),(h*.28,'Line'),(h*.61,'Cloud'),(h-.066,'Chalk')])
    if min(w,d)>=1:grid(w,d,h,'Edge')
    ticks(w,d,h)
    if h>=.25:
        write(format(h,'.2f'),0,-d*.5-.002,h*.51,min(.2,h*.4),'Denim')
        rect(0,-d*.5+.054,h+.002,w-.14,.055,'Amber')

def marker(key,wide=2,finish=False):
    label='FINISH' if finish else 'START'
    ink='Pool' if finish else 'Amber'
    add(key,'Signals',(wide,.8,.009),label+' paint. No collider. Place on a walkable face.','paint')
    for i in range(int(wide*4)):
        for j in range(2):
            rect((i+.5)*.25-wide/2,.16+j*.13,.006,.25,.13,'Ink' if (i+j)%2==0 else 'Milk')
    rect(0,.041,.006,wide,.086,ink)
    rect(0,-.214,.006,1.8,.389,'Board')
    write(label,0,-.214,.009,.226,'Milk','flat')
def post(key,h,w,cat='Cover',col='Amber'):
    add(key,cat,(w,w,h),'Vertical marker with 0.25 m ticks. Solid.')
    block((0,0,h/2),(w,w,h),'Chalk',.016,True,[(.085,'Edge'),(.163,'Chalk'),(h-.45,col),(h-.07,'Ink')])
    for i in range(1,int(h*4)):
        z=i*.25
        if z<h-.44:on_front(.0,-w/2-.002,z,w*(.75 if i%4==0 else .32),.016,'Ink')
def ring(key,r,h):
    add(key,'Cover',(2*r,2*r,h),'Circular cover. The convex support follows the outer column.')
    ctx.mesh.loft([(0,0,0,r-.025,r-.025,'Ink'),(.022,0,0,r,r,'Ash'),(.085,0,0,r,r,'Cloud'),
                 (h-.15,0,0,r,r,'Amber'),(h-.061,0,0,r,r,'Chalk'),(h-.023,0,0,r,r,'Chalk'),(h,0,0,r-.022,r-.022,'Chalk')],24,pow=1.)
    ctx.shapes.append(dict(hull=[(r*cos(tau*i/24),r*sin(tau*i/24),z) for z in (0,h) for i in range(24)]))
def catalog():
    LIB.clear()
    for w,d in [(1,1),(2,2),(3,3),(4,4),(4,1),(4,3.5),(4,5),(4,6),(4,8),(6,6),(6,8),(8,8),(10,4),(10,6),(2,4),(2,8),(8,4)]:
        platform(('Deck-%g-%g'%(w,d)).replace('.','p'),w,d)
    for w in (.45,.75,1,1.5,2,3):platform('Bridge-'+str(round(w*100)),w,4,h=.18,group='Bridges',note=f'{w:g} m beam. Pivot at deck height.')
    for i in range(1,5):
        h=i*.5+.5
        stair(f'Rise-{i*5+5:02}',3,6,h,10)
        slope(f'Fall-{int(100*h)}',3,6,h)
        platform('Table-'+str(int(h*100)),3,4,h,h,'Platforms','Cap between a step flight and slope. Base reference is street height.')
    stair('Stair-Short',3,4,1,5)
    stair('Stair-Long',2,4,2,10)
    stair('Stair-Tight',1.5,3,1.8,10)
    stair('Stair-Wide',4,3,1,6)
    for w,d,h in [(3,4,1),(2,4,2),(2,3,2),(2,2,2),(4,4,.5),(1,2,1)]:
        slope('Ramp-'+str(int(w*100))+'-'+str(int(d*100))+'-'+str(int(h*100)),w,d,h)
    for h in (.1,.15,.2,.25,.3,.4,.5,.6,.8,1,1.2,1.5,2):
        distance(f'Step-{round(100*h):03}',2,2,h)
    for h in (.6,.9,1.1,1.4,1.65,2.1):obstacle('Cover-'+str(int(h*100)),2,.5,h)
    for w in (.5,1,2,3,4,6,8):solidwall('Wall-'+str(int(w*100)),w,.25,3)
    for i in (1,2):obstacle('Cube-'+str(i),i,i,i)
    for i,r in enumerate([.5,.75,1.]):ring('Drum-'+str(int(r*200)),r,[1.,1.35,2.4][i])
    for w in (.55,.65,.75,.9,1.2):gate('Width-'+str(int(w*100)),w,2.25,kind='width',full=2.67)
    for h in (1.3,1.45,1.65,1.85,2.1):gate('Height-'+str(round(h*100)),2.8,h)
    for i in (1.45,1.65,2.15):gate('Tunnel-'+str(round(100*i)),2.4,i,4)
    for key,h,w,col in [('Bollard',1.0,.3,'Amber'),('Start-post',2,.36,'Amber'),('Flag-post',2.6,.36,'Pool'),('Gauge',3,.52,'Amber')]:
        post(key,h,w,'Signals',col)
    for k in ('Jump','Bypass'):
        add('Arrow-'+k,'Signals',(1.06,.69,.006),'Route marker. Place on a walkable face.','paint')
        arrow(0,.105,.006,'Amber' if k=='Jump' else 'Azure')
    marker('Start',4);marker('Finish',4,True)
    for i in (1.5,2.,2.5,3.,3.5,4.):
        key='Gap-'+str(round(i*100))
        add(key,'Signals',(1.88,.55,.009),f'{i:g} m gap stencil. No collider.','paint')
        rect(0,0,.006,1.88,.55,'Ink');write(f'{i:.1f} M',0,0,.009,.34,'Chalk','flat')
    for key,col in [('Lip','Amber'),('Return','Pool')]:
        add(key,'Signals',(3,.175,.006),'Edge stripe and take-off intervals. No collider.','paint')
        rect(0,.03,.006,3,.102,col)
        for i in range(13):rect((i-6)*.234,-.055,.006,.105 if i%4==2 else .03,.058,'Ink')
    features()
    return LIB
def features():
    for key,d in [('Bridge-Tip',.5),('Bridge-Join',1),('Bridge-Half',2)]:
        platform(key,3,d,.18,group='Bridges',note='Length adjustment for the three-metre lane. Pivot on top.')
    for key,height in [('Rail',1.05),('Curb',.25)]:
        add(key,'Edges',(4,.125,height),'Four-metre edge guard with a continuous collision volume.')
        collision((0,0,height/2),(4,.125,height))
        if height>.5:
            for x in (-1.92,-.96,0,.96,1.92):
                block((x,0,.488),(.082,.082,.976),'Denim',.008,False)
            block((0,0,.58),(4,.06,.06),'Pen',.006,False)
            block((0,0,1.01),(4,.125,.08),'Chalk',.009,False)
        else:block((0,0,height/2),(4,.125,height),'Cloud',.008,False,[(.107,'Ink'),(.192,'Chalk')])
    for key,h in [('Elbow',2.75),('Blind',1.1)]:
        add(key,'Edges',(2.,2.,h),'Right-angle corner. Pivot at the centre of the 2 m footprint.')
        block((0,.875,h/2),(2,.25,h),'Cloud',.013,True,[(h-.14,'Midnight'),(h-.064,'Chalk')])
        block((-.875,-.125,h/2),(.25,1.75,h),'Cloud',.013,True,[(h-.14,'Midnight'),(h-.064,'Chalk')])
    add('Window','Passages',(4,.4,3),'2.4 m wide sightline from 1.1 m to 2.2 m.')
    block((0,0,.55),(4,.4,1.1),'Cloud',.011,True,[(.97,'Amber'),(1.035,'Cloud')])
    for s in (-1,1):block((1.6*s,0,1.65),(.8,.4,1.1),'Cloud',.011)
    block((0,0,2.6),(4,.4,.8),'Chalk')
    add('Slit','Passages',(4,.25,3),'Narrow sightline between full height blockers. The slit itself has a blocker.')
    for s in (-1,1):block((1.09*s,0,1.15),(1.82,.25,2.3),'Chalk',.012)
    block((0,0,.365),(.36,.25,.73),'Denim',.012)
    block((0,0,2.65),(4,.25,.7),'Denim',.012)
    add('Podium','Cover',(3,2,1.5),'Three successive half-metre jumps with flush edges.')
    for i in range(3):
        h=.5*(i+1)
        block((i-1,0,h/2),(1,2,h),'Cloud',.012,True,[(h-.1,'Amber'),(h-.06,'Cloud')])
        rect(i-1,0,h+.002,.038,1.9,'Edge')
    add('Split-bay','Passages',(6,.5,2.8),'Two 2.25 m openings divided by a pier.')
    for x in (-2.75,0,2.75):block((x,0,1.2),(.5,.5,2.4),'Chalk',.014,True,[(.17,'Amber'),(.29,'Cloud')])
    block((0,0,2.6),(6,.5,.4),'Cloud')
    for x in (-1.375,1.375):write('2.25',x,-.252,2.6,.2,'Ink')
    add('Lintel','Passages',(4,1.,.3),'Four-metre overhead beam. Position its bottom at the required headroom.')
    block((0,0,.15),(4,1.,.30),'Denim',.012,True,[(.04,'Amber'),(.105,'Denim')])
    add('Corner-cut','Edges',(2.,2.,3.),'Diagonal bevel for testing corner cameras. Solid triangle.')
    pts=[(x,y,z) for z in (0,3) for x,y in [(-1,-1),(1,1),(-1,1)]]
    ctx.shapes.append(dict(hull=pts))
    ctx.mesh.solid([pts[:3],pts[3:]],'Cloud',smooth=False)
    add('Bridge-pier','Edges',(3,.5,.82),'A 0.82 m support under a raised 0.18 m bridge.')
    block((0,0,.41),(3,.5,.82),'Cloud',.018,True,[(.3,'Edge'),(.67,'Cloud')])
    for key,h in [('Meter',2.),('Height-pole',2.5)]:
        add(key,'Signals',(.6,.4,h),'Height reference with 10 cm ticks and contrasting half metres.')
        block((0,0,.045),(.6,.4,.09),'Ink')
        block((0,0,(h+.09)/2),(.36,.16,h-.09),'Chalk',.009,True,[(h-.34,'Amber'),(h-.15,'Chalk')])
        for i in range(1,int(h*10)):
            if i*.1<=h-.36:on_front(-.04,-.082,i*.1,.23 if i%5==0 else .105,.014,'Denim')
        write('2.0' if h==2 else '2.5',0,-.083,h-.16,.114,'Ink')
def materialize():
    for key,item in LIB.items():
        me=item.mesh
        # Only axis-ordered closed forms and explicitly front-faced paint layers are generated.
        ob=me.object(key,fix=False)
        ob['Family']=item.info['group']
        ob['Pivot']=item.info['origin']
        ob['Purpose']=item.info['note']
        ob.data.calc_loop_triangles()
        item.info['triangles']=len(ob.data.loop_triangles)
        item.info['vertices']=len(ob.data.vertices)
        item.obj=ob
        ob.asset_mark();ob.asset_data.description=item.info['note']
        for t in ('First Play',item.info['group']):ob.asset_data.tags.new(t)
def size_sheet():
    sizes=[obj.info for obj in LIB.values()]
    dump(K/'Data'/'Modules.json',sizes)
    with (K/'Data'/'Modules.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['ID','Family','Width (m)','Depth (m)','Height (m)','Origin','Collision primitives','Triangles','Use'])
        for el in sizes:
            w.writerow([el['key'],el['group'],*el['size'],el['origin'],len(el['collision']),el['triangles'],el['note']])
def export_parts():
    for key,a in LIB.items():
        export_glb(G/'Assets'/'Parts'/(key+'.glb'),[a.obj])
        export_fbx(K/'FBX'/'Parts'/(key+'.fbx'),[a.obj])
def sheet():
    groupnames=list(dict.fromkeys(v.info['group'] for v in LIB.values()))
    y=0
    groups={}
    for group in groupnames:
        ls=[a for a in LIB.values() if a.info['group']==group]
        coll=collection(group)
        x=0;d=max(a.info['size'][1] for a in ls)
        for a in ls:
            w=a.info['size'][0]
            if x+w>45 and x>0:x=0;y+=d+1.
            ob=a.obj
            for old in tuple(ob.users_collection):old.objects.unlink(ob)
            coll.objects.link(ob)
            ob.location=(x+w/2,y+d/2,.25 if a.info['origin']=='top' else 0.)
            x+=w+.92
        y+=d+2.
        groups[group]=len(ls)
    print('Families',groups,flush=True)
    studio((22,y/2,0),max(49,y)*1.12,(.15,-.58,1.5))
    sc=bpy.context.scene;sc.render.resolution_x=1600;sc.render.resolution_y=1600
    save(B/'Parts.blend',None,max(55,y*.98),(22,y/2,0),(.0,-.5,1.5))
    export_glb(K/'GLB'/'Parts.glb',[a.obj for a in LIB.values()])
    export_fbx(K/'FBX'/'Parts.fbx',[a.obj for a in LIB.values()])
    dump(W/'parts-summary.json',dict(total=len(LIB),groups=groups,triangles=sum(a.info['triangles'] for a in LIB.values())))
if __name__=='__main__':
    reset('First Play • Parts')
    catalog();materialize();size_sheet()
    if '--sheet' not in sys.argv:export_parts()
    sheet()

