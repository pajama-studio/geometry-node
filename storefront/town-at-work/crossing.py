"""Duck Crossing. A short scene along the towpath."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from timeline import *
from town_at_work import cast
from rhythm import curve,ease
from math import atan2
from library import presentation

PALETTE.update(Paving='DAC6A7',Verge='C2B18E',Lobelia='7992BF',Foam='BAE0CF',Cove='679D97',Edge='447973',BoatBlue='315A5A',
               Shell='F8E7BE',DuckDown='FFCC58',Primrose='FFDF81',Sunlit='FFF6D2',DuckEgg='EDE3BE',Wing='C38848',PollenAir='E9B05A',
               Grass='7B9353',DuckEye='301F1A',OrangeFeet='ED7A30',Cinnamon='6C503F',Quill='79573E',Mallard='32715A')
def piece(group,title,b,root=None):
    meshes=b.pack(title)
    assert len(meshes)==1
    obj=put(group,title,next(iter(meshes.values())))
    obj.parent=root
    return obj
def pivot(group,name,parent=None):
    o=put(group,name,None)
    o.parent=parent
    o.empty_display_type='CIRCLE';o.empty_display_size=.029
    return o
def key(o,f,loc,angles=None,scale=None):
    o.location=loc;o.keyframe_insert(data_path='location',frame=f)
    if angles is not None:o.rotation_euler=angles;o.keyframe_insert(data_path='rotation_euler',frame=f)
    if scale is not None:o.scale=scale;o.keyframe_insert(data_path='scale',frame=f)
def nest(n):
    name=['Bracken','Pip','Dot','Button'][n]
    adult=n==0
    m='DuckEgg' if adult else ('DuckDown','Primrose','DuckDown')[n-1]
    light='Sunlit' if adult else 'Primrose'
    w='Cinnamon' if adult else 'PollenAir'
    size=[1.,.545,.502,.469][n]
    g=col('51.%d | '%(n+1)+name)
    hub=pivot(g,name+' | Path')
    hub.scale=(size,)*3
    b=Builder()
    # A rounded breast and a lifted, pointed rump. The silhouette narrows toward the tail.
    with b.at(ry=pi/2):
        b.loft(m,[[(x+rx*u,ry*v,z)for u,v in ring(24)]for z,x,rx,ry in [
          (-.261,-.096,.008,.019),(-.239,-.076,.029,.047),(-.183,-.03,.061,.078),(-.127,-.011,.086,.103),
          (-.036,.002,.106,.121),(.035,.003,.106,.123),(.103,-.004,.093,.108),(.151,-.012,.071,.08),
          (.178,-.021,.042,.049),(.186,-.022,.012,.02)]],True)
    for side in (-1,1):
        with b.at(-.034,side*.087,.016,az=.095*side,ry=.192):
            b.oval(w,0,0,0,.16,.046,.067,20,12)
            b.oval('Quill' if adult else m,-.045,side*.012,.008,.11,.035,.056,18,10)
            if adult:
                with b.at(-.078,.024*side,-.005,ry=.12):
                    b.oval('Mallard',0,0,0,.058,.019,.027,14,8)
                    b.oval('Shell',.048,.002*side,0,.008,.019,.024,10,8)
    b.oval(m,.11,0,.081,.087,.084,.118 if adult else .088,22,12)
    if adult:
        b.oval('Cinnamon',.11,0,.098,.087,.086,.106,20,9)
        b.oval('Shell',.118,0,.143,.083,.082,.033,20,9)
    body=piece(g,name+' | Feathers',b,hub)
    b=Builder()
    headmat='Mallard' if adult else m
    b.oval(headmat,0,0,0,.098 if adult else .117,.093 if adult else .104,.105 if adult else .114,24,16)
    for s in (-1,1):
        x=.047 if adult else .055
        y=(.079 if adult else .089)*s
        b.oval('DuckEye',x,y,.008,.012,.011,.014,14,9)
        b.oval('Cream',x+.006,y+s*.008,.014,.0032,.0033,.0031,8,6)
        if not adult:b.oval('Peach',x-.006,y+s*.001,-.02,.018,.008,.009,12,6)
    start=.084 if adult else .097
    b.oval('Clay',start+.026,0,-.046,.061,.047,.013,16,9)
    b.oval('Gold' if adult else 'OrangeFeet',start+.026,0,-.034,.068,.05,.02,20,10)
    for s in (-1,1):
        b.oval('Cinnamon',start+.035,.023*s,-.018,.0065,.0038,.003,8,6)
    if not adult:
        for i in range(2):
            with b.at(-.022-.02*i,0,.105-i*.009,ry=-.74):b.oval(m,0,0,0,.011,.012,.03-.004*i,10,6)
    head=piece(g,name+' | Look',b,body)
    feet=[]
    for s in (-1,1):
        b=Builder()
        b.slab('OrangeFeet',[(-.023,-.002),(.015,-.026),(.079,-.042),(.064,-.015),(.096,0),(.064,.015),(.079,.042),(.015,.026)],0,.012)
        for a in (-.41,0,.41):
            with b.at(0,0,.01,az=a):b.oval('OrangeFeet',.038,0,0,.052,.011,.01,10,6)
        b.oval('OrangeFeet',0,0,.016,.021,.019,.014,10,8)
        label=name+' | '+('Near' if s==-1 else 'Far')
        foot=piece(g,label+' foot',b,hub)
        b=Builder();b.turn('OrangeFeet',0,0,[(0,.0125),(.18,.015)],10,True)
        leg=piece(g,label+' leg',b,hub)
        feet.append((foot,leg))
    return (hub,body,head,feet,size)

DURATION=192
def waddle(group,n):
    hub,body,head,feet,size=group
    speed=.0396
    start=-3.275-[0,.527,.891,1.285][n]
    cycle=[11,7,7,6][n]
    az=[0,-.006,.011,.003][n]
    y0=[-.976,-.842,-1.118,-.82][n]
    for f in range(1,DURATION+1):
        frame=f-1
        u=(frame/cycle+.173*n)%1.
        swing=sin(TAU*u)
        x=start+frame*speed
        y=y0+(x+2)*az
        key(hub,f,(x,y,.00008),(0,0,az))
        high=.189+.014*(.5+.5*cos(TAU*2*u))
        key(body,f,(0,.015*swing,high),(.11*swing,.069*cos(TAU*2*u),-.064*swing))
        look=curve(frame,37+n*12,53+n*13,62+n*12,89+n*12)
        h=.208 if not n else .157
        key(head,f,(.144+.009*cos(TAU*2*u+.3),0,h-.018*look),(-.104*swing,-.09+sin(TAU*2*u+.9)*.09-.22*look,.64*look-.12))
        for j,(foot,leg) in enumerate(feet):
            step=(u+j*.5)%1.
            swingtime=(step-.5)*2
            dx=speed*cycle/size
            shift=.026+dx*(.25-step+(ease(swingtime) if step>=.5 else 0))
            z=.04*sin(pi*swingtime)**2 if step>.5 else 0
            v=(1 if j else -1)*.056
            key(foot,f,(shift,v,z),(0,0,.152*(j*2-1)))
            goal=Vector((shift,v,z+.013))
            upper=Vector((.006,v+.016*swing,high))
            vec=upper-goal
            key(leg,f,goal,vec.to_track_quat('Z','Y').to_euler(),(1,1,vec.length/.18))
    for obj in [hub,body,head,*[x for pair in feet for x in pair]]:
        linear(obj)
    return hub

def towpath():
    g=col('60 | On the towpath')
    b=Builder()
    # A cut section of the wharf. All walkers are on the same plane.
    b.box('Paving',0,-.31,-.102,10.40,2.225,.204,-.017)
    b.box('BoatBlue',0,-.587,-.288,10.422,2.804,.168,-.026)
    b.box('Cove',0,-1.711,-.168,10.40,.548,.073,-.013)
    for i in range(26):
        x=(i-12.5)*.4
        b.box(['Verge','Stone','Stone','Verge','Paving'][i%5],x,-1.414,-.096,.397,.176,.218,-.012)
        b.box('Verge',x,.69,-.012,.397,.222,.07,-.009)
    for x,y,t in [(-1.82,-1.633,.312),(-1.5,-1.816,.172),(-1.236,-1.627,.124),(.386,-1.831,.328),(.852,-1.667,.118),(1.754,-1.876,.214),(1.982,-1.843,.077)]:
        b.oval('Foam',x,y,-.131,t,.016,.005,16,5)
    piece(g,'Water and stone',b)
    for i,(x,y,sz) in enumerate([(-2.214,.509,1.),(2.219,.438,.792),(-2.32,-1.621,.578),(2.32,-1.773,.453),(-4.162,.453,.821),(3.63,.368,.66)]):
        b=Builder()
        with b.at(x,y,0 if y>0 else -.135):
            b.oval('Grass',0,0,0,.266*sz,.172*sz,.045*sz,18,8)
            for j in range(26):
                a=j*2.399;rad=.22*sz*(j/26)**.54
                u,v=cos(a)*rad,sin(a)*rad*.632
                height=(.093+.253*(1-j/27)+.056*sin(j*.72))*sz
                blade(b,('Grass','Basil','Thyme','Sprig')[j%4],(u,v,.012*sz),(u*1.34+sin(j*.74)*.118*sz,v*1.42,height),.043*sz,a+.73)
                if j in (1,9,5,16,24,7):
                    tip=(u*1.24,v*1.573,height+.038*sz)
                    b.rod('Leaf',(u,v,0),tip,.006*sz)
                    with b.at(*tip,rx=1-.16*(j%3),az=a*.098):
                        blossom(b,0,0,0,(.037+.012*sin(j))*sz,'Ivory' if j%4 else 'Pollen')
        piece(g,'Bankside asters %d'%(i+1),b)

def watch(c,i,start):
    # A shared stimulus. Each actor also keeps the private beat of their solo.
    c=replace(c,eyes=[(15,9,9),(31,-8,-29),(23,-7,-11),(20,9,19)][i])
    samples=[]
    center=start+peak(c)
    for f in sorted({*range(1,DURATION,3),*{k+start for k in keys(c)},DURATION}):
        if f>DURATION:continue
        a,v=cue_at(c,f-start)
        yaw,dip,tilt,wind=v
        t=f-center
        see=curve(t,-34,-15,9,34)
        follow=curve(t,1,29,46,62)
        rest=sin(f*.078+i*1.21)
        yaw+=-17*curve(t,-34,-15,-8,4)+27*follow+2.7*rest
        dip+=see*5+(19 if i!=2 else 13)*follow+1.89*cos(.112*f+.35*i)
        tilt+=sin(f*.173+i*1.419)*1.9
        samples.append((f,(a,(yaw,dip,tilt,wind+rest*4))))
    return samples,c
def offbeat(r,frame,values):
    # The surveyor drops the open hand to a loose wait, raises it to stop,
    # and holds it just long enough for the last bird to pass.
    k=r['tw_number']
    f=frame
    action=values[0]
    bones=r.pose.bones
    sway=sin(f*.084+k)
    if k==38:
        waiting=1-curve(f,83,121,147,185)
        rot(bones['UpperArm.L'],euler3((12*action[4]+24*waiting,-18*action[4]-3*waiting,18*action[4]+3*waiting)))
        local(bones['Forearm.L'],-19*action[4]-41*waiting,0,0)
        local(bones['Hand.L'],2*waiting,22*action[4]+25*waiting+6*sway,0)
    if k==21:
        idle=1-curve(f,37,78,110,138)
        local(bones['Forearm.R'],-27*action[4]-37*idle+2*sway,0,0)
        local(bones['Hand.R'],0,-23*action[4]+6*sway,0)
    if k==1:
        lower=curve(f,81,112,162,192)
        local(bones['Forearm.L'],-3*action[4]-36*lower+3*sway,0,0)
        local(bones['Hand.L'],0,31*action[4]+8*sway,0)
    # The grouped carrier keeps a nearly level service surface at rest.
    if k==11:
        b=bones['Carry'];b.location+=b.bone.matrix_local.to_3x3().inverted()@Vector((.007*sway,0,.009*cos(f*.111)))

def create():
    clean()
    fps(DURATION)
    rset=[]
    ctx.scene.name='Duck Crossing'
    for i,(n,x,y,az,delay) in enumerate([(1,-1.63,.07,12,0),(11,-.554,-.094,6,31),(21,.515,.007,-7,41),(38,1.567,.028,-9,84)]):
        c=cards[n]
        p=entries[n-1]
        r=person(p,col(p.code),rigged=True)
        for label in ('face','hair','wardrobe','trousers','tool_id'):r['tw_'+label]=n
        r['tw_fit']=p.fit;r['tw_main_hand']=p.hand;r['tw_version']='1.0.0'
        r.location=(x,y,0);r.rotation_euler.z=radians(az)
        rset.append(r)
        samples,v=watch(c,i,delay)
        key_motion(r,v,samples,DURATION,'Duck Crossing',offbeat)
        print('Actor',n,flush=True)
    for i in range(4):waddle(nest(i),i)
    towpath()
    studio((0,-.396,.856),(.36,-8.91,2.835),5.482,-.374,'LakePaper',2048,1152,6.38)
    presentation(rset)
    manual('Duck Crossing','A parade along the water. Press Space to play the eight-second scene.\nThe four human rigs are independent. The birds are keyed objects.\nUse the Teams folder for the same actors in the neutral work pose.\n\n')
    for f,t in [(1,'On the towpath'),(43,'Leave a beat'),(68,'Save the crust'),(94,'The bent stem'),(130,'After you'),(178,'Last in line')]:
        ctx.scene.timeline_markers.new(t,frame=f)
    ctx.scene.frame_set(85)
    ctx.scene.render.filepath='//Render/Duck-Crossing-'
    ctx.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(KIT/'Duck-Crossing.blend'),compress=True)

def record(args):
    if 'open' in args:bpy.ops.wm.open_mainfile(filepath=str(KIT/'Duck-Crossing.blend'))
    else:create()
    scene=ctx.scene
    if 'film' in args:
        frames=WORK/'towpath'
        frames.mkdir(parents=True,exist_ok=True)
        scene.render.use_persistent_data=True
        for i in range(int(os.getenv('FIRST','1')),int(os.getenv('LAST','192'))+1,int(os.getenv('STRIDE','1'))):
            scene.frame_set(i)
            render('Take-%03d'%i,int(os.getenv('SAMPLES','12')),frames,int(os.getenv('WIDTH','1280')),int(os.getenv('HEIGHT','720')))
    elif 'test' in args:
        for i in [8,49,72,94,134,168]:
            scene.frame_set(i)
            for r in ctx.scene.objects:
                if r.type!='ARMATURE':continue
                row=monitor(r,entries[r['tw_number']-1])
                if row['contacts'] or row['folds'] or row['loose'] or max(row['ik'].values())>.12 or abs(row['sole'])>.14:
                    print('FLAG',r.name,i,str(row)[:410],flush=True)
            render('Tow-%03d'%i,6,WORK/'proof',1008,567)
if __name__=='__main__':record(sys.argv[sys.argv.index('--')+1:])

