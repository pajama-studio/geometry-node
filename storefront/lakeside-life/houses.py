"""Architectural grammar. Full-depth glazed openings, projection-aware mitres and shaped roofs."""
from registry import *
from math import floor,tan,atan,hypot
PALETTE.update(
    Aqueduct='27756D',PewterGreen='4F7772',Peacock='20515A',InkBlue='244454',
    Canal='43767D',Beryl='73ACA0',Fennel='9FAA78',OliveLeaf='627C54',DeepFir='154636',
    BurntUmber='7E4029',Russet='AC513B',KilnBrick='BC6444',Crimson='AD352A',Rubine='993E38',
    Dune='E1BB86',Cornice='F1DBAD',BathStone='E4CCA6',Portland='D4BDA0',Whitewash='FAE8C6',
    Claret='752637',Port='863940',Bonnet='D8906B',Dust='A4937D',River='569C9B',
    Pool='79BCB7',MintTile='BCD3BF',Pearl='F6EBD5',Sky='ACCFC9',DeepStone='685E51',
    Cedar='A56A41',Walnut='5B3728',Polish='78422C',WaxOak='CB8048',Larch='D39A5C',
    LeafGold='EDBC61',Tarnish='AB7D3D',Bell='996634',GlassBlue='589E96',Clinker='C98C56',
    Bone='EFE4C9',Zinc='70868A',Steam='ABB4AD',Aubergine='493748',Pitch='33414A',
    PetrolBlue='305C68',Seal='42626D',Night='34434E',Shore='C6ACA0',CreamRoof='EDD3A1',
    Maple='D18C57',Lavender='9683A1',CloudBlue='ACC1C5',Mallow='DAAAA7',Aqua='A2CEBE',
    Umber='754737',BlushClay='CE7757',RedClay='B96448',CopperPan='B76C41',Cumin='DDA446')
F=.548
I=.774
Z=.128
Win=namedtuple('Win','x width sill spring arch panes kind')
def win(x,w=1.43,sill=.929,head=2.847,arch=.0,n=2):
    return Win(x,w,sill,head,arch,n,'window')
def door(x,w=1.335,head=2.55,arch=.0,shut=False):
    return Win(x,w,Z,head,arch,2,'shut' if shut else 'door')
def gap(x,w=1.91,head=2.69,arch=0):
    return Win(x,w,Z,head,arch,2,'passage')
def sides(w,d):
    return ((0,0,0,w),(w,0,pi/2,d),(w,d,pi,w),(0,d,-pi/2,d))
def even(start,stop,n):
    return [start+(stop-start)*j/(n-1) for j in range(n)] if n>1 else [(start+stop)/2]

