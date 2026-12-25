# SPDX-License-Identifier: GPL-3.0-or-later
"""One More Turn. A wind-up paddle boat on the steps beside a lake."""
import sys,os
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'town-at-work'))
from crossing import piece, pivot, key
from timeline import *
from rhythm import ease,curve as beat
from math import acos,asin,radians,exp,tan
from library import presentation
DUR=216
WORKING=Path(os.environ['EWORK'])
OUTPUT=Path(os.environ['EDIR'])
DEST=OUTPUT/'One-More-Turn'
TITLE='One-More-Turn'
BLEND=DEST/(TITLE+'.blend')
PALETTE.update(BlueAsh='9CAFAF',LakePaper='B7C4BA',BlueTile='708F91',Gravel='C5AE92',Water='6B9EA1',Swell='D8EBDE',
 Larch='D79556',Oat='FADDB2',FadedTeal='3F7376',HullRed='AE3A28',Tulip='D65A39',Tread='293A3E',Porthole='2C595D',
 BrassPin='F6C078',ToyGold='F9C054',GoldTip='F6D590',RingRed='DB5533',Salt='FAEBD1',NavyTrim='244450',Hemlock='215F5D',Greenwash='79A198',Cloud='EDF0D9',SeaFoam='C9DFD0',Gentian='8296D9')
ORIGIN=Vector((-.370,-.485,0))
HUB=Vector((.457,-.173,.216))
RADIUS=.139
TOE=.035
# Wheel surface and white racing stripes pass a glancing paw twice.
CUTS=[(40,45,93,4.0),(122,125,191,2*TAU-4.)]
def rate(c):
    a,b,z,travel=c
    # One frame of acceleration, then a free run under constant friction.
    return travel/(b-a-.5+.5*(z-b))
def stroke(f,c):
    a,b,z,travel=c
    speed=rate(c)
    if f<a:return 0.
    if f<=a+1:return .5*(f-a)**2*speed
    if f<=b:return (f-a-.5)*speed
    if f>=z:return travel
    fall=(z-f)/(z-b)
    return travel-.5*speed*(z-b)*fall*fall
def phase(f):return -sum(stroke(f,c)for c in CUTS)
def quay():
    g=col('70 | The landing')
    base=pivot(g,'Landing | Move the scenery')
    b=Builder()
    # Level limestone above the cove. The load-bearing surface is uninterrupted.
    b.box('NavyTrim',0,-.294,-.232,4.084,2.485,.163,-.039)
    b.box('Gravel',0,-.046,-.093,4.02,1.95,.186,-.024)
    b.box('Water',0,-1.264,-.148,4.018,.496,.082,-.014)
    for i in range(13):
        x=(i-6)*.305
        b.box(['Larch','Birch','Pine','Birch','Larch'][i%5],x,-1.014,-.082,.302,.121,.179,-.009)
        for s in (-1,1):
            b.oval('OakDark',x+s*.104,-1.016,.008,.008,.008,.0028,10,6)
        b.box(['Paving','Gravel','Stone'][i%3],x,.772,.006,.302,.261,.059,-.012)
    for x,y,w in [(-1.85,-1.28,.102),(-1.635,-1.234,.134),(-1.272,-1.399,.176),(-.391,-1.211,.201),(-.285,-1.28,.114),(.281,-1.398,.202),(.746,-1.283,.09),(1.41,-1.218,.128),(1.803,-1.364,.111)]:
        b.oval('Swell',x,y,-.106,w,.012,.004,22,6)
    piece(g,'Wharf | End grain and small wakes',b,base)
    for i,x in enumerate([-1.538,1.525]):
        b=Builder()
        b.box('Oak',0,0,.011,.372,.342,.022,-.005)
        disc(b,'FadedTeal',0,0,.0215,.167,.03)
        b.turn('Hemlock',0,0,[(.034,.153),(.061,.15),(.076,.105),(.205,.091),(.219,.097),(.231,.139),(.258,.139),(.270,.129)],32,True)
        for h in (.095,.139,.183):b.band('String',0,0,h,.111-(h-.10)*.077,.0224,48,10)
        for s in(-1,1):
            for t in(-1,1):disc(b,'Bronze',s*.147,t*.129,.0214,.0135,.014,10,.0025)
        # Rim and an enamel line near the top.
        b.turn('Greenwash',0,0,[(.228,.134),(.233,.141),(.242,.1415),(.245,.14)],32,False)
        q=piece(g,'Mooring '+str(i+1),b,base)
        q.location=(x,.31 if i else .14,0)
    for i,(x,y,sz) in enumerate([(-1.054,.766,.79),(1.326,.75,.94),(-1.445,.75,1.24),(.284,.751,.47)]):
        b=Builder()
        b.oval('Thyme',0,0,.015*sz,.224*sz,.119*sz,.041*sz,20,9)
        for j in range(13):
            a=(j+.35*i)*2.398
            u=.172*sz*(j/13)**.66*cos(a);v=.089*sz*(j/13)**.56*sin(a)
            h=(.092+.113*(1-j/12)+.051*sin(2*j))*sz
            blade(b,('Leaf','Thyme','Basil','Sprig')[j%4],(u,v,.017*sz),(u*1.55+.014*sz,v*1.22,h),.038*sz,a)
            if j in [2,3,7]:
                pt=(u*1.43,v*1.31,h+.041*sz)
                b.rod('Basil',(u,v,.025*sz),pt,.004*sz)
                with b.at(*pt,rx=1.,az=sin(a)):blossom(b,0,0,0,.031*sz,'Gentian'if j==3 else 'Daisy')
        obj=piece(g,'Asters '+str(i+1),b,base);obj.location=(x,y,.0345)
    return base

