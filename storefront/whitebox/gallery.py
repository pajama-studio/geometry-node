from views import *
def crisp(name='Midday',power=3.2):
    sc=bpy.context.scene
    sc.view_settings.exposure=-1.035
    for ob in sc.objects:
        if ob.type=='LIGHT':ob.data.energy*=.22
    sun=bpy.data.lights.new(name,'SUN')
    sun.energy=power;sun.angle=.18
    cast=bpy.data.objects.new(name,sun)
    sc.collection.objects.link(cast)
    cast.rotation_euler=(-V((-1.2,-.7,1.68))).to_track_quat('-Z','Y').to_euler()
def group():
    reset()
    light((0,0,1.),4.8,(.27,-1,.19),1.6,ground=0.)
    for i,(name,take,t) in enumerate([('Pip','Crouch',.53),('Pace','Run',.04),('Rook','Signal',.41)]):
        pos=(-1.35+1.35*i,0,0)
        load_actor(name,take,t,pos,(-22,-38,35)[i])
    shoot('04-Three-runners',1800,1125,((0,0,1.14),4.69,(.16,-1,.16),10.2,0))
def test_poses():
    reset()
    light((0,0,1),5.35,(.1,-1,.1),1.55)
    art_floor(0,'Grid');crisp()
    for i,actor in enumerate(['Pip','Pace','Rook']):
        x=(i-1)*1.78
        load_actor(actor,'Ready',0,(x-.25,0,0))
        part('Height-pole',(x+.39,.04,0),0)
    shoot('05-Scale',1750,1030,((0,0,1.23),5.62,(0,-1,.046),36.,0))
def skindraw(joints,fac=1.):
    gl=Mesh()
    for name,(a,b) in joints.items():
        if name.endswith('4') or name.endswith('_End'):continue
        col='Ink'
        thick=.005 if 'Hand' in name and name[-1].isdigit() else .017 if name.endswith(('Foot','Hand','ToeBase')) else .02
        thick=min((b-a).length*.22,thick*fac)
        gl.cylinder(a,b,thick*.78,col,n=12)
        gl.ellipsoid(a,(thick*1.5,)*3,col,n=12,l=7)
        if name.endswith('3') or name.endswith('ToeBase'):gl.ellipsoid(b,(thick*.84,)*3,col,n=12,l=7)
    for s in ('Left','Right'):
        for f in ('Index','Pinky','Middle','Ring','Thumb'):
            gl.cylinder(joints[s+'Hand'][0],joints[s+'Hand'+f+'1'][0],.0025,'Ink',n=10)
    for n,a,b in [('Shoulder','Spine2','Shoulder'),('UpLeg','Hips','UpLeg')]:
        for s in ['Left','Right']:
            p=joints[a][0 if a=='Hips' else 1]
            q=joints[s+b][0]
            gl.cylinder(p,q,.012,'Ash',n=12)
    return gl.object('Bone guide')
def rig_layout():
    reset()
    light((0,0,1.15),4.3,(.18,-1,.31),1.57)
    art_floor(0,'Plane')
    load_actor('Pace','Run',.05,(-.69,0,0),-31)
    m,j=load_actor('Pace','Run',.05,(.74,.003,0),-31)
    m.hide_render=True
    skindraw(j)
    shoot('06-Joints',1740,1180,((.05,0,.81),3.34,(.23,-1,.20),7.7,0))
def close_hands():
    reset()
    light((0,0,1),4.8,(.18,-1,.15),1.27)
    art_floor(0,'Plane')
    obj,b=load_actor('Pace','Signal',.53,(0,0,0),-9)
    wrist=b['LeftHand'][0]
    d=(b['LeftHandMiddle1'][0]-wrist).normalized()
    right=(b['LeftHandPinky1'][0]-b['LeftHandIndex1'][0]).normalized()
    lens=d.cross(right).normalized()
    if '--palm' in sys.argv:lens=-lens
    lateral=(-lens).to_track_quat('-Z','Y')@V((1,0,0))
    m,j=load_actor('Pace','Signal',.53,lateral*.235,-9)
    m.hide_render=True
    skindraw(j)
    a=b['LeftHand'][0].lerp(b['LeftHandIndex3'][0],.39)
    shoot('07-Finger-chains',1560,1092,(a+lateral*.1175+V((0,0,-.015)),.51,lens,2.35,0))
def room():
    reset()
    light((0,0,.7),12,(.38,-1,.66),4.)
    art_floor(0,'Measure');crisp()
    part('Height-130',(-4,0,0));part('Height-145',(0,0,0));part('Height-165',(4,0,0))
    for i,name in enumerate(['Pip','Pace','Rook']):
        load_actor(name,'Sneak',.19,(-4+4*i,-.42,0),10)
    shoot('08-Headroom',2000,905,((0,0,1.13),12.8,(.13,-1,.17),20.,0))
def meet():
    reset()
    light((0,0,1),5,(.34,-1,.15),1.7,ground=0)
    for i,(name,phase,heading) in enumerate([('Pip',.54,0),('Pace',.61,81),('Rook',.545,176)]):
        load_actor(name,'Crouch',phase,((i-1)*1.2,0,0),heading)
    shoot('09-Low-stance',1750,1010,((0,0,.78),3.74,(.08,-1,.13),8.,0))
def modules():
    reset()
    light((0,0,.6),15,(.48,-1,.78),5.)
    art_floor(-.27,'Measure');crisp()
    for key,x,y,h in [('Fall-200',-6.,3.8,0),('Meter',-3.7,5.4,0),('Window',-1.1,5,0),('Height-165',3.82,5,0),('Height-pole',6.4,5,0),('Stair-Wide',-1.4,2.4,0),('Wall-200',2.28,2.38,0),('Cover-110',5.2,2.39,0),('Cube-1',5.5,.63,0),('Drum-150',3.37,.41,0),('Step-080',.99,-.44,0),('Step-040',-1.61,-.44,0),('Rail',-5.16,-.17,0),('Deck-4-4',-5.16,-3.23,0),('Arrow-Jump',-5.16,-2.9,0),('Deck-4-4',-.51,-3.98,0),('Finish',-.51,-4.07,0),('Deck-4-4',4.68,-3.95,0),('Gap-250',4.68,-4.07,0),('Lip',4.68,-2.1,0)]:
        part(key,(x,y,h if key.startswith(('Deck','Finish','Gap-','Lip','Arrow')) else -.27))
    shoot('10-Parts',1800,1360,((0,0,.6),19.1,(.32,-1,.98),34,0))
def overviews():
    for i,row in enumerate(plans()):
        if arg('--course','') and row['key']!=arg('--course'):continue
        load_kit(row['key'])
        x,y,z,span=row['overview']
        vec=(.43,-.72,1.22)
        light((x,y,z),span*1.065,vec,span*.52,power=.96)
        sc=bpy.context.scene
        sc.view_settings.exposure=-.9
        for ob in sc.objects:
            if ob.type=='LIGHT':
                ob.data.energy*=.27
        sun=bpy.data.lights.new('Afternoon','SUN')
        sun.energy=3.2;sun.angle=.13
        cast=bpy.data.objects.new('Afternoon',sun)
        sc.collection.objects.link(cast)
        cast.rotation_euler=(-V((-1.,.33,1.26))).to_track_quat('-Z','Y').to_euler()
        shoot(str(i+11)+'-'+row['key'][3:],1536,1440,((x,y,z),span*1.07,vec,span*1.8,0),12)
if __name__=='__main__':
    for section in [group,test_poses,rig_layout,close_hands,room,meet,modules,overviews]:
        if arg('--section','all') not in ('all',section.__name__):continue
        section()

