"""A naturally ventilated market hall and three freestanding market shops."""
from cast import *
PALETTE.update(
    Beam='325958', Rail='386863', Enamel='18746D', Gypsum='F5E9CF', Limestone='DBCAAC',
    Calcite='E3D6BB', Mortar='BAA991', Plaster='EBD1A4', Corn='DC9B53', Apricot='E1A367',
    Terracotta='B74E36', ApricotTile='D37851', Brick='A9533D', RedBrick='C0644A',
    Buff='D98763', Paprika='A04736', ClayTile='C56643', Charcoal='38474C',
    CopperRoof='3C796F', Copper='95603C', Patina='508B78', Verdigris='60987D',
    Slate='4F6777', Ridge='3F5564', Shingle='607888', Tin='90A09B', Silt='8C7865',
    Sash='EFF0D3', Pane='8FD1D9', Clear='BDE4E1', Lamp='FFCA82', Filament='FFEAAD',
    Tile='F3DBB7', Hearth='5D4B3B', GreenGlass='4D7144', Cork='BC8758', Rush='BA8E50',
    Basket='C48345', Candle='FFE8BC', LakeStone='A5917B', Rafter='723F2F', Sedge='74996D',
    Wine='894331', Oxblood='8C3023', Soda='82B49A', Pea='849747',
    Egg='E5B251', MilkBlue='65989E', TeaBlue='46808B', Cellar='7F5440',
    Marigold='F3AB32', Nectar='D89326', Flour='FFE8BE', PewterDark='576360'
)

def arch(b,mat,cx,z,r,h,t,y,depth,n=18,a=0,a2=pi):
    # Closed curved trim. The extrados and intrados meet on radial cuts.
    b.loft(mat,[[(cx+ra*cos(v),ya,z+he*sin(v)) for ra,he,ya in
                 ((r,h,y),(r,h,y+depth),(r-t,h-t,y+depth),(r-t,h-t,y))]
                for v in [a+(a2-a)*i/n for i in range(n+1)]])

def fanlight(b,cx,z,r,h,y,frame='Bottle',lights=8):
    outer=[(cx+(r-.044)*cos(i*pi/24),z+(h-.041)*sin(i*pi/24)) for i in range(25)]
    with b.section('Glass'):
        b.profile('Pane',outer,y+.036,y+.06)
    arch(b,frame,cx,z,r,h,.071,y,.098,24)
    b.box(frame,cx,y+.048,z,r*2,.105,.081,.006)
    for k in range(1,lights):
        a=pi*k/lights
        b.rod(frame,(cx,y+.02,z),(cx+(r-.035)*cos(a),y+.02,z+(h-.032)*sin(a)),.019,6)
    arch(b,'Brass',cx,z,.307,.185,.039,y-.012,.044,12)
    b.oval('Gold',cx,y-.016,z+.018,.081,.044,.081,9,6)

def clock(b,cx,y,z,r):
    with b.at(cx,y,z,rx=pi/2):
        b.turn('Iron',0,0,[(-.04,r*1.118),(.057,r*1.118),(.101,r*1.06)],32)
        b.turn('Cream',0,0,[(.099,r),(.116,r)],32)
        b.band('Brass',0,0,.104,r,.027,32)
        for i in range(12):
            with b.at(az=i*pi/6):
                b.box('Iron',0,r*.806,.123,.028 if i%3==0 else .018,r*.16,.019)
        for a,length in [(pi*.409,r*.56),(-pi*.25,r*.77)]:
            b.rod('Iron',(-.07*sin(a),-.07*cos(a),.148),(length*sin(a),length*cos(a),.148),.021,7)
        b.rod('Brass',(0,0,.11),(0,0,.165),.023,9)
        b.oval('Gold',0,0,.169,.041,.041,.032)

def hanging(b,x,y,z,h=.6):
    b.rod('Iron',(x,y,z),(x,y,z-h+.023),.018)
    b.turn('Bottle',x,y,[(z-h,.193),(z-h+.028,.211),(z-h+.114,.081),(z-h+.198,.042)],16)
    b.band('Brass',x,y,z-h,.194,.014,16)
    b.oval('Lamp',x,y,z-h-.035,.092,.092,.108,12,7)

def placard(b,word,x,y,z,width,h,frame='Bottle',ink='Linen',edge='Brass',scale=.59):
    b.box(frame,x,y,z,width,.103,h,-.012)
    for side in (-1,1):
        b.box(edge,x,y-.055,z+side*(h/2-.043),width-.091,.018,.016)
        b.box(edge,x+side*(width/2-.047),y-.055,z,.016,.018,h-.071)
        b.oval(edge,x+side*(width/2-.117),y-.058,z,.027,.016,.027,8,4)
    cap=min(h*scale,(width-.34)/(.78*len(word)))
    letters(b,word,x,y-.054,z,cap,ink,.662,.062,.33)

def folded_roof(b,mat,nail,x0,x1,z0,z1,y0,y1,thick=.097,step=.52,flank='Beam',ribs=True):
    length=x1-x0
    gradient=(z1-z0)/length
    b.profile(mat,[(x0,z0-thick),(x1,z1-thick),(x1,z1),(x0,z0)],y0,y1)
    for y in [y0+.045,y1-.045]:
        b.profile(flank,[(x0,z0-thick-.081),(x1,z1-thick-.081),(x1,z1-thick+.01),(x0,z0-thick+.01)],y-.045,y+.045)
    if ribs:
        n=max(1,round((y1-y0)/step))
        for i in range(n+1):
            y=y0+.022+(y1-y0-.044)*i/n
            b.profile(nail,[(x0,z0-.003),(x1,z1-.003),(x1,z1+.028),(x0,z0+.028)],y-.018,y+.018)

def ridgecap(b,mat,x,z,y0,y1,slope=.51,r=.116):
    pts=[(x-r,z-r*slope-.017),(x,z-.012),(x+r,z-r*slope-.017),(x+r,z-r*slope+.054),
         (x+.033,z+.056),(x-.033,z+.056),(x-r,z-r*slope+.054)]
    b.profile(mat,pts,y0,y1)
    b.rod(mat,(x,y0,z+.06),(x,y1,z+.06),r*.419,12)

def spire(b,x,y,z):
    b.turn('Bottle',x,y,[(z-.054,.073),(z+.053,.106),(z+.117,.086),
                         (z+.166,.041),(z+.38,.031),(z+.51,.01)],10)
    b.oval('Brass',x,y,z+.267,.079,.079,.084,10,6)
    b.band('Gold',x,y,z+.123,.073,.015,10)