def boat():
    g=col('60 | Paper Moon')
    hub=pivot(g,'Paper Moon | Ground',None)
    hub.location=ORIGIN+Vector((HUB.x+.139,HUB.y+.154,0))
    b=Builder()
    b.box('OakDark',-.016,0,.016,.54,.181,.032,-.006)
    for i,x in enumerate([-.216,.183]):
        b.box('Larch',x,0,.047,.045,.188,.057,-.006)
        for side in [-1,1]:
            with b.at(x,side*.081,.065,rx=-.37*side):
                b.box('Larch',0,0,0,.042,.046,.071,-.005)
    def shape(width,lenx,cx=0):
        return [(cx+lenx*u,width*v) for u,v in [(-.94,-.53),(-.83,-.864),(-.69,-.97),(-.34,-1.),(.34,-1.),(.64,-.865),(.824,-.592),(.975,-.184),(1.,-.043),(1.,.043),(.975,.184),(.824,.592),(.64,.865),(.34,1),(-.34,1),(-.69,.97),(-.83,.864),(-.94,.53),(-.95,.31),(-.95,-.31)]]
    for color,rows in [('HullRed',[(.058,.054,.269,-.023),(.064,.081,.293,-.013),(.094,.101,.339,-.003),(.111,.105,.349,0)]),
        ('Salt',[(.110,.105,.349,0),(.133,.108,.361,.003)]),
        ('FadedTeal',[(.132,.108,.361,.003),(.181,.112,.37,.005)]),
        ('Oak',[(.18,.112,.37,.005),(.184,.117,.375,.005),(.20,.117,.375,.005),(.204,.112,.373,.005)])]:
        b.loft(color,[[(x,y,z) for x,y in shape(w,l,cx)]for z,w,l,cx in rows])
    b.slab('Oat',shape(.103,.365,.005),.202,.206)
    b.box('FadedTeal',-.139,-.103,.205,.088,.065,.121,-.009)
    b.box('Salt',.029,0,.277,.253,.184,.146,-.012)
    b.box('Porthole',.029,0,.296,.26,.191,.061,-.01)
    for i in range(5):b.box('Salt',-.092+i*.0606,0,.296,.012,.201,.069,-.002)
    for i in (-1,1):b.box('Salt',.029,i*.035,.296,.27,.011,.068,-.002)
    b.box('HullRed',.029,0,.35,.295,.221,.031,-.006)
    b.box('Tulip',.029,0,.36,.286,.214,.026,-.008)
    for s in (-1,1):
        b.rod('BrassPin',(.237,s*.062,.206),(.237,s*.062,.249),.007,12)
        b.rod('NavyTrim',(.217,s*.062,.245),(.26,s*.062,.245),.009,12)
        for i in range(2):
            with b.at(.128+i*.065,s*(.109-i*.008),.159,rx=pi/2):
                b.oval('NavyTrim',0,0,0,.018,.018,.007,18,8)
                b.band('BrassPin',0,0,-s*.006,.015,.0035,22,6)
    with b.at(.083,0,.37,ry=-.105):
        b.turn('NavyTrim',0,0,[(-.006,.044),(.012,.043),(.016,.03),(.115,.035),(.12,.041),(.134,.041)],26)
        b.turn('Tulip',0,0,[(.038,.0315),(.092,.0345)],26)
        b.turn('Salt',0,0,[(.068,.034),(.086,.035)],26)
        b.oval('Tread',0,0,.135,.032,.032,.002,24,6)
    # A pair of brass cleats, a pennant and its staff.
    with b.at(.056,0,0):
        b.rod('Oak',(-.285,0,.201),(-.302,0,.437),.0065,12)
        b.oval('ToyGold',-.302,0,.437,.011,.011,.011,14,8)
        b.profile('Tulip',[(-.303,.431),(-.399,.405),(-.298,.375)],-.005,.005)
        b.profile('Salt',[(-.332,.42),(-.349,.415),(-.349,.396),(-.332,.389)],-.0054,.0054)
    b.rod('NavyTrim',(-.139,-.104,.216),(-.139,-.185,.216),.0175,16)
    piece(g,'Paper Moon | Funnel, cabin and cradle',b,hub)
    b=Builder()
    # The shaft points into the display. The ring rests at a true 139 mm radius.
    with b.at(rx=pi/2):
        b.band('Tread',0,0,0,.127,.012,112,16)
        b.band('BrassPin',0,0,.010,.121,.006,112,12)
        b.band('Tulip',0,0,-.009,.121,.006,112,12)
        for j in range(8):
            with b.at(az=TAU*j/8):
                b.box('FadedTeal'if j%2 else 'Tulip',.076,0,0,.105,.016,.022,-.003)
                b.box(('RingRed','Salt','ToyGold','Salt')[j%4],.108,0,0,.026,.054,.025,-.004)
                if j==0:b.oval('Milk',.108,0,.0125,.005,.005,.002,10,6)
        for z0,z1,m,r in [(-.018,.016,'NavyTrim',.046),(.015,.022,'ToyGold',.04),(.021,.029,'Oak',.017)]:
            b.turn(m,0,0,[(z0,r*.96),(z0+.002,r),(z1-.002,r),(z1,r*.96)],28,True)
        b.box('BrassPin',.013,0,.022,.03,.007,.004,-.001)
    wheel=piece(g,'Paper Moon | Paddle wheel',b,hub)
    for f in range(1,DUR+2):key(wheel,f,(-.139,-.154,.216),(0,phase(f),0))
    linear(wheel)
    wheel.animation_data.action.name='Paper Moon | Friction and coast'
    wheel['Outer diameter (m)']=.278
    return hub,wheel

