"""Palm House. Riveted glass-and-iron nave with glazed lean-to aisles."""
from joinery import *
PALETTE.update(LeafGlass='ACDED0',RoofGlass='86CDBF',SteelFir='1A574C',GreenBeam='267561',Viridian='41856C',
    Fiddle='26754F',Jungle='21543C',Frond='54913D',YoungLeaf='83A94F',Sprout='9AB649',Limewash='B6BE97',
    Coir='82633D',ClayWall='AC6943',PotGold='BE7434',PoolWater='589D9B',PoolBlue='397676')
@garden('Palm-House','Building','A glazed arcade with a semi-elliptical nave, ridge ventilator and two lower side aisles.',(12,9),
        ((6.05,4.311,4.634,145),(2.801,5.577,2.549,67),(9.137,4.191,2.438,71)))
def palm_building(b):
    w=12;d=9
    z1=3.192;z2=4.361
    span=3.076;rise=2.697
    floor=.614;v=.617;end=d-v
    c=w*.5
    foundation(b,w,d,'green')
    frame='SteelFir';line='GreenBeam'
    def point_at(t,yy,dy=0):return (c+(span+dy)*cos(t),yy,z2+(rise+dy)*sin(t))
    with b.section('Walls'):
        for x,y,a,l in sides(w,d):
            with b.at(x,y,0,a):
                front=l==w
                intervals=([(.616,2.924),(2.924,4.961),(7.039,9.076),(9.076,11.384)] if front
                    else [(.616,3.218),(3.218,5.782),(5.782,8.384)])
                for lo,hi in intervals:
                    b.block('Portland',lo,hi,F,I,Z,floor-.046)
                    b.block('BathStone',lo-.043,hi+.043,F-.032,I+.038,floor-.098,floor+.019,.007)
                    b.box(frame,(lo+hi)/2,.617,floor,hi-lo,.147,.099,.006)
                    n=4 if front else 5
                    with b.section('Glass'):
                        b.box('LeafGlass',(lo+hi)/2,.617,(floor+z1)*.5,hi-lo-.024,.026,z1-floor-.028)
                    for j in range(1,n):
                        u=lo+j*(hi-lo)/n
                        b.box(line,u,.617,(floor+z1)*.5,.046,.066,z1-floor,.004)
                    for z in (1.393,2.517,z1-.015):b.box(frame,(lo+hi)*.5,.617,z,hi-lo,.096,.073 if z<3 else .133,.003)
                cols=sorted({u for pair in intervals for u in pair})
                for u in cols:
                    h=z2 if front and 2.91<u<9.09 else z1
                    b.box(frame,u,.617,(h+Z)/2,.128,.131,h-Z+.005,.006)
                    b.box(line,u,.617,h-.176,.173,.183,.213,.02)
                    b.box('LeafGold',u,.617,1.431,.16,.16,.052,.009)
                    b.box(frame,u,.617,.372,.226,.237,.52,.015)
                if front:
                    opening(b,door(6,2.078,2.629,.419,y>0),frame,'Viridian')
                    for lo,hi in [(c-span,4.961),(4.961,7.039),(7.039,c+span)]:
                        with b.section('Glass'):
                            b.box('LeafGlass',(lo+hi)*.5,.617,(z2+z1)*.5,hi-lo-.024,.026,z2-z1-.028)
                        for i in range(1,4):b.box(line,lo+(hi-lo)*i/4,.617,(z2+z1)*.5,.046,.063,z2-z1)
                        for k in (z1,z2):b.box(frame,(lo+hi)*.5,.617,k,hi-lo,.125,.142,.006)
                    for j in range(2):
                        with b.at(w if j else 0,1.234 if j else 0,0,pi*j):
                            x1=.616;x2=c-span
                            with b.section('Glass'):
                                b.profile('LeafGlass',[(x1+.014,z1+.01),(x2-.014,z1+.01),(x2-.014,z2-.037)],.604,.63)
                            for u in range(1,4):
                                b.box(line,x1+(x2-x1)*u/4,.617,z1+(z2-z1)*u/8,.048,.066,(z2-z1)*u/4)
                    sash_sign(b,'PALM HOUSE' if not y else 'GARDENS',6,2.496,3.684,'SteelFir','Bone','Brass',.417,.512)
                    for u in (4.943,7.057):
                        lamp_on_wall(b,u,2.519,frame)
                    for u in (1.017,10.983):drain(b,u,z1-.046,'GreenBeam')
    with b.section('Trusses'):
        for i in range(1,6):
            yy=v+(end-v)*i/6
            # The columns and knees stay on their footings while the horizontal
            # ties, glass vault, hangers and pendants lift away as one assembly.
            with b.section('Walls'):
                for x in (c-span,c+span):
                    b.turn(frame,x,yy,[(Z,.118),(.33,.118),(.62,.097),(.674,.063),(z2-.317,.057),(z2-.22,.1),(z2,.086)],9)
                    for s in (-1,1):
                        b.beam(frame,(x,yy,z2-.82),(x,yy+s*.526,z2-.093),.043,.062)
            b.rod(frame,(c-span,yy,z2),(c+span,yy,z2),.032,8)
            b.rod('Brass',(6,yy,z2-.082),(6,yy,z2+rise),.018,7)
            if i%2:hanging(b,6,yy,z2+.051,.622)
    with b.section('Roof'):
        for j in range(2):
            with b.at(w if j else 0,d if j else 0,0,j*pi):
                l=.34;r=c-span
                low=z1-(.616-l)*(z2-z1)/(r-.616)+.068
                high=z2+.068
                b.box(frame,l,d/2,low-.017,.112,d-.772,.137,.008)
                b.box(frame,r,d/2,z2,.143,d-.837,.141,.009)
                for i in range(13):
                    yy=v+(end-v)*i/12
                    b.beam(line,(l,yy,low),(r,yy,high),.061,.093)
                for j1 in range(3):
                    a0=l+(r-l)*j1/3;a1=l+(r-l)*(j1+1)/3
                    h=low+(high-low)*j1/3;hh=low+(high-low)*(j1+1)/3
                    b.profile('RoofGlass',[(a0,h-.023),(a1,hh-.023),(a1,hh),(a0,h)],v+.005,end-.005)
                    b.box(line,a0,d/2,h,.056,end-v,.066)
        m=20
        for i in range(13):
            yy=v+(end-v)*i/12
            t=.118 if not i%2 else .054
            arch(b,frame if not i%2 else line,c,z2,span+.056,rise+.056,t,yy-t*.51,t,m)
        for i in range(m):
            a=i*pi/m+(.002 if i==0 else 0);e=(i+1)*pi/m-(.002 if i==m-1 else 0)
            b.loft('RoofGlass',[[point_at(q,yy,u) for q,u in [(a,.0),(e,.0),(e,-.024),(a,-.024)]] for yy in (v+.008,end-.008)])
            if i%2==0:b.rod(line,point_at(a,v),point_at(a,end),.037,8)
        for yy in (v,end):
            with b.at(0,yy,0):
                b.profile('LeafGlass',[(c+span*cos(j*pi/m),z2+.011+(rise-.011)*sin(j*pi/m)) for j in range(m+1)],-.013,.013)
                for j in range(1,10):
                    a=j*pi/10
                    b.rod(frame,(c,0,z2),point_at(a,0),.041,8)
                arch(b,line,c,z2,1.753,1.561,.061,-.047,.094,m)
                arch(b,'Brass',c,z2,.833,.781,.061,-.046,.092,m)
                b.oval('LeafGold',c,0,z2,.138,.098,.144,12,6)
        top=z2+rise
        b.box(frame,6,4.5,top+.089,.706,d-1.173,.316,.018)
        b.box('CopperRoof',6,4.5,top+.276,.891,d-1.057,.096,.024)
        for s in (-1,1):
            for i in range(17):
                b.box('Mint',6+.354*s,.853+.456*i,top+.109,.026,.314,.114,.007)
        for yy in (v,4.5,end):spire(b,6,yy,top+.307)