def daylight(b,x0,x1,z0,z1):
    # The standing seam skin stops at the flashing. No solid surface below the panes.
    a=x0+.546
    d=x1-.546
    slope=(z1-z0)/(x1-x0)
    z=lambda x:z0+(x-x0)*slope
    e0,e1=.06,11.94
    low,high=2.632,9.368
    for l,r in ((x0,a),(d,x1)):
        folded_roof(b,'Patina','Verdigris',l,r,z(l),z(r),e0,e1,.136,.519)
    for y0,y1 in ((e0,low),(high,e1)):
        folded_roof(b,'Patina','Verdigris',a,d,z(a),z(d),y0,y1,.136,.519)
    b.profile('Pane',[(a,z(a)+.036),(d,z(d)+.036),(d,z(d)+.06),(a,z(a)+.06)],low,high)
    for x in (a,d):
        b.box('Beam',x,6,z(x)+.012,.102,high-low+.149,.207,.009)
        b.box('Verdigris',x,6,z(x)+.117,.131,high-low+.184,.03,.006)
    for k in range(14):
        y=low+(high-low)*k/13
        b.profile('Rail',[(a,z(a)-.061),(d,z(d)-.061),(d,z(d)+.092),(a,z(a)+.092)],y-.028,y+.028)
    b.box('Beam',(a+d)/2,6,z((a+d)/2)+.052,.035,high-low,.073)

def hall(b):
    # A 9 by 12 metre portico. Ground-level vendor bays are kept separate.
    ys=[.294+2.853*i for i in range(5)]
    with b.section('Stone feet'):
        for x in (.319,2.404,6.596,8.681):
            for i,y in enumerate(ys):
                b.box('LakeStone',x,y,.048,.398,.409,.096,-.012)
                b.box('Limestone',x,y,.202,.331,.343,.233,.022)
                b.box('Calcite',x,y,.315,.361,.377,.061,-.009)
        for x in (.319,8.681):
            for k in (0,3):
                cy=(ys[k]+ys[k+1])/2
                b.box('Brick',x,cy,.263,.223,2.606,.519)
                for j in range(4):
                    for i in range(5):
                        b.box(('RedBrick','Buff','RedBrick','Brick')[(i+2*j)%4],x,cy+.503*(i-2),
                              .063+j*.126,.237,.492,.118,.005)
                b.box('Calcite',x,cy,.549,.321,2.589,.106,-.012)
    with b.section('Ironwork'):
        for x in (.319,2.404,6.596,8.681):
            height=2.836 if x in (.319,8.681) else 4.292
            for i,y in enumerate(ys):
                b.turn('Beam',x,y,[(.33,.152),(.411,.151),(.449,.121),(.562,.106),
                     (.569,.124),(.602,.127),(.642,.082),(2.493,.074),(2.515,.111),
                     (2.579,.111),(2.606,.085),(height-.054,.085),(height,.12)],10)
                b.band('Brass',x,y,.589,.124,.011,10,4)
                b.band('Brass',x,y,2.542,.108,.011,10,4)
                b.box('Bottle',x,y,height-.044,.271,.273,.129,.017)
                if height>3.0:
                    b.box('Bottle',x,y,3.527,.238,.231,.159,.012)
            b.box('Bottle',x,6,height-.057,.149,11.759,.13)
        for s in (-1,1):
            x=4.5+s*2.096
            outer=4.5+s*4.181
            b.box('Rail',x,6,3.504,.14,11.779,.191)
            b.box('Gold',x+.071*s,6,3.658,.035,11.742,.047)
            for i,y in enumerate(ys):
                b.beam('Beam',(outer,y,2.733),(x,y,3.4),.127,.114)
                b.beam('Bottle',(outer,y,2.251),(outer-s*.734,y,2.958),.072,.064)
                b.beam('Bottle',(x,y,2.584),(x+s*.656,y,3.178),.063)
                b.beam('Beam',(x,y,3.227),(x-s*.783,y,4.016),.084)
                if i<4:
                    b.beam('Rail',(outer,y,2.327),(outer,y+.489,2.772),.053)
                    b.beam('Rail',(outer,y+2.853,2.327),(outer,y+2.853-.489,2.772),.053)
                    b.beam('Rail',(x,y,2.775),(x,y+.662,3.477),.061)
                    b.beam('Rail',(x,y+2.853,2.775),(x,y+2.853-.66,3.477),.061)
                    b.box('Rail',x,y+1.4265,4.16,.092,2.8,.091)
                    with b.section('Glass'):
                        b.box('Pane',x,y+1.4265,3.913,.019,2.768,.532)
                    for k in range(1,5):
                        b.box('Bottle',x,y+2.853*k/5,3.924,.072,.044,.544)
                    b.beam('Brass',(x+.054*s,y+.052,3.676),(x+.054*s,y+.569,4.12),.03)
                    b.beam('Brass',(x+.054*s,y+2.801,3.676),(x+.054*s,y+2.284,4.12),.03)
        for i,y in enumerate(ys):
            b.box('Beam',4.5,y,4.03,4.297,.113,.113)
            for s in (-1,1):
                b.beam('Rail',(4.5+s*2.09,y,4.186),(4.5,y,5.197),.135,.146)
                b.beam('Beam',(4.5+s*1.12,y,4.033),(4.5,y,5.176),.071)
            b.box('Bottle',4.5,y,4.594,.079,.105,1.123)
            if i in (1,2,3):
                hanging(b,4.5,y,3.995,.721)
    with b.section('Gable signs'):
        for x,y,a in [(0,0,0),(9,12,pi)]:
            with b.at(x,y,0,a):
                b.profile('Rail',[(2.358,4.183),(6.642,4.183),(4.5,5.29)],.221,.274)
                for k in range(-8,9):
                    h=.993-.111*abs(k)
                    b.box('Beam',4.5+.222*k,.212,4.193+h/2,.036,.048,h)
                for s in (-1,1):
                    b.beam('Brass',(4.5+s*2.055,.159,4.193),(4.5,.159,5.216),.046)
                    b.box('Petrol',4.5+s*3.14,.237,2.732,2.12,.126,.113)
                    for k in range(5):
                        x0=4.5+s*(2.36+.354*k)
                        b.box('Rail',x0,.263,2.74+(.586-.111*k)*.5,.042,.044,.586-.111*k)
                fanlight(b,4.5,3.272,2.063,.869,.171,'Bottle',12)
                arch(b,'Brass',4.5,2.558,2.109,.875,.045,.128,.055,26)
                arch(b,'Beam',4.5,2.56,2.125,.926,.126,.169,.148,26)
                for s in (-1,1):
                    b.box('Bottle',4.5+s*1.976,.256,2.986,.097,.106,.594)
                placard(b,'MARKET',4.5,.109,3.466,3.331,.563,'Bottle','Cream','Brass',.62)
                b.box('Rail',4.5,.236,4.141,4.312,.115,.106)
                clock(b,4.5,.215,4.53,.338)
    with b.section('Roof'):
        folded_roof(b,'CopperRoof','Patina',.074,2.451,2.975,3.645,.052,11.948,.111,.562)
        folded_roof(b,'CopperRoof','Patina',6.549,8.926,3.645,2.975,.052,11.948,.111,.562)
        daylight(b,2.209,4.5,4.307,5.427)
        daylight(b,4.5,6.791,5.427,4.307)
        for x in (2.209,6.791):
            b.box('Bottle',x,6,4.236,.076,11.893,.159,.007)
        for x in (.086,8.914):
            b.box('Beam',x,6,2.911,.088,11.915,.162,.008)
            b.box('Brass',x,6,2.967,.102,11.901,.026,.006)
            for y in (.311,11.689):
                b.pipe('Rail',[(x,y,2.923),(x,y,2.721),(.127 if x<3 else 8.873,y,2.566),
                     (.127 if x<3 else 8.873,y,.297),(.092 if x<3 else 8.908,y,.183)],.047,9)
                b.band('Brass',.127 if x<3 else 8.873,y,.508,.05,.009,9)
        for x in (2.337,6.663):
            b.box('Beam',x,6,3.615,.086,11.909,.146,.009)
        ridgecap(b,'Beam',4.5,5.427,.031,11.969)
        for y in (.155,11.845):
            spire(b,4.5,y,5.476)
    return b

