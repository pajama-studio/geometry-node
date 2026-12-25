import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from architecture import *
from mathutils import Euler
ROAD='Road-3x6'
JUNCTION='Crossroads-6x6'
WALK='Pavement-3x3'
TURN='Kerb-corner-3x3'
COURT='Yard-3x3'
TREE='Linden'
LAMP='Gaslight'
SEAT='Bench'
FOUNTAIN='Fountain'
CRATE='Orchard-crates'
TUB='Flower-trough'
POST='Mooring-post'
CART='Handcart'
LINE='Wash-line'
JULES='Jules'
NELL='Nell'
SURFACES=[ROAD,JUNCTION,WALK,TURN,COURT]
STREET=[TREE,LAMP,SEAT,FOUNTAIN,CRATE,TUB,POST,CART,LINE]
ALL=HOUSES+SURFACES+STREET+[JULES,NELL]

class District(Maker):
    def ground(self,index):
        self.group='Surface'
        w=6 if index==JUNCTION else 3
        d=6 if index in (ROAD,JUNCTION) else 3
        asphalt=index in (ROAD,JUNCTION)
        h=-.132 if asphalt else 0
        # The paving bed stops behind the outer face of each kerb.
        inset=.055 if index in (TURN,WALK) else 0
        a=.055 if index==TURN else 0
        self.box('Tar' if asphalt else 'Damp',(w+a)/2,(d+inset)/2,(h-.02-.345)/2,w-a,d-inset,h-.02+.345)
        if asphalt:
            self.box('Cobbles',w/2,d/2,h-.038,w,d,.077)
            for j in range(2):
                y=.235 if not j else 5.765
                if index==ROAD:
                    for k in range(6):
                        self.box('Grit' if k%3 else 'Worn',.25+k*.5,y,h-.01,.489,.456,.035)
                    self.box('Tar',w/2,y+(.246 if j==0 else -.246),h+.003,w,.044,.009)
            if index==JUNCTION:
                self.turn("Soot",3,3,[(h-.022,.402),(h+.008,.398)],24)
                self.turn("Grit",3,3,[(h+.006,.323),(h+.012,.324)],24)
                for u in (-.192,-.096,0,.096,.192):
                    self.box("Soot",3+u,3,h+.013,.033,.424-.55*abs(u),.006)
                for j in range(4):
                    self.transform(3,3,0,j*pi/2)
                    for i in range(9):
                        self.box('Base',.516*(i-4),-2.39,h-.01,.276,.643,.037)
                    self.box('Grit',-2.677,-2.677,h-.01,.589,.589,.038)
                    for i in range(-2,3):
                        self.box("Tar",-2.677+.085*i,-2.677,h+.012,.042,.413,.008)
                self.local=Matrix.Identity(4)
            else:
                for i in range(6):
                    for y in (.716,5.284):
                        self.box('Damp',.251+i*.5,y,h-.009,.484,.344,.031)
            self.emit('Rolled roadway',.005)
            return
        c=.246 if index in (WALK,TURN) else 0
        u=c if index==TURN else 0
        if c:
            # Continuous stone bed below the joint cuts, inset 1 mm at the road.
            self.box('Base',w/2,.1235,-.096,w,.245,.14)
            if u:self.box('Base',.1235,1.623,-.096,.245,2.754,.14)
            for i in range(4):
                self.box('Kerb',.375+i*.75,c/2,-.086,.749,c,.182)
                if u:
                    self.box("Kerb",u/2,u+(3-u)*(i+.5)/4,-.086,u,(3-u)/4-.001,.182)
        for j in range(5):
            cuts=[u]+[u+(3-u)/4*(i+(.331 if j%2 else 0)) for i in range(1,4)]+[3]
            for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
                m=('Walk','Stone path','Walk','Kerb','Stone path','Walk','Pale paving')[(i+j*3)%7]
                self.box(m,(a+b)/2,c+(3-c)*(j+.5)/5,-.039,b-a-.008,(3-c)/5-.008,.078)
        self.emit("Cut flags",.007)

    def tree(self):
        self.group='Tree'
        self.turn('Base',0,0,[(-.009,.355),(.17,.367),(.208,.352)],16,False)
        self.turn('Soil',0,0,[(.192,.329),(.216,.33)],18)
        self.tube("Trunk",[(0,0,.183),(.09,-.04,.537),(.069,-.025,1.46),(-.024,.01,2.032),
                           (.047,.077,2.86),(.116,.19,3.811)],[.186,.122,.117,.112,.083,.034],11)
        for j in range(8):
            a=j*2.4
            self.tube('Trunk',[(.094,0,.424),(.19*cos(a),.19*sin(a),.24),(.313*cos(a),.313*sin(a),.212)],[.086,.056,.023],7)
        self.emit('Trunk')
        self.group='Crown'
        for j in range(13):
            a=j*2.4
            height=3.147+.118*j+.24*cos(j*3.7)
            r=.839+.21*sin(j*3.183) if j<9 else .426
            x,y=r*cos(a),r*sin(a)
            self.tube("Trunk",[(.013,.015,1.589+.12*j),(.414*x,.474*y,height-.946),
                         (.746*x,.741*y,height-.492),(x,y,height)],[.078,.057,.042,.019],8)
            shade=('Myrtle','Fern','Apple','Fern','Myrtle','Fern','Apple')[j%7]
            self.oval(shade,(x,y,height),(.521,.523,.53),7)
            for i in range(9):
                t=i*2.4+a
                dz=.51*sin(i*2.39)
                u,v=x+.517*cos(t),y+.523*sin(t)
                m='Sunleaf' if dz>.271 and j>=7 else shade if dz>0 else 'Fern'
                self.oval(m,(u,v,height+dz),(.241,.222,.235),6)
                # Distinct fan-shaped sprays on branches, with a lighter sun-facing edge.
                for k in range(23):
                    phi=2.39996*k+a
                    vz=(k+.5)/11.5-1
                    radial=sqrt(1-vz*vz)
                    normal=Vector((radial*cos(phi),radial*sin(phi),vz))
                    tang=Vector((-sin(phi),cos(phi),0))
                    up=tang.cross(normal)
                    p=Vector((u,v,height+dz))+.187*normal
                    for f in (-1,0,1):
                        length=.176+.041*sin(k*3+f+j)
                        mid=normal*length*.61+tang*.075*f
                        tip=p+normal*length+tang*.115*f+Vector((0,0,.035))
                        shade2='Sunleaf' if vz>.65 and j>4 else (
                            ('Apple' if (i+j)%3 else 'Fern') if vz>.1 else ('Myrtle' if j<6 else 'Fern'))
                        self.mesh(shade2,[p,p+mid+up*.074,tip,p+mid-up*.074,p+mid+Vector((0,0,.026))],
                               [(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
        for p in self.v:
            p.x*=.813
            p.y*=.813
        self.emit("Leaves")

    def lamp(self):
        self.turn("Recess",0,0,[(0,.188),(.066,.197),(.117,.139),(.489,.094),(.591,.113),
                (.701,.069),(2.43,.041),(2.539,.099),(2.62,.196)],12)
        self.turn('Gold',0,0,[(.446,.103),(.486,.108)],12)
        self.turn('Flame',0,0,[(2.62,.163),(3.07,.229)],6,False)
        self.turn('Frame',0,0,[(3.07,.286),(3.114,.29),(3.32,.057)],6,False)
        self.bead("Bronze",0,0,3.36,.047,.089)
        for j in range(6):
            a=j*pi/3
            self.rod('Soot',(.166*cos(a),.166*sin(a),2.593),(.239*cos(a),.239*sin(a),3.079),.015)
        self.emit("Lantern")
    def bench_seat(self):
        for x in (-.673,.673):
            self.tube("Frame",[(x,-.273,0),(x,-.18,.436),(x,.189,.436),(x,.221,.0)],.046)
            self.rod("Frame",(x,.171,.185),(x,.297,1.054),.036)
            self.rod("Frame",(x,.191,.542),(x,.259,1.019),.025,8)
            self.tube("Frame",[(x,-.138,.428),(x,-.192,.669),(x,.245,.669)],.024)
        for i in range(4):
            self.box("Oak",0,-.194+i*.122,.489,1.763,.109,.057)
            self.box("Pear",0,.164+i*.018,.614+i*.121,1.763,.05,.103)
        self.emit('Bench',.009)
    def fountain(self):
        # Two courses of radially cut pavers with flush inlaid compass points.
        self.turn('Damp',0,0,[(-.053,2.88),(.004,2.88)],40,False)
        for j in range(2):
            a,b=1.703+j*.59,2.282+j*.59
            for i in range(40):
                t0=(i+j*.5)*TAU/40+.002
                t1=t0+TAU/40-.004
                self.slab(("Kerb","Oat","Base","Oat")[i%4] if j==0 else ("Slate","Walk")[i%2],
                        [(r*cos(t),r*sin(t)) for t,r in ((t0,a),(t0,b),(t1,b),(t1,a))],-.016,.018)
        for i in range(8):
            t=pi*i/4
            self.slab('Bronze',[(r*cos(t+u),r*sin(t+u)) for r,u in
                     ((1.807,0),(2.302,-.083),(2.778,0),(2.302,.083))],.017,.023)
        self.turn('Sand',0,0,[(0,1.77),(.128,1.832),(.174,1.646),(.544,1.627),(.581,1.716),(.692,1.724),
                     (.733,1.651),(.731,1.499),(.463,1.489)],24,False)
        self.turn('Pond',0,0,[(.461,1.512),(.612,1.511)],48)
        self.turn('Oat',0,0,[(.516,.487),(.74,.45),(.91,.234),(1.194,.203),(1.28,.489),
                       (1.534,.807),(1.597,.791),(1.592,.707),(1.407,.413)],32)
        self.turn('Basin',0,0,[(1.439,.368),(1.562,.721)],36)
        self.turn('Verdigris',0,0,[(1.502,.232),(1.68,.19),(1.934,.077),(1.978,.133)],20)
        self.bead('Gold',0,0,2.065,.147)
        for i in range(6):
            t=TAU*i/6
            self.tube('Basin',[((.724+.434*u)*cos(t),(.724+.434*u)*sin(t),1.59+.101*u-1.101*u*u)
                          for u in (j/10 for j in range(11))],.027,7)
            for radius in (.104,.172):
                # Use one shared section at the seam of a continuous ripple.
                ring=[(1.154*cos(t)+(radius+.013*cos(k*TAU/6))*cos(j*TAU/24),
                       1.154*sin(t)+(radius+.013*cos(k*TAU/6))*sin(j*TAU/24),
                       .614+.013*sin(k*TAU/6)) for j in range(24) for k in range(6)]
                self.mesh("Basin",ring,[(6*j+k,6*((j+1)%24)+k,6*((j+1)%24)+(k+1)%6,
                                     6*j+(k+1)%6) for j in range(24) for k in range(6)],True)
        self.emit('Basin')
    def crate(self):
        for x,z in ((-.352,0),(.352,0),(-.289,.4373)):
            self.box("Walnut",x,0,z+.05895,.659,.497,.118)
            for s in (-1,1):
                for h in (.123,.25,.374):
                    self.box('Oak',x,s*.238,z+h,.667,.044,.103)
                    self.box('Pear',x+s*.312,0,z+h,.041,.449,.104)
                for a in (-1,1):self.box('Ash',x+s*.294,a*.193,z+.227,.052,.055,.421)
            # A slatted tray keeps only the visible fruit layer. Pack less
            # in the lower crate to leave clearance for the box on top.
            tray=z+(.279 if x<0 and not z else .331)
            for n in (-1,0,1):
                self.box('Teak',x,.137*n,tray-.015,.595,.133,.03)
            for j in range(8):
                self.bead('Rust' if j%3 else 'Apple',x-.204+(j%4)*.136,-.078+j//4*.15,tray+.0653,.064,.066,9)
        self.emit('Apples',.004)
    def handcart(self):
        for y in (-.506,.506):
            self.arc('Walnut',0,y,.419,.326,.422,.081,0,TAU,24)
            self.arc('Soot',0,y,.419,.401,.43,.084,0,TAU,24)
            for j in range(10):
                a=j*pi/5
                self.rod('Oak',(0,y,.419),(.36*cos(a),y,.419+.36*sin(a)),.023,6)
            self.rod('Bronze',(0,y-.096,.419),(0,y+.096,.419),.079)
        self.rod('Soot',(0,-.584,.419),(0,.584,.419),.045)
        self.box('Walnut',0,0,.547,1.311,.867,.168)
        for s in (-1,1):
            for i in range(3):
                z=.636+i*.116
                self.box('Pear',0,s*.388,z,1.336,.057,.096)
                self.box('Oak',s*.639,0,z,.049,.746,.097)
            self.rod("Teak",(.328,s*.334,.576),(1.488,s*.334,.737),.043)
            self.box("Teak",.558,s*.328,.287,.078,.077,.569)
        for i in range(8):
            x=-.485+(i%4)*.312
            y=-.151+(i//4)*.304
            z=.902+.052*cos(i)
            self.turn(('Pot','Sea','Chalk','Rim')[i%4],x,y,[(.615,.083),(z-.094,.131),
                                (z,.132),(z+.012,.09),(z+.108,.068),(z+.134,.102)],16)
        self.emit("Delivery")
    def washing(self):
        for x in (-1.396,1.396):
            self.turn('Teak',x,0,[(0,.149),(.091,.148),(.182,.056),(2.576,.048)],10)
            self.bead('Bronze',x,0,2.618,.07,n=8)
        def cord(u):return 2.541-.229*(1-(u/1.396)**2)
        self.tube('Bronze',[(i*.14,0,cord(i*.14)) for i in range(-10,11)],.01)
        for i in range(4):
            x=-1.01+i*.673
            h=(.91,.608,1.048,.717)[i]
            m=('Sail','Sea','Stripe','Rust')[i]
            def sheet(u,v):
                return (x+u*.557+.067*v*v,.055*sin(11*u+i)*(.45+.55*v)+.211*v*v,cord(x+u*.557)-h*v)
            self.loft(m,[[sheet(j/12-.5,l/7) for j in range(13)] for l in range(8)],False,False,True)
            for t in (-.399,.399):
                p=sheet(t,0)
                self.box('Ash',p[0],.0,p[2]-.018,.043,.076,.121)
            self.tube('Cord',[sheet(j/12-.5,.926) for j in range(13)],.012,6)
        self.emit("Linen")
    def extras(self,key):
        self.group='Prop'
        if key==TUB:
            self.box('Teak',0,.212,.278,1.54,.479,.553)
            self.transform(0,.427,0)
            self.flowers(0,.526,1.531,'Roses')
            self.emit('Geraniums',.009)
        elif key==POST:
            self.turn("Frame",0,0,[(0,.167),(.097,.154),(.158,.099),(.679,.079),(.717,.126),(.771,.126)],12)
            self.bead("Brass",0,0,.786,.106,.061)
            self.emit("Post")
        else:
            {CART:self.handcart,LINE:self.washing,TREE:self.tree,LAMP:self.lamp,SEAT:self.bench_seat,FOUNTAIN:self.fountain,CRATE:self.crate,
             JULES:self.artisan,NELL:self.visitor}[key]()
    def make(self):
        name=self.code
        if name==BOAT:self.boatworks()
        elif name in HOUSES:self.house(HOUSES.index(name))
        elif name in SURFACES:self.ground(name)
        else:self.extras(name)
        return self.finish()


def parts_library():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bank=palette()
    for i,name in enumerate(ALL):
        b=District(bank,name)
        ob=b.make()
        print("PART",name,len(ob.children),flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(D/'Library.blend'),compress=True)

def sidepos(index,x,y):
    return ((x,y),(27-y,x),(27-x,27-y),(y,27-x))[index]

def plan(side_b=False):
    records=[]
    def place(cat,part,x,y,z=0,rot=0):
        records.append((cat,part,(x,y,z),rot))
    corners,edges=([0,3,2,1],[(5,6),(4,7),(6,5),(7,4)]) if not side_b else (
                   [3,1,0,2],[(7,4),(6,5),(4,6),(5,7)])
    for i in range(4):
        def side(cat,part,x,y,a=0):
            u,v=sidepos(i,x,y)
            place(cat,part,u,v,0,i*90+a)
        side('Buildings',HOUSES[corners[i]],0,0)
        for j,key in enumerate(edges[i]):side('Buildings',HOUSES[key],6 if j==0 else 15,0)
        side('Pavements',TURN,-3,-3)
        for j in range(9):side('Pavements',WALK,3*j,-3)
        for j in range(11):side('Roads',ROAD,-3+3*j,-9)
        side('Roads',JUNCTION,-9,-9)
        for x in (6.475,15.616,22.551):side('Street furniture',LAMP,x,-2.475)
        for x in (-1.617,1.889,9.797,16.73,22.169):
            side('Street furniture',POST,x,-2.665)
        for x in (10.483,20.236):
            side('Trees',TREE,x,-2.185,15*i+x*21)
        side('Street furniture',SEAT,8.374,-2.364,180)
        side('Garden',TREE,8.852,8.052,37*i)
        side('Garden',SEAT,10.869,8.476,180)
        side('Garden',TUB,10.851,7.464,0)
        if i%2==0:side('Garden',CRATE,7.062,10.878,13)
        if i in (1,2):side('Garden',LINE,16.527,6.634,-2)
        if i==3:side('Garden',CART,15.981,8.611,-5)
        if corners[i]==0:
            side('People',JULES,3.16,-.216,-42)
            side('People',NELL,-.358,4.893,73)
        if corners[i]==3:side('Street furniture',CRATE,4.586,-.463,0)
    for i in range(9):
        for j in range(9):place('Ground',COURT,i*3,j*3)
    place('Garden',FOUNTAIN,13.5,13.5)
    return records

def load_scene(records):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    names=list(dict.fromkeys(part for cat,part,p,r in records))
    with bpy.data.libraries.load(str(D/'Library.blend'),link=False) as (src,dst):
        dst.collections=names
    src={col.name:col for col in dst.collections}
    scene=ctx.scene
    used=set()
    copies=[]
    cats={}
    for i,(cat,part,p,angle) in enumerate(records):
        if cat not in cats:
            cats[cat]=bpy.data.collections.new(cat)
            scene.collection.children.link(cats[cat])
        col=src[part]
        root=next(o for o in col.objects if o.get('part_code'))
        if part in used:
            bundle=bpy.data.collections.new(part)
            obj=root.copy()
            bundle.objects.link(obj)
            for child in list(col.objects):
                if child!=root:
                    c=child.copy()
                    c.parent=obj
                    bundle.objects.link(c)
        else:
            obj=root
            used.add(part)
            bundle=col
        cats[cat].children.link(bundle)
        obj.location=p
        obj.rotation_euler.z=radians(angle)
        obj['category']=cat
        obj['layout_id']=i
        copies.append(obj)
    ctx.view_layer.update()
    return copies

if __name__=='__main__':parts_library()