def flowerpot(b,m='Clay',r=.292,h=.521,soil=True):
    b.turn(m,0,0,[(0,r*.674),(.043*h,r*.69),(.867*h,r*.979),(.912*h,r),(h,r)],14)
    b.turn('ClayRim' if m=='Clay' else 'Cornice',0,0,[(h*.784,r*1.051),(.927*h,r*1.063)],14)
    if soil:b.turn('Soil',0,0,[(h-.008,r*.881),(h+.008,r*.889)],14)
def frond(b,root,length,width,rise,drop,shade,twist=0):
    def p(t):return Vector((root[0]+length*t,root[1]+twist*t*t,root[2]+rise*t-drop*t*t))
    b.pipe('OliveLeaf',[p(i/7) for i in range(8)],[.026*(1-.853*i/7) for i in range(8)],5)
    for i in range(1,10):
        f=i/10
        for s in (-1,1):
            q=f+.019*s
            v=p(q);fac=sin(pi*q)**.648
            # Fronds fold down either side of a central rachis.
            outer=v+Vector((length*(.236-.121*q),s*width*fac,-width*.693*fac))
            mid=v.lerp(outer,.41)+Vector((0,0,.094*fac))
            w=.065*fac+.009
            b.loft(shade,[[(u.x+i*w*size,u.y,u.z+dz*w*size) for i,dz in [(-1,-.28),(0,0),(1,-.26),(0,-.216)]] for u,size in [(v,.238),(mid,1),(outer,.027)]],True)
@garden('Potted-Palm','Plants','Feather palm in a broad terracotta planter. Allow a clear height of 4.8 m.')
def palm(b):
    flowerpot(b,'Clay',.561,.712)
    root=(.124,.009,3.274)
    b.pipe('Coir',[(0,0,.643),(-.114,.112,2.058),(.042,.067,2.917),root],[.173,.141,.119,.155],9)
    for i in range(9):
        x,y,z=Vector((0,0,.643)).lerp(Vector((-.114,.112,2.058)),i/9)
        b.band('Cork',x,y,z,.162-.028*i/9,.019,10,4)
    b.oval('Olive',*root,.226,.173,.268)
    for i in range(10):
        with b.at(*root,i*2.398):
            r=(i%3)/2
            frond(b,(0,0,.016*i),1.393-.484*r,.392-.056*r,1.056+1.096*r,1.75-.99*r,('Jungle','Fiddle','Frond')[i%3],.13*sin(i+.3))