# The facade faces -Y. All four transforms place the outside face 0.406 m
# inside a 6 m tile. The setback keeps sills, awnings and downpipes in the lot.
SIDES=[(0,0,0),(6,0,pi/2),(6,6,pi),(0,6,3*pi/2)]
FACE=.406
IN=.617
LEVEL=.105

def window(b,x,w,z0,z1,style,panes=2,arch_h=0):
    frame,trim,wall=style
    y=FACE
    top=z1-arch_h
    mid=(z0+top)/2
    height=top-z0
    with b.section('Joinery'):
        for s in (-1,1):
            b.box(frame,x+s*(w/2-.032),y+.081,mid,.087,.151,height,.007)
            b.box(trim,x+s*(w/2+.037),y-.028,mid,.092,.096,height+.069,.005)
        b.box('Calcite' if frame!='Bottle' else 'Beam',x,y-.019,z0-.042,w+.263,.327,.113,-.011)
        b.box(frame,x,y+.071,z0+.039,w,.128,.083)
        b.box(frame,x,y+.081,top-.036,w,.123,.078)
        if not arch_h:
            b.box(trim,x,y-.037,top+.019,w+.213,.151,.111,.008)
            b.box('Limestone' if frame!='Bottle' else 'Rail',x,y-.053,top+.087,w+.303,.189,.046,.007)
        else:
            r=w/2
            for s in (-1,1):
                a=0 if s==1 else pi
                corner=[(x+r*cos(a+s*pi*i/28),top+arch_h*sin(a+s*pi*i/28)) for i in range(15)]
                corner += [(x+s*r,z1)]
                b.profile(wall,corner,y,IN)
            fanlight(b,x,top,r+.004,arch_h,y+.011,frame,6)
            arch(b,trim,x,top,r+.106,arch_h+.108,.115,y-.082,.103,24)
            b.profile('Calcite',[(x-.068,z1-.038),(x+.068,z1-.038),(x+.097,z1+.166),(x-.097,z1+.166)],y-.112,y+.031)
        for i in range(1,panes):
            b.box(frame,x+(i/panes-.5)*w,y+.07,mid,.052,.097,height-.091)
        b.box(frame,x,y+.067,z0+.677*height,w-.081,.096,.047)
        if height>1.86:
            b.box(frame,x,y+.067,z0+.336*height,w-.081,.096,.044)
    with b.section('Glass'):
        b.box('Pane',x,y+.079,mid,w-.081,.019,height-.092)

def door_panel(b,w,h,frame,glazed=True):
    # Left hinge. This transform is used either shut or already swung open.
    b.box(frame,w/2,0,.381,w,.073,.762)
    for f in (-1,1):
        b.box(frame,w/2,.041*f,.391,w-.149,.027,.527,-.009)
        b.box('Brass',w-.139,f*.049,.883,.062,.031,.221,.008)
        b.rod('Brass',(w-.139,f*.032,.886),(w-.139,f*.113,.886),.019,8)
        b.oval('Brass',w-.139,f*.102,.888,.041,.048,.041)
    if glazed:
        z=.742+(h-.742)*.5
        b.box(frame,w/2,0,h-.066,w,.081,.132)
        b.box(frame,w/2,0,.776,w,.085,.099)
        for x in (.055,w-.055):
            b.box(frame,x,0,z,.111,.084,h-.739)
        b.box(frame,w/2,0,z,.043,.069,h-.801)
        b.box(frame,w/2,0,1.523,w,.084,.047)
        with b.section('Glass'):
            b.box('Clear',w/2,0,z,w-.146,.027,h-.807)
    else:
        b.box(frame,w/2,0,(h+.75)/2,w,.073,h-.75)
        for i in range(5):
            b.box(frame,(i+.5)*w/5,-.048,(h+.751)/2,w/5-.007,.027,h-.78)
        for z in (.271,1.817):
            b.box('Iron',.189,-.067,z,.381,.029,.046)
            b.oval('Brass',.352,-.084,z,.011,.008,.011)

def door(b,x,w,z1,frame,trim,kind):
    y=FACE
    hi=z1-LEVEL
    roll=kind=='barn'
    height=hi if roll else min(2.112,hi)
    with b.section('Joinery'):
        b.box('LakeStone',x,.302,.041,w+.204,.523,.082,.012)
        b.box('Calcite',x,.415,.092,w+.133,.402,.045,.012)
        b.box('Brass',x,.406,.116,w-.02,.086,.015)
        for s in (-1,1):
            b.box(trim,x+s*(w/2+.025),y+.064,LEVEL+hi/2,.113,.284,hi,.006)
            b.box(frame,x+s*(w/2-.043),y+.069,LEVEL+hi/2,.066,.163,hi)
        b.box(trim,x,y+.013,z1-.032,w+.212,.243,.121,.007)
        if hi-height>.07:
            b.box(frame,x,y+.049,LEVEL+height+.029,w,.105,.078)
            for u in (-.161,.161):
                b.box(frame,x+u*w,y+.066,LEVEL+(hi+height)/2,.041,.085,hi-height)
            with b.section('Glass'):
                b.box('Pane',x,y+.068,LEVEL+(hi+height)/2,w-.077,.022,hi-height)
    with b.section('Doors'):
        if roll:
            b.box('Iron',x,.164,z1+.129,4.171,.076,.084)
            for dx in (-1.816,-.712,.712,1.816):
                b.box('Iron',x+dx,.291,z1+.129,.068,.279,.071,.006)
            for s in (-1,1):
                cx=x+s*(w*.75+.03)
                for i in range(6):
                    b.box('Wine' if i%3 else 'Paprika',cx+(i-2.5)*w/12,.222,(z1+.14)/2,w/12-.003,.076,z1-.134,.005)
                for z in (.224,z1-.095,z1*.53):
                    b.box('Rafter',cx,.163,z,w*.514,.054,.102,.005)
                for i in (-1,1):
                    b.box('Rafter',cx+i*(w*.25-.035),.164,(z1+.129)/2,.084,.064,z1-.119,.008)
                    b.box('Iron',cx+i*w*.169,.127,z1-.017,.071,.036,.305)
                    b.rod('Steel',(cx+i*w*.169,.074,z1+.122),(cx+i*w*.169,.155,z1+.122),.075,10)
                b.beam('Rafter',(cx-s*(w*.25-.054),.164,.246),(cx+s*(w*.25-.054),.164,z1*.52),.068,.052)
                b.rod('Brass',(cx-s*w*.162,.083,.904),(cx-s*w*.162,.083,1.187),.023)
                for z in (.905,1.186):
                    b.rod('Brass',(cx-s*w*.162,.076,z),(cx-s*w*.162,.198,z),.018)
        else:
            opened=kind=='open'
            with b.at(x-w/2+.098,.566 if opened else .509,LEVEL+.015,1.491 if opened else 0):
                door_panel(b,w-.196,height-.025,frame,kind!='back')
            for z in (.37,1.784):
                b.rod('Brass',(x-w/2+.087,.549,z),(x-w/2+.087,.549,z+.116),.025)