def masonry_panel(b,x0,x1,z0,z1,wall,texture,face=F,inside=I):
    if x1-x0<1e-5 or z1-z0<1e-5:return
    b.block(wall,x0,x1,face,inside,z0,z1)
    if texture in ('brick','clinker','stone'):
        stone=texture=='stone'
        h=.343 if stone else .175
        course=int(round(z0/h))
        colors={'brick':('KilnBrick','Russet','KilnBrick','Brick','Russet','RedBrick'),
                'clinker':('Port','Paprika','Wine','Port','Oxblood','Wine'),
                'stone':('BathStone','Portland','Cornice','BathStone','BathStone')}[texture]
        y=.018 if stone else .016
        while z0<z1-.04:
            end=min(z1,z0+h)
            if z1-end<.069:end=z1
            stride=.71 if stone else .423
            shift=.46*(course%2)
            n=max(1,round((x1-x0)/stride))
            vals=[x0]+[x0+(x1-x0)*(j-shift)/n for j in range(1,n)]+[x1]
            for i,(a,c) in enumerate(zip(vals,vals[1:])):
                if c-a<.024:continue
                m=colors[(i*3+course*11+i//3)%len(colors)]
                b.block(m,a+.005,c-.005,face-y,face+.003,z0+.005,end-.005,.003)
            z0=end
            course+=1
    elif texture=='board':
        n=max(1,round((z1-z0)/.185))
        for j in range(n):
            a=z0+(z1-z0)*j/n
            b.block(wall,x0,x1,face-.016,face+.005,a+.005,z0+(z1-z0)*(j+1)/n,.003)

def opening(b,slot,frame,trim,wash='Gypsum'):
    if slot.kind=='bay':return bay_window(b,slot,frame,trim)
    x,w,s,t,h,n,kind=slot
    left,right=x-w/2,x+w/2
    isdoor=kind!='window'
    with b.section('Woodwork'):
        for side,u in ((-1,left),(1,right)):
            b.box(frame,u,.657,(s+t)*.5,.116,.266,t-s+.005,.006)
            b.box(trim,u+side*.065,F-.042,(s+t)*.5,.117,.127,t-s+.009,.007)
            b.box(trim,u+side*.064,F-.063,t-.047,.177,.164,.117,-.009)
            if isdoor:
                b.box('Portland',u+side*.084,F-.012,s+.121,.162,.251,.256,.012)
        if h>.001:
            fanlight(b,x,t,w/2+.021,h,.577,frame,6 if w>1.4 else 4)
            arch(b,trim,x,t,w/2+.133,h+.133,.138,F-.112,.183,24)
            b.profile(wash,[(x-.068,t+h-.021),(x+.068,t+h-.021),(x+.114,t+h+.181),
               (x-.114,t+h+.181)],F-.149,F+.06)
        else:
            b.box(trim,x,F-.054,t+.061,w+.311,.214,.132,-.012)
            b.box(frame,x,.649,t-.013,w+.104,.242,.107,.009)
        if isdoor:
            # Flush threshold meets the floor, then one exposed stone tread at grade.
            b.block('Portland',left-.1,right+.1,.148,F+.012,.0,.071,-.009)
            b.block('BathStone',left-.096,right+.096,.321,I+.012,.067,s+.004,-.008)
            b.box('Brass',x,.365,s+.001,w+.11,.044,.016,.003)
        else:
            b.box(trim,x,F-.026,s-.008,w+.345,.38,.118,-.011)
            b.box(frame,x,.643,s+.037,w-.037,.17,.096,.006)
            bar=t-min(.545,(t-s)*.32)
            b.box(frame,x,.612,bar,w-.031,.128,.064,.004)
            b.box(wash,x,.54,bar,w-.034,.025,.019)
            for j in range(1,n):
                q=left+w*j/n
                b.box(frame,q,.61,(s+t)/2,.057,.105,t-s+.003,.004)
                if n==2:b.box(wash,q,.551,(s+t)/2,.016,.026,t-s-.012)
            if t-s>2.1:
                b.box(frame,x,.613,s+.781,w-.032,.1,.046,.004)
            if w>1.8:
                for j in range(n):
                    b.box(frame,left+w*(j+.5)/n,.615,(bar+t)*.5,.026,.085,t-bar)
    if not isdoor:
        with b.section('Glass'):
            b.block('Pane',left+.021,right-.021,.623,.648,s+.041,t-.029)
        return
    if kind=='passage':return
    with b.section('Doors'):
        # The open leaf swings into the room on its left jamb.
        count=2 if w>1.65 else 1
        for j in range(count):
            width=(w-.112)/count-.008
            tl=t-s-.082
            opens=kind=='door'
            u=(left+.068 if not j else right-.068)
            a=(pi/2 if not j else -pi/2) if opens else 0
            for level in (.308,tl-.302):
                b.turn('Bronze',u,.671,[(s+level-.071,.026),(s+level+.071,.026)],8)
            with b.at(u,.671,s+.009,a):
                with b.at((.5 if j==0 else -.5)*width,0,0):
                    b.box(frame,0,0,tl*.191,width,.086,tl*.382,.01)
                    for side in (-1,1):
                        b.box(frame,side*(width*.5-.051),0,tl*.5,.102,.089,tl,.007)
                        b.box(trim,0,.044*side,tl*.194,width-.211,.031,tl*.259,.013)
                        b.box(frame,0,.061*side,tl*.194,width-.285,.018,tl*.219,.008)
                    b.box(frame,0,0,tl-.077,width,.102,.154,.008)
                    b.box(frame,0,0,tl*.75,width,.075,.051)
                    b.box(frame,0,0,tl*.651,.044,.075,tl*.596)
                    b.box('Clear',0,0,(tl*.382+tl-.121)*.5,width-.162,.031,tl*.618-.121)
                    handle=(width*.5-.102)*(1 if not j else -1)
                    b.rod('Brass',(handle,-.101,.972),(handle,.101,.972),.022,8)
                    for s1 in (-1,1):b.oval('Brass',handle,.1*s1,.972,.046,.041,.046,8,5)

def wall_run(b,length,windows,height,wall,texture,frame,trim,floor=Z):
    x=F
    for slot in sorted(windows):
        cx,w,s,t,a,n,kind=slot
        left=cx-w/2
        right=cx+w/2
        assert left>=x+.155 and right<length-F-.155,(length,x,slot)
        assert t+a<=height-.204,(slot,height)
        masonry_panel(b,x,left,floor,height,wall,texture)
        masonry_panel(b,left,right,floor,s,wall,texture)
        masonry_panel(b,left,right,t+a,height,wall,texture)
        if a:
            q=[(cx+w*.5*cos(pi*j/24),t+a*sin(pi*j/24)) for j in range(25)]
            for i,j,k in ((0,12,right),(12,24,left)):
                b.profile(wall,q[i:j+1]+[(k,t+a)],F,I)
        opening(b,slot,frame,trim)
        x=right
    masonry_panel(b,x,length-F,floor,height,wall,texture)
    with b.section('Cornices'):
        for z,lip,th,c in [(height-.21535,.067,.11,frame),(height-.103,.103,.106,trim),(height-.01,.159,.08,trim)]:
            pts=[(F-lip,F-lip),(length-F+lip,F-lip),(length-I-.016,I+.016),(I+.016,I+.016)]
            b.slab(c,pts,z-th/2,z+th/2)
        if texture in ('brick','stone','clinker'):
            n=round((height-floor-.236)/.313)
            for i in range(n):
                step=(height-floor-.236)/n
                dx=.282 if i%2==0 else .174
                b.block(trim,F-.058,F+dx,F-.058,F+(.174 if i%2==0 else .282),floor+i*step+.003,floor+(i+1)*step-.003,.009)
        elif texture=='timber':
            for x in [F]+[(l.x+l.width*.5+.191+r.x-r.width*.5-.191)*.5 for l,r in zip(windows,windows[1:])]:
                b.box(frame,x,F-.043,(height+floor)*.5,.137,.127,height-floor+.006,.004)
            last=F
            for cut in [s for s in sorted(windows) if s.sill<.449]:
                b.block(frame,last,cut.x-cut.width/2,F-.109,F+.015,.324,.441,.004)
                last=cut.x+cut.width/2
            b.block(frame,last,length-F,F-.109,F+.015,.324,.441,.004)
        elif texture=='board':
            b.box(trim,F,F,(height+floor)*.5,.148,.148,height-floor+.006,.006)

def foundation(b,w,d,mode='wood',level=Z):
    with b.section('Foundation'):
        b.block('DeepStone',F-.024,w-F+.024,F-.024,d-F+.024,0,level-.035,.013)
        b.block('Portland',F-.041,w-F+.041,F-.041,d-F+.041,level-.044,level,.01)
    with b.section('Floor'):
        x0=I-.029
        w0,d0=w-2*x0,d-2*x0
        if mode in ('wood','dark'):
            mats=('Ash','Larch','Birch','Maple','Larch','Ash') if mode=='wood' else ('Cedar','Clinker','WaxOak','Cedar','Maple')
            n=round(d0/.31)
            for i in range(n):
                x1=x0+w0*((i%3)*.135+.371)
                for j,(a,c) in enumerate(((x0,x1),(x1,x0+w0))):
                    b.block(mats[(i+3*j)%len(mats)],a+.001,c-.001,x0+d0*i/n+.001,x0+d0*(i+1)/n-.001,level-.024,level+.001)
        elif mode!='plain':
            n,m=round(w0/.492),round(d0/.492)
            for i in range(n):
                for j in range(m):
                    edge=i in (0,n-1) or j in (0,m-1)
                    mat=('Sage' if mode=='green' else 'Terrazzo') if edge else ('Bone' if (i+j)%2==0 else 'Cornice' if mode=='terra' else 'MintTile')
                    b.block(mat,x0+w0*i/n+.003,x0+w0*(i+1)/n-.003,x0+d0*j/m+.003,x0+d0*(j+1)/m-.003,level-.021,level+.001,.009)
PALETTE.update(Sage='6C8873',Terrazzo='B36647')
def shell(b,w,d,h,openings,style,deck='wood',lights=True):
    wall,texture,frame,trim=style
    assert len(openings)==4
    foundation(b,w,d,deck)
    with b.section('Walls'):
        for (x,y,a,length),slots in zip(sides(w,d),openings):
            with b.at(x,y,0,a):wall_run(b,length,slots,h,wall,texture,frame,trim)
    if lights:
        with b.section('Ceiling lights'):
            for x in even(w*.305,w*.695,2):
                hanging(b,x,d*.5,h+.025,.573)
                b.box('Walnut',x,d*.5,h-.012,.122,d-I*2+.18,.136,.005)

def cap(b,w,d,z,top,roof='Slate',seam='Ridge',over=.182,ridge=None):
    # Hipped weathering. The four skins, standing seams and corner flashings
    # all use the same two ridge points and true slope.
    l=over
    h=top-z
    a=ridge if ridge is not None else min((w-.44)*.46,(d-.44)*.5)
    r=w-a
    assert r>a+.05,(w,d,a)
    p0=(a,d/2,top)
    p1=(r,d/2,top)
    corners=[(l,l,z),(w-l,l,z),(w-l,d-l,z),(l,d-l,z)]
    with b.section('Roof'):
        # A flat underside meets the entire wall head.
        b.block(seam,l-.014,w-l+.014,l-.014,d-l+.014,z-.121,z+.008,.015)
        for i,(A,B,A1,B1) in enumerate([(corners[0],corners[1],p0,p1),(corners[1],corners[2],p1,p1),
                       (corners[2],corners[3],p1,p0),(corners[3],corners[0],p0,p0)]):
            pts=[A,B,B1]+([] if A1==B1 else [A1])
            b.loft(roof,[[(x,y,k+shift) for x,y,k in pts] for shift in (-.087,0.)])
            b.rod(seam,A,A1,.064,8)
            n=max(2,round((Vector(A)-Vector(B)).length/.542))
            for j in range(1,n):
                f=j/n
                e=Vector(A).lerp(Vector(B),f)
                if i%2==0:
                    end=Vector((e.x,d/2,top)) if a<e.x<r else Vector(A1 if (e.x<a)==(i==0) else B1)
                    if e.x<a or e.x>r:
                        near=Vector(A if f<.5 else B)
                        end=near.lerp(end,abs(e.x-near.x)/(a-l))
                else:
                    near=Vector(A if f<.5 else B)
                    end=near.lerp(Vector(A1),min(1.,2*min(f,1-f)))
                b.beam(seam,e,end,.032,.05,.002)
        b.rod(seam,p0,p1,.089,12)


def pyramid(b,x,y,z,w,d,h,base='CopperRoof',rib='Patina',top=.09,flare=0,finial=True):
    levels=[(w,d,z),(w*.831,d*.831,z+h*.114),(top,top,z+h)] if flare else [(w,d,z),(top,top,z+h)]
    b.box(rib,x,y,z-.03,w+.039,d+.039,.113,.008)
    b.loft(base,[[(x+u,y+v,k) for u,v in rect(p,q)] for p,q,k in levels])
    for i in range(4):
        path=[]
        for p,q,k in levels:
            u,v=rect(p,q)[i]
            path.append((x+u,y+v,k))
        b.pipe(rib,path,.039,7)
    if finial:spire(b,x,y,z+h-.029)

def gable(b,w,d,z,rise,wall,frame,roof='ClayTile',standing=False,over=.149,ends=True):
    peak=z+rise
    slope=rise/(w/2-over)
    with b.section('Roof'):
        for i in range(2):
            with b.at(w if i else 0,d if i else 0,0,pi*i):
                x0=over
                x1=w/2
                folded_roof(b,roof,frame,x0,x1,z,peak,over,d-over,.109,.553,frame,standing)
                if not standing:
                    count=max(1,round((x1-x0)/.37))
                    rows=max(1,round((d-2*over)/.534))
                    colors=('RedClay','Terracotta','RedClay','BlushClay','RedClay','ClayTile') if roof=='ClayTile' else (roof,'Shingle',roof,'Slate',roof,'Seal')
                    for j in range(count):
                        a=x0+j*(x1-x0)/count
                        c=x0+(j+1)*(x1-x0)/count
                        y=[over]+[over+(d-2*over)*(k-(.5 if j%2 else 0))/rows for k in range(1,rows)]+[d-over]
                        for l,(ya,yc) in enumerate(zip(y,y[1:])):
                            h=z+slope*(a-over);top=z+slope*(c-over)
                            b.profile(colors[(7*j+13*l+l//3)%len(colors)],[(a,h-.006),(c,top-.006),(c,top+.019),(a,h+.047)],ya+.003,yc-.003)
                b.box(frame,x0+.014,d/2,z-.081,.117,d-2*over+.026,.187,.007)
                if ends:
                    inset=F-.004
                    base=z-.128+.347*slope
                    b.profile(wall,[(inset,z-.384),(w-inset,z-.384),(w-inset,z-.111+(F-over)*slope),
                         (w/2,peak-.107),(inset,z-.111+(F-over)*slope)],F-.006,I-.007)
                    b.box(frame,w/2,F-.055,z-.132,w-2*F+.142,.16,.129,.008)
                    for side in (-1,1):
                        b.beam(frame,(w/2,F-.045,peak-.137),(w/2+(w/2-F+.07)*side,F-.045,base),.138,.106)
        ridgecap(b,frame,w/2,peak+.019,over-.036,d-over+.036,slope,.133)

def lamp_on_wall(b,x,z,tone='Iron'):
    b.box(tone,x,F-.012,z+.117,.132,.095,.257,-.014)
    b.pipe(tone,[(x,F,z+.163),(x,F-.113,z+.226),(x,F-.233,z+.214),(x,F-.245,z+.115)],.024,7)
    b.turn(tone,x,F-.245,[(z+.056,.14),(z+.098,.13),(z+.152,.038)],8)
    b.turn('Lamp',x,F-.245,[(z-.178,.081),(z+.065,.109)],8)
    b.turn(tone,x,F-.245,[(z-.218,.066),(z-.189,.103),(z-.166,.102)],8)
    for dx,dy in ring(4):
        b.rod(tone,(x+.084*dx,F-.245+.084*dy,z-.196),(x+.113*dx,F-.245+.113*dy,z+.081),.011,5)
def drain(b,x,h,tone='Zinc'):
    b.pipe(tone,[(x,.239,.086),(x,.406,.211),(x,.406,h-.334),(x,.245,h-.167),(x,.245,h+.01)],.067,9)
    for z in [.438,h*.586,h-.462]:
        b.box('Iron',x,.498,z,.165,.158,.043,.006)
        b.band(tone,x,.406,z,.081,.018,10)
def glass_marquee(b,x,width,z,front=.135,end=.58,poles=(),frame='Beam'):
    b.box(frame,x,front,z,width,.081,.117,.006)
    b.box(frame,x,end,z+.163,width,.112,.122,.006)
    n=round(width/.5)
    for i in range(n):
        a=x-width*.5+width*i/n
        panel(b,'Pane',a+width/(2*n),width/n-.012,front,end,z+.044,z+.213,.035)
    for i in range(n+1):
        c=x-width*.5+width*i/n
        b.beam(frame,(c,front,z),(c,end,z+.169),.054,.089)
    for x1 in poles:
        b.rod(frame,(x1,front,z-.021),(x1,end,z+.471),.022,8)
        b.rod('Brass',(x1,front,z-.023),(x1,end,z-.287),.021,7)
def sash_sign(b,word,x,width,z,frame='Claret',ink='Linen',edge='Brass',face=.389,h=.434):
    b.box(frame,x,.5*(face+F),z,width-.157,F-face+.047,h*.706,.015)
    placard(b,word,x,face,z,width,h,frame,ink,edge,.573)


def flashing(b,xc,yc,sx,sy,height,mat='Copper'):
    # The stepped skirt is cut to the actual roof planes at each crossing.
    for a in range(4):
        u,v=rect(sx-.012,sy-.012)[a]
        m,n=rect(sx-.012,sy-.012)[(a+1)%4]
        du,dv=((0,-1),(1,0),(0,1),(-1,0))[a]
        rows=[]
        count=max(4,round(max(abs(m-u),abs(v-n))/.135))
        for j in range(count+1):
            t=j/count
            x0,y0=xc+u*(1-t)+m*t,yc+v*(1-t)+n*t
            x1,y1=x0+(x0-xc)*.421/(sx-.012),y0+(y0-yc)*.421/(sy-.012)
            z0,z1=height(x0,y0),height(x1,y1)
            rows.append([(x0,y0,z0-.037),(x1,y1,z1-.026),(x1,y1,z1+.071),(x0,y0,z0+.179)])
        b.loft(mat,rows)

def plane_wall(b,colour,paths,z,d,glaze=False):
    for (x,y),(x1,y1) in zip(paths,paths[1:]):
        b.beam(colour,(x,y,z),(x1,y1,z),d)

def bay(x,w=2.81,sill=.603,head=2.849,n=4):
    return Win(x,w,sill,head,0,n,'bay')
def bay_window(b,slot,frame,trim):
    x,w,s,t,h,n,kind=slot
    l=x-w/2;r=x+w/2
    path=[(l,F+.101),(l,F-.082),(l+.296,.113),(r-.296,.113),(r,F-.082),(r,F+.101)]
    with b.section('Woodwork'):
        for z,th,mat in [(s-.061,.13,frame),(s+.012,.056,trim),(t-.042,.14,frame),(t+.039,.075,trim)]:
            inside=I+(.017 if mat==trim else .009)
            edge=.014 if mat==trim else .008
            outline=[(u+(-edge if u==l else edge if u==r else 0),v-(.008 if mat==trim and v<F else 0.)) for u,v in path]
            b.slab(mat,outline+[(r+edge,inside),(l-edge,inside)],z-th*.5,z+th*.5)
        for u in (l,r):
            b.box(frame,u,.602,(s+t)/2,.109,.328,t-s,.007)
        for u,v in path[1:-1]:
            b.box(frame,u,v,(s+t)/2,.087,.081,t-s,.007)
        for (a,c),(d,e),number in zip(path[1:-2],path[2:-1],[1,n,1]):
            delta=atan2(e-c,d-a)
            length=hypot(e-c,d-a)
            with b.at(a,c,0,delta):
                with b.section('Glass'):
                    b.box('Clear',length*.5,0,(s+t)/2,length-.036,.029,t-s-.029)
                b.box(frame,length*.5,0,t-.457,length,.076,.053,.006)
                for j in range(number):
                    u=length*(j+.5)/number
                    b.beam(trim,(u-length/number*.5,-.019,t-.26),(u,-.019,t-.055),.021,.023)
                    b.beam(trim,(u+length/number*.5,-.019,t-.26),(u,-.019,t-.055),.021,.023)
                    b.beam(trim,(u-length/number*.5,-.019,t-.26),(u,-.019,t-.451),.021,.023)
                    b.beam(trim,(u+length/number*.5,-.019,t-.26),(u,-.019,t-.451),.021,.023)
                    if j:b.box(frame,u,0,(s+t)/2,.057,.069,t-s,.006)
        for u in [l+.254,x,r-.254]:
            b.box(trim,u,.427,s-.132,.099,.299,.126,-.01)
            b.beam(frame,(u,.195,s-.086),(u,.538,s-.329),.081,.101)
def chimney(b,x,y,base,width,depth,height,wall='RedBrick',top='Portland',pots=2):
    z=base+height
    b.box(wall,x,y,base+height/2,width,depth,height,.012)
    b.box(top,x,y,z-.197,width+.073,depth+.062,.092,.009)
    b.box(top,x,y,z-.041,width+.115,depth+.093,.114,-.011)
    for i in range(pots):
        u=x+(i+.5-pots/2)*width/pots
        r=min(width/pots*.388,depth*.373)
        b.turn('RedClay',u,y,[(z,r),(z+.183,r*.843),(z+.232,r*1.056),(z+.304,r*1.044)],10)
        b.turn('Soot',u,y,[(z+.293,r*.71),(z+.309,r*.72)],10)
def angle_letters(b,w,d,z,frame='Polish',fill='Plaster',ridge=2.01,n=8,step=.005):
    for x,y,a,l in sides(w,d)[::2]:
        with b.at(x,y,0,a):
            for j in range(n+1):
                dx=(w/2-F+.1)/(n+.5)
                top=z+ridge*(1-j/(n+.317))
                for i in (-1,1) if j else (1,):
                    u=w/2+i*j*dx
                    b.box(fill,u,.448,(top+z-.205)/2,dx,.274,top-z+.205)
                    b.box(frame,u,.448,top,dx+.081,.346,.091,.014)