def masonry(b,style,sections,height,accent='Calcite',house=0):
    frame,trim,wall=style
    with b.section('Foundation'):
        b.box('LakeStone',3,3,LEVEL*.42,5.336,5.336,LEVEL*.84,.019)
        for ox,oy,az in SIDES:
            with b.at(ox,oy,0,az):
                b.slab('LakeStone',[(.367,.367),(5.633,.367),(5.397,.603),(.603,.603)],.081,.105)
        if house==1:
            for i in range(9):
                for j in range(9):
                    b.box('Limestone' if (i+j)%2 else 'Gypsum',.88+.53*i,.88+.53*j,LEVEL-.013,.527,.527,.026)
        else:
            for i in range(18):
                b.box(('Cut','Birch','Grain','Cut')[i%4] if house!=2 else ('Clay','ClayTile')[i%2],
                      .757+.264*i,3,LEVEL-.016,.261,4.803,.032,.003)
    for side,(ox,oy,az) in enumerate(SIDES):
        with b.at(ox,oy,0,az):
            apertures=sections[side]
            last=IN-.002
            foot=FACE-.005
            with b.section('Walls'):
                b.box(wall,(FACE+IN)/2,(FACE+IN)/2,(height+LEVEL)/2,IN-FACE,IN-FACE,height-LEVEL)
                for x,w,z0,z1,kind,*extra in apertures:
                    left,right=x-w/2,x+w/2
                    assert left>=last and right<=6-IN and z0>=LEVEL and z1<=height
                    if left-last>.001:
                        b.block(wall,last,left,FACE,IN,LEVEL,height)
                    if z0>LEVEL+.01:
                        b.block(wall,left,right,FACE,IN,LEVEL,z0)
                    if height>z1:
                        b.block(wall,left,right,FACE,IN,z1,height)
                    if kind=='window':
                        window(b,x,w,z0,z1,style,*extra)
                    else:
                        door(b,x,w,z1,frame,trim,kind)
                    last=right
                if 6-IN-last>.001:
                    b.block(wall,last,6-IN+.002,FACE,IN,LEVEL,height)
                if house!=2:
                    spans=[]
                    u=FACE
                    for x,w,z0,z1,kind,*extra in apertures:
                        if kind!='window':
                            spans.append((u,x-w/2-.063))
                            u=x+w/2+.063
                    spans.append((u,6-FACE))
                    for x1,x2 in spans:
                        b.block(accent,x1,x2,FACE-.05,FACE+.011,.08,.357)
                        b.block(trim,x1,x2,FACE-.093,FACE+.011,.336,.394,.006)
                if house==2:
                    # Terracotta tile courses on the greenhouse knee wall.
                    for i in range(13):
                        x=.624+.396*i
                        if any(abs(x-a)<w/2+.214 and z<.306 for a,w,z,*other in apertures):
                            continue
                        for j in range(3):
                            b.box(('Clay','RedBrick','Brick','Buff')[(i+2*j)%4],x,.396,.171+.127*j,.391,.046,.121,.003)
                if house==3:
                    for j in range(19):
                        for k in range(12):
                            x=.704+k*.409+.136*(j%2)
                            z=.501+j*.167
                            if any(abs(x-a)<w/2+.208 and lo-.081<z<hi+.084 for a,w,lo,hi,*extra in apertures):
                                continue
                            b.box(('Brick','RedBrick','Paprika','Brick','Clay')[(k+2*j)%5],x,.404,z,.402,.047,.158,.004)
                if house in (1,3):
                    for j in range(int((height-.318)/.273)):
                        size=.319+.104*(j%2)
                        f=.344
                        b.slab(accent,[(f+.014,f),(f+size,f),(f+size,.444),(.444,.444),
                            (.444,f+size),(f,f+size),(f,f+.014)],.347+.273*j,.605+.273*j)
                else:
                    b.box(frame,.478,.478,(height+.105)*.5,.241,.236,height-.1,.008)
                for m,u,v,lo,hi in ((trim,.265,.543,height-.152,height+.002),
                                     (accent,.239,.545,height-.015,height+.065)):
                    b.slab(m,[(u,u),(6-u,u),(6-v,v),(v,v)],lo,hi)
    return b

def shade(b,x,w,z,color,depth=.301):
    bands=2*round(w/.429)+1
    end=.357-depth
    for i in range(bands):
        m=color if i%2==0 else 'Cream'
        xx=x+w*((i+.5)/bands-.5)
        panel(b,m,xx,w/bands,end,.373,z-.174,z,.03)
        hem(b,m,xx,w/bands,end,z-.174,.153)
    for s in (-1,1):
        xx=x+s*(w/2-.056)
        b.rod('Bronze',(xx,.395,z-.392),(xx,end+.021,z-.201),.017,7)
        b.box('Bronze',xx,.389,z-.246,.037,.062,.432)
    b.rod('Brass',(x-w/2,end+.02,z-.19),(x+w/2,end+.02,z-.19),.023)

def barrel(b,r=.342,h=.92,closed=True):
    b.turn('Fruitwood',0,0,[(0,r*.854),(.17*h,r*.941),(.5*h,r),(.81*h,r*.958),(h,r*.879),
                               (h,r*.81),(.95*h if closed else .723*h,r*.788)],16)
    for a,c in ring(16):
        b.pipe('Grain',[(r*.856*a,r*.856*c,0),(r*.948*a,r*.948*c,h*.181),
               (r*a,r*c,h*.52),(r*.953*a,r*.953*c,.827*h),(r*.885*a,r*.885*c,h)],.007,5)
    for z,k in ((.06,.923),(.262,.993),(.746,1.002),(.921,.954)):
        b.band('Iron',0,0,h*z,r*(k-.019),.018,16,6)
    if closed:
        b.turn('Cut',0,0,[(h*.947,r*.808),(h*.985,r*.82)],16)
        b.turn('Cork',.099,.032,[(h*.98,.037),(h,.036)],8)
    else:
        b.turn('OakDark',0,0,[(h*.721,.80*r),(h*.811,.8*r)],16)

def bottle(b,mat='GreenGlass',s=1):
    b.turn(mat,0,0,[(z*s,r*s) for z,r in [(0,.045),(.009,.05),(.176,.05),(.202,.044),
           (.227,.022),(.304,.021),(.312,.025),(.325,.024)]],10,True)
    b.turn('Linen',0,0,[(.047*s,.051*s),(.146*s,.051*s)],10)
    b.turn('Cork' if mat=='GreenGlass' else 'Lake',0,0,[(.318*s,.023*s),(.344*s,.023*s)],9)
    b.oval('Cherry' if mat=='GreenGlass' else 'Delft',0,-.052*s,.094*s,.017*s,.006*s,.028*s,7,4)

def sideboard(b,x,y,width,depth,h,trim='Grain',board='Cut',solid=False):
    for i in (-1,1):
        for j in (-1,1):
            b.box(trim,x+i*(width/2-.058),y+j*(depth/2-.062),(h-.052)/2,.088,.091,h-.052,.009)
        b.box(trim,x,y+i*(depth/2-.072),h-.141,width-.084,.072,.159)
    if solid:
        b.box(trim,x,y,(h-.075)/2,width-.089,depth-.112,h-.075,.017)
        for i in range(5):
            b.box(board,x+(i-2)*width*.186,y-depth/2+.047,(h-.084)/2,width*.163,.037,h-.269,-.008)
        b.box(trim,x,y,.071,width-.034,depth-.049,.125)
    else:
        b.box(board,x,y,.243,width-.117,depth-.109,.064,.006)
    b.box(board,x,y,h-.039,width,depth,.078,-.008)

def shelving(b,x,y,w,h=1.874,mat='Rafter'):
    b.box(mat,x,y+.181,(h+.037)/2,w,.045,h+.037)
    for s in (-1,1):
        b.box(mat,x+s*(w/2-.028),y-.018,(h+.022)/2,.056,.361,h+.022,.006)
    for z in [z for z in (.135,.558,.981,1.405) if z<h-.037]+[h]:
        b.box('Cut',x,y-.029,z-.031,w-.098,.378,.062,.005)

def press(b):
    # Oak frame, slatted basket, screw, hand wheel and a catching pail.
    for s in (-1,1):
        b.box('Grain',s*.571,0,.116,.204,1.108,.232,-.009)
        b.box('Oak',s*.571,0,1.128,.174,.218,2.091,.013)
        b.box('Iron',s*.571,0,1.98,.185,.232,.096,.009)
        b.rod('Brass',(s*.571,-.16,2.122),(s*.571,.151,2.122),.034)
    b.box('Grain',0,0,.567,1.251,1.13,.181,-.019)
    b.box('Cut',0,0,2.127,1.463,.269,.142,.011)
    b.turn('Copper',0,0,[(.651,.434),(.704,.508),(.764,.537)],24)
    b.box('Copper',0,-.555,.71,.123,.295,.07,.017)
    b.turn('OakDark',0,0,[(.742,.388),(1.301,.388)],18)
    for i,(u,v) in enumerate(ring(18)):
        with b.at(u*.412,v*.412,.995,i*TAU/18):
            b.box('Grain' if i%4 else 'Cut',0,0,.052,.057,.133,.572,.005)
    for z in (.829,1.196):
        b.turn('Iron',0,0,[(z,.451),(z+.052,.451)],18)
    b.turn('Ash',0,0,[(1.32,.379),(1.414,.379)],18)
    b.turn('Iron',0,0,[(1.392,.174),(1.438,.164),(1.492,.055),(2.516,.055)],10)
    for k in range(12):
        b.band('Steel',0,0,1.504+.046*k,.054,.011,10,4)
    b.band('Copper',0,0,2.395,.427,.034,20,6)
    for u,v in ring(6):
        b.rod('Iron',(0,0,2.395),(.422*u,.422*v,2.395),.022,7)
    b.rod('Iron',(.418,0,2.389),(.418,0,2.541),.018)
    b.oval('Grain',.418,0,2.541,.041,.041,.078)
    with b.at(0,-.76,0):
        b.turn('Pewter',0,0,[(0,.132),(.319,.179),(.318,.168),(.206,.143)],12)
        b.band('PewterDark',0,0,.319,.175,.012,12)
        b.turn('Honey',0,0,[(.207,.149),(.221,.149)],12)

def can(b,s=1):
    b.turn('Tin',0,0,[(z*s,r*s) for z,r in [(0,.189),(.031,.189),(.047,.181),(.46,.181),(.534,.106),
                                          (.601,.106),(.609,.137),(.627,.131),(.637,.113)]],14)
    for z,r in [(.058,.18),(.445,.179),(.617,.126)]:
        b.band('PewterDark',0,0,z*s,r*s,.012*s,14,4)
    for sg in (-1,1):
        b.pipe('PewterDark',[(sg*x*s,0,z*s) for x,z in [(.167,.42),(.233,.454),(.222,.533),(.11,.541)]],.014*s,6)
    b.box('Steel',0,0,.663*s,.139*s,.031*s,.057*s,.007)

def cheese(b,r=.194,h=.117,open_wedge=False,coat='Maize'):
    if open_wedge:
        arc=[(r*cos(i*pi/10-.99),r*sin(i*pi/10-.99)) for i in range(18)]
        b.slab('Butter',[(.0,.0)]+arc,0,h)
        for a,d in zip(arc,arc[1:]):
            b.slab(coat,[a,d,(d[0]*1.03,d[1]*1.03),(a[0]*1.03,a[1]*1.03)],0,h-.001)
    else:
        b.turn(coat,0,0,[(0,r*.94),(.014,r),(h-.012,r),(h,r*.934)],16)
        b.turn('Linen',0,0,[(h-.001,r*.618),(h+.002,r*.618)],16)
        b.band('Delft' if coat=='Maize' else 'Poppy',0,0,h+.003,r*.46,.006,12,4)

def loaf(b,s=1):
    b.oval('Cut',0,0,.088*s,.204*s,.108*s,.088*s,12,7)
    for k in (-1,0,1):
        b.pipe('Sand',[(k*.083*s+s*.014*i,.036*i*s,(.174-.008*i*i-.008*k*k)*s) for i in (-2,-1,0,1,2)],.008*s,6)

def potted(b,kind=0,r=.176,full=False):
    h=r*1.76
    flower_pail(b,'Clay' if kind%2==0 else 'Pewter',r,h)
    with b.at(0,0,h-.077):
        for i in range(10):
            a=i*2.4
            length=r*(1.319+.302*sin(i*2.71))
            blade(b,('Chive','Basil','Olive','Leaf','Thyme')[i%5],(.0,.0,0),
                  (length*cos(a),length*sin(a),r*(1.9-.117*i)),r*.32,i*.24)
        if full:
            bouquet(b,6,kind,False,r*3.01,r*.88)

def lamp_box(b,x,z):
    b.box('Iron',x,.374,z+.143,.091,.078,.306)
    b.pipe('Iron',[(x,.388,z+.21),(x,.207,z+.293),(x,.166,z+.241),(x,.166,z+.139)],.022,7)
    b.turn('Bottle',x,.162,[(z+.123,.113),(z+.155,.129),(z+.218,.027)],6)
    b.turn('Lamp',x,.162,[(z-.106,.069),(z+.129,.097)],6)
    for u,v in ring(6):
        b.rod('Iron',(x+.073*u,.162+.073*v,z-.104),(x+.103*u,.162+.103*v,z+.133),.009,5)
    b.turn('Iron',x,.162,[(z-.169,.028),(z-.114,.095),(z-.092,.092)],6)

def shop_light(b,height):
    for y in (1.66,4.13):
        b.box('Beam',3,y,height-.118,4.866,.107,.131)
        hanging(b,3,y,height-.151,height-2.821)

def cottage_roof(b,h,sl,tiles=('ClayTile','Terracotta','ApricotTile'),frame='Rafter'):
    # Raised overlapping courses. The cuts along the ridge terminate below the cap.
    e=.121
    top=h+sl*(3-e)
    for side in (-1,1):
        def point_at(u):
            return (3+side*(3-e)*(1-u),h+sl*(3-e)*u)
        x0,x1=(e,3) if side==-1 else (3,6-e)
        folded_roof(b,tiles[0],tiles[1],x0,x1,h if side==-1 else top,top if side==-1 else h,
                    .108,5.892,.136,.512,frame,False)
        for row in range(11):
            a,z=point_at(row/11)
            d,t=point_at((row+1)/11)
            cuts=[.118]+[.118+(k+.41*(row%2))*.4116 for k in range(1,14)]+[5.882]
            for j,(y0,y1) in enumerate(zip(cuts,cuts[1:])):
                tile=tiles[(0,0,0,1,0,0,0,0,2,0,0,0,1,0,0,0,0)[(j+row*5)%17]]
                b.profile(tile,[(a,z-.004),(d,t-.004),(d,t+.019),(a,z+.049)],y0+.003,y1-.003)
        b.box(frame,3+side*2.859,3,h-.069,.089,5.801,.172,.009)
        for y in (.11,5.89):
            b.beam('Limestone',(3+side*2.873,y,h-.079),(3,y,top-.079),.096,.126,.007)
    ridgecap(b,tiles[1],3,top,.059,5.941,sl,.149)
    for i in range(15):
        with b.at(3,.178+i*.401,top+.059,rx=pi/2):
            b.band(tiles[0],0,0,0,.063,.011,10,5)

def cider(b):
    height=3.29
    walls=[
        [(3,1.938,LEVEL,2.616,'barn')],
        [(1.623,1.166,.963,2.484,'window'),(4.17,1.386,.963,2.484,'window')],
        [(1.539,1.131,LEVEL,2.317,'back'),(3.782,1.714,1.18,2.518,'window',3)],
        [(1.991,1.206,1.082,2.486,'window'),(4.294,1.098,1.082,2.486,'window')]]
    masonry(b,('OakDark','Rafter','Apricot'),walls,height,'Limestone',0)
    slope=.69
    with b.section('Gables'):
        for side in (0,2):
            x,y,a=SIDES[side]
            with b.at(x,y,0,a):
                b.profile('Plaster',[(.361,3.261),(5.639,3.261),(5.639,3.347),
                              (3,5.169),(.361,3.347)],FACE,IN)
                for s in (-1,1):
                    b.beam('Rafter',(3+s*2.705,.359,3.33),(3,.359,5.164),.122,.127)
                    b.beam('Rafter',(3+s*2.194,.349,3.316),(3+s*.585,.349,4.736),.107,.103)
                    b.box('Rafter',3+s*.598,.354,4.042,.105,.126,1.506)
                    b.box('Rafter',3+s*1.446,.354,3.76,.105,.126,.962)
                b.box('Grain',3,.342,3.631,1.201,.131,.543)
                b.box('Rafter',3,.342,4.426,1.201,.131,.122)
                b.box('Rafter',3,.35,4.807,.108,.115,.664)
                for i in range(6):
                    b.box('Rafter',3,.336,3.949+.078*i,1.087,.175,.047,.005)
                if side==0:
                    placard(b,'CIDER',3,.208,3.54,2.372,.545,'Wine','Cream','Brass')
                    for k in (-1,1):
                        lamp_box(b,3+k*2.232,2.244)
                for s in (-1,1):
                    b.box('Rafter',3+s*2.237,.359,1.762,.113,.109,2.837)
        for side in (1,3):
            x,y,a=SIDES[side]
            with b.at(x,y,0,a):
                b.box('Rafter',3.037,.363,1.816,.111,.124,2.821)
                for cx,w,z0,z1,*_ in walls[side]:
                    for s in (-1,1):
                        b.beam('Rafter',(cx,.364,.413),(cx+s*(w*.5+.156),.364,z0-.14),.076,.068)
    with b.section('Roof'):
        cottage_roof(b,height,slope)
    with b.section('Workshop'):
        shop_light(b,height)
        with b.at(2.177,3.091,LEVEL):
            press(b)
        with b.at(0,0,LEVEL):
            shelving(b,2.899,5.073,2.339,1.005,'Oak')
            for i in range(7):
                for j in range(3):
                    if (i,j) in ((4,2),(5,2),(0,0)):continue
                    with b.at(2.055+i*.269,5.021,[.135,.558,1.005][j]):
                        bottle(b,'GreenGlass',.99)
            for x,y in [(1.122,4.008),(1.221,4.85),(4.793,4.138),(4.804,3.358),(4.797,2.47)]:
                with b.at(x,y):
                    barrel(b)
            sideboard(b,4.438,1.369,1.425,.717,.876)
            with b.at(4.178,1.405,.876):
                box_tray(b,.511)
                stock(b,'Apple',.511,qty=.78)
            for i in range(3):
                with b.at(4.678+i*.128,1.261+.14*(i%2),.876):
                    bottle(b)
    return b

def hip_roof(b,z,hi):
    # Real hip cuts at the four diagonal intersections.
    outer=.117
    peak=.335
    slope=(hi-z)/(3-outer-peak)
    b.loft('Slate',[[(3+a*s,3+d*s,t) for a,d in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                     for s,t in [(3-outer,z-.169),(3-outer,z),(peak,hi)]])
    for x,y,a in SIDES:
        with b.at(x,y,0,a):
            b.box('Ridge',3,.127,z-.066,5.783,.117,.186,.009)
            b.box('Shingle',3,.087,z-.068,5.794,.053,.048,.007)
            for i in range(10):
                low=outer+(3-outer-peak)*i/10
                high=outer+(3-outer-peak)*(i+1)/10
                bot=z+slope*(low-outer)
                top=z+slope*(high-outer)
                b.loft('Slate' if i not in (4,8) else 'Shingle',
                       [[(k+.004,k,t-.002),(6-k-.004,k,t-.002),(6-k-.004,k,t+u),(k+.004,k,t+u)]
                         for k,t,u in ((low,bot,.043),(high,top,.009))])
                for j in range(1,13):
                    xx=.23+j*.412+.21*(i%2)
                    if high+.033<xx<6-high-.033:
                        b.rod('Ridge',(xx,low,bot+.039),(xx,high,top+.009),.007,5)
            b.rod('Ridge',(.112,.112,z+.033),(3-peak,3-peak,hi+.031),.061,10)
    b.box('Ridge',3,3,hi+.023,.753,.757,.136,.019)
    b.box('MilkBlue',3,3,hi+.23,.599,.603,.329,.011)
    for ox,oy,az in SIDES:
        with b.at(ox,oy,0,az):
            for k in range(3):
                b.box('Ridge',3,2.696,hi+.144+k*.079,.469,.082,.036)
    b.loft('Ridge',[[(3+a*s,3+d*s,t) for a,d in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                      for s,t in [(.419,hi+.388),(.421,hi+.461),(.052,hi+.796)]])
    spire(b,3,3,hi+.796)

def dairy(b):
    height=3.568
    sections=[
        [(1.571,1.24,LEVEL,2.657,'open'),(3.871,2.086,.657,2.545,'window',3,.455)],
        [(1.673,1.334,.961,2.677,'window',2,.46),(4.105,1.39,.961,2.677,'window',2,.46)],
        [(1.529,1.061,LEVEL,2.342,'back'),(3.915,1.398,.958,2.463,'window')],
        [(1.587,1.167,1.16,2.573,'window'),(4.299,1.039,1.16,2.573,'window')]]
    masonry(b,('TeaBlue','Sash','MilkBlue'),sections,height,'Limestone',1)
    with b.section('Shop front'):
        shade(b,3.867,2.627,2.757,'LakeBlue')
        for x in (1.474,4.526):b.box('Iron',x,.351,3.066,.102,.161,.329,.009)
        placard(b,'DAIRY',3,.254,3.068,3.98,.534,'Lake','Linen','Cream',.618)
        lamp_box(b,2.542,2.189)
        for side in (1,2,3):
            x,y,a=SIDES[side]
            with b.at(x,y,0,a):
                for k in range(8):
                    b.box('Sash',.911+k*.601,.346,3.349,.094,.216,.208,.009)
                if side!=2:
                    for xx,w,lo,*_ in sections[side]:
                        b.box('TeaBlue',xx,.222,lo-.312,w-.097,.273,.317,.013)
                        b.box('Sash',xx,.222,lo-.165,w-.046,.301,.063,.011)
                        b.box('Soil',xx,.222,lo-.124,w-.114,.228,.036)
                        for k in range(5):
                            dx=xx+(k-2)*w*.153
                            blade(b,'Basil',(dx,.244,lo-.118),(dx-.091,.128,lo+.129),.088,k*2)
                            bloom(b,(dx,.2,lo-.132),(dx+.058,.179,lo+.095+.066*cos(k*2.4)),
                                  'Berry' if k%3==0 else 'Daisy',.052,False)
    with b.section('Roof'):
        hip_roof(b,height+.115,height+1.384)
    with b.section('Dairy counter'):
        shop_light(b,height)
        with b.at(0,0,LEVEL):
            sideboard(b,3.714,1.482,2.803,.788,.917,'TeaBlue','Sash',True)
            shelving(b,3.115,5.071,1.549,1.894)
            for i in range(3):
                for k in range(3):
                    with b.at(2.683+i*.436,5.018,.135+k*.423):
                        cheese(b,.178,.12,False,'Maize' if (i+k)%3 else 'Cherry')
                        if i%2 or k==1:
                            with b.at(0,0,.12):
                                cheese(b,.178,.12,False,'Corn')
            for k in range(8):
                with b.at(2.554+.161*k,4.995,1.405):
                    bottle(b,'Milk',.973)
            for i in range(3):
                with b.at(.997,3.279+i*.658,0):
                    can(b)
            for x,r,h in [(4.588,.214,.123),(3.074,.249,.141),(3.61,.199,.121)]:
                with b.at(x,1.481,.917):
                    cheese(b,r,h,x==3.074,'Maize' if r>.2 else 'Paprika')
            with b.at(4.141,1.52,.917):
                can(b,.717)
            for k in range(2):
                with b.at(2.478+k*.171,1.404,.917):
                    bottle(b,'Milk',1.02)
    return b

def florist(b):
    height=2.911
    front=[(1.441,1.304,.591,2.509,'window'),(3,1.303,LEVEL,2.523,'open'),
           (4.559,1.304,.591,2.509,'window')]
    glass=[(1.418,1.331,.589,2.668,'window'),(3,1.313,.589,2.668,'window'),
           (4.582,1.331,.589,2.668,'window')]
    rear=[(1.451,1.299,.591,2.563,'window'),(3,1.188,LEVEL,2.461,'back'),
          (4.549,1.299,.591,2.563,'window')]
    masonry(b,('Bottle','Rail','Brick'),[front,glass,rear,glass],height,'Beam',2)
    h=3.008
    top=4.385
    slope=(top-h)/2.816
    with b.section('Gables'):
        for side in (0,2):
            x,y,a=SIDES[side]
            with b.at(x,y,0,a):
                with b.section('Glass'):
                    b.profile('Clear',[(.479,2.925),(5.521,2.925),(3,4.326)],.441,.472)
                for s in (-1,1):
                    b.beam('Bottle',(3+s*2.631,.414,2.906),(3,.414,4.332),.145,.114,.006)
                    b.beam('Brass',(3+s*2.519,.376,2.924),(3,.376,4.301),.039,.039)
                for k in range(-3,4):
                    h0=1.367-.341*abs(k)
                    b.box('Bottle',3+k*.636,.449,2.902+h0*.5,.054,.089,h0,.005)
                b.box('Bottle',3,.409,2.971,5.371,.189,.119)
                if side==0:
                    placard(b,'FLOWERS',3,.267,2.94,3.349,.516,'Bottle','Linen','Gold',.575)
                    for cx in (.698,5.302):
                        lamp_box(b,cx,2.129)
                else:
                    arch(b,'Brass',3,2.963,.675,.599,.042,.369,.067)
                    for k in range(1,6):
                        b.rod('Brass',(3,.386,2.966),(3+.64*cos(k*pi/6),.386,2.966+.556*sin(k*pi/6)),.019,6)
    with b.section('Roof'):
        for s in (-1,1):
            e=3+s*2.816
            b.profile('Clear',[(e,h-.039),(3,top-.039),(3,top),(e,h)],.213,5.787)
            for i in range(10):
                y=.246+i*.612
                b.beam('Beam',(e,y,h-.017),(3,y,top-.017),.082,.107,.004)
            for k in range(1,4):
                x=3+s*k*.705
                b.box('Rail',x,3,top-k*slope*.705, .061,5.6,.071,.004)
            b.box('Bottle',e,3,h-.081,.141,5.767,.204,.011)
            b.box('Gold',e+s*.06,3,h-.088,.043,5.76,.039,.004)
        ridgecap(b,'Rail',3,top,.124,5.876,slope,.111)
        for y in (.287,5.713):
            spire(b,3,y,top+.068)
    with b.section('Trusses'):
        for y in (1.842,4.158):
            b.box('Beam',3,y,2.839,4.893,.102,.134)
            b.box('Beam',3,y,3.555,.084,.086,1.449)
            for s in (-1,1):
                b.beam('Beam',(3+s*1.78,y,2.861),(3,y,4.209),.074,.066)
    with b.section('Potting benches'):
        with b.at(0,0,LEVEL):
            for s in (-1,1):
                x=3+s*1.895
                sideboard(b,x,3.018,.744,3.903,.84,'Bottle','Birch')
                for i in range(6):
                    with b.at(x,1.487+i*.612,.84):
                        potted(b,i+(1 if s==1 else 2),.161 if i%3 else .202,i%3!=2)
                with b.at(3+s*1.171,4.912):
                    potted(b,1,.247,True)
                with b.at(3+s*1.901,3.489,1.884):
                    potted(b,0,.138,False)
                    for k in (-1,1):
                        b.rod('Loop',(k*.136,0,.244),(0,0,.848),.009,5)
                    b.rod('Brass',(0,0,.826),(0,0,.969),.013)
                b.box('Bottle',3+s*1.901,3.659,2.831,.043,1.083,.063)
            sideboard(b,3.965,1.381,1.02,.708,.807)
            with b.at(4.197,1.438,.807):potted(b,2,.119,False)
            with b.at(3.782,1.399,.807):potted(b,3,.141,True)
            hanging(b,3,4.158,2.804,.291)
    return b

def bread_oven(b):
    # A masonry oven with a recessed arched mouth and a projecting hearth.
    b.box('Rafter',0,0,.449,1.784,1.19,.898,.032)
    b.box('LakeStone',0,-.077,.93,1.932,1.501,.143,-.016)
    b.box('Hearth',0,.184,1.252,1.717,.757,.604,.061)
    for i in (-1,1):
        b.box('Brick',i*.715,.009,1.217,.397,1.111,.482,.017)
        b.box('RedBrick',i*.729,-.563,1.21,.421,.156,.439,.009)
    b.box('Hearth',0,.115,1.667,1.662,.862,.754,.186)
    arch(b,'RedBrick',0,1.403,.931,.787,.431,-.58,1.024,16)
    arch(b,'Rafter',0,1.405,.571,.479,.073,-.659,.101,18)
    for j in range(11):
        arch(b,'Buff' if j%3 else 'RedBrick',0,1.401,.936,.795,.325,
              -.682,.142,3,j*pi/11+.009,(j+1)*pi/11-.008)
    b.box('Clay',0,.086,2.047,1.201,1.045,.328,.043)
    b.box('Brick',0,.122,2.905,.62,.651,1.568,.021)
    b.box('LakeStone',0,.122,2.355,.741,.754,.134,.018)
    for i in range(3):
        with b.at((i-1)*.319,-.464,1.001,pi/2):
            loaf(b,.817)

def bread_house_roof(b,h):
    # A vaulted tin roof between two stepped brick parapets.
    arch(b,'Slate',3,h,2.628,1.578,.114,.449,5.102,32)
    for i in range(10):
        arch(b,'Shingle',3,h,2.66,1.61,.048,.501+.55*i,.048,32)
    for s in (-1,1):
        b.box('Ridge',3+s*2.613,3,h+.104,.19,5.25,.244,.008)
    b.box('Brick',1.622,4.608,h+1.056,.621,.653,2.269,.02)
    b.box('Tin',1.622,4.608,h+1.282,.704,.731,.515,.018)
    b.box('Rafter',1.622,4.608,h+2.131,.716,.762,.122,.021)
    b.box('Buff',1.622,4.608,h+2.221,.754,.795,.124,.019)
    for s in (-1,1):
        x=1.622+s*.154
        b.turn('Clay',x,4.608,[(h+2.272,.129),(h+2.521,.103),(h+2.581,.119),(h+2.61,.119),
                               (h+2.61,.085),(h+2.472,.083)],12)
        b.turn('Hearth',x,4.608,[(h+2.478,.083),(h+2.515,.084)],12)

def bakery(b):
    height=3.71
    sections=[
        [(2.119,2.403,.756,2.679,'window',4),(4.524,1.121,LEVEL,2.627,'open')],
        [(1.434,1.022,.917,2.781,'window',2,.484),(3.071,1.096,.917,2.781,'window',2,.484),
         (4.679,.976,.917,2.781,'window',2,.484)],
        [(1.592,1.171,LEVEL,2.478,'back'),(3.061,.996,1.206,2.757,'window')],
        [(2.937,1.186,1.085,2.794,'window',2,.511),(4.646,.946,1.085,2.794,'window',2,.511)]]
    masonry(b,('OakDark','Limestone','Brick'),sections,height,'Calcite',3)
    with b.section('Gables'):
        for side in (0,2):
            x,y,a=SIDES[side]
            with b.at(x,y,0,a):
                # Real fanlight set into the stepped wall.
                y0,y1=.352,.649
                # One continuous wall outline avoids coplanar patches at the steps.
                cap=[(2.662,4.702),(2.335,4.702),(2.335,5.302),(1.906,5.302),
                     (1.906,5.604),(1.441,5.604),(1.441,5.78),(.967,5.78),(.967,5.988)]
                opening=[(3+1.438*cos(pi*j/36),3.977+.917*sin(pi*j/36)) for j in range(36,-1,-1)]
                outline=[(.338,3.971)]+opening+[(5.662,3.971)]
                outline+=[(3+d,v) for d,v in cap]+[(3-d,v) for d,v in reversed(cap)]
                b.profile('Brick',outline,y0,y1)
                b.box('Brick',3,.501,3.843,5.324,.297,.258)
                b.box('Calcite',3,.482,6.017,2.091,.441,.151,.011)
                for s in (-1,1):
                    for offset,z,w in ((2.498,4.703,.511),(2.158,5.304,.581),(1.679,5.609,.594),(1.201,5.788,.568)):
                        b.box('Calcite',3+s*offset,.487,z,w,.447,.119,.009)
                    for k in range(3):
                        b.box('RedBrick',3+s*1.841,.348,4.137+k*.231,.553,.035,.199,.006)
                fanlight(b,3,3.982,1.467,.943,.369,'OakDark',10)
                arch(b,'Limestone',3,3.98,1.568,1.056,.124,.269,.114,24)
                b.box('Calcite',3,.329,3.955,3.384,.287,.138,.009)
                b.box('Limestone',3,.315,5.394,2.85,.113,.089)
                for s in (-1,1):
                    b.rod('Corn',(3,.346,5.532),(3+s*.481,.346,5.738),.023,7)
                    for i in range(4):
                        with b.at(3+s*(.136+.094*i),.339,5.594+i*.039,ry=s*.527):
                            b.oval('Gold',0,0,0,.037,.039,.089,7,5)
    with b.section('Shop front'):
        shade(b,2.119,2.757,2.834,'Maize')
        for x in (1.474,4.526):b.box('Iron',x,.329,3.179,.102,.221,.329,.009)
        placard(b,'BREAD',3,.211,3.157,3.851,.589,'Wine','Linen','Gold',.619)
        lamp_box(b,3.644,2.497)
    with b.section('Roof'):
        bread_house_roof(b,height)
    with b.section('Bakehouse'):
        b.box('OakDark',3,1.801,3.566,4.832,.156,.177)
        hanging(b,3,1.801,3.478,.809)
        hanging(b,3.846,4.09,3.65,.91)
        b.box('OakDark',3.0,4.09,3.626,4.831,.155,.177)
        with b.at(0,0,LEVEL):
            with b.at(1.622,4.486):
                bread_oven(b)
            sideboard(b,2.085,1.319,2.589,.794,.959,'Oak','Grain',True)
            for j in range(2):
                for i in range(4):
                    if j==1 and i==2:continue
                    with b.at(1.172+i*.535,1.165+.318*j,.95898,.164*j-.049*i):
                        loaf(b,1.075)
            with b.at(3.104,1.386,.959):
                can(b,.52)
            sideboard(b,3.071,3.252,1.726,.751,.811)
            for i in range(3):
                with b.at(2.525+i*.486,3.221,.81098,pi/2):
                    loaf(b,.912)
    return b
