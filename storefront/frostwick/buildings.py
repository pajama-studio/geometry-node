"""Winter workshop. Metres in local XY, public doors face -Y."""
from props import *
from crew import *
PALETTE.update(Harvest='C8723D',Ivygreen='225850',PineGrey='78978C',Fondant='FFEBC7',RailClay='B64329',StrongBlue='315B71',Sedge='B6BA7C',
               TicketGold='E7A843',Mud='9D6148',MortarJL='E2B885',OldClay='C05232',CoalRoof='31505A',SnowCream='FFDEA9')
PALETTE.update(Drift='D9EAF0',Powder='F7FAFF',Frost='C2D9E1',ShadowFir='235449',Gingersnap='BB6038')
SHOPS={'Toy-Works':(9,'WOODEN TOYS','Brick','Ivygreen','CoalRoof'),
       'Wrap-House':(6,'RIBBONS','Putty','Crimson','ClayRed'),
       'Cocoa-Cabin':(6,'COCOA','Sedge','StrongBlue','CopperRoof')}
def clock(b):
    for s in (-1,1):
        with b.at(0,0,0,az=pi if s==1 else 0):
            axle(b,'Brass',0,0,-.015,-.095,.415,36)
            axle(b,'Ivory',0,0,-.094,-.102,.369,36)
            for i in range(12):
                with b.at(0,-.104,0,ry=TAU*i/12):b.box('Ink',0,0,.303,.029,.011,.062)
            b.rod('Smoke',(0,-.113,0),(.198,-.113,.155),.016,9)
            b.rod('Smoke',(0,-.113,0),(-.182,-.113,.053),.023,9)
            axle(b,'Apple',0,0,-.108,-.138,.035)
    b.box('Bottle',0,0,0,.56,.051,.56,.047)
    return b

def counter(b):
    b.box('PineGrey',0,0,.489,2.025,.69,.978,-.014)
    for s in (-1,1):
        b.box('Ivygreen',.508*s,-.347,.489,.956,.029,.891,-.011)
        b.box('Bottle',.508*s,-.371,.489,.756,.033,.665,-.01)
        b.box('Brass',.508*s,-.394,.493,.201,.021,.044)
    b.box('Oak',0,0,.989,2.128,.794,.091,-.012)
    b.box('Birch',0,0,1.04,2.15,.816,.033,-.012)
    return b
def tickets(b):
    b.box('OakDark',0,0,.201,1.184,.264,.402,-.012)
    for i in range(6):
        for j in range(3):
            x=(i-2.5)*.19;z=.077+j*.122
            b.box('Chamfer',x,-.135,z,.174,.06,.109,-.006)
            b.box('Brass',x,-.168,z,.064,.014,.028,-.003)
    return b
def tea(b):
    b.turn('Ivory',0,0,[(0,.071),(.01,.108),(.021,.099),(.014,.071)],18)
    b.turn('PumpBlue',0,0,[(.013,.04),(.098,.067),(.099,.06),(.085,.059)],20)
    b.turn('Tea',0,0,[(.084,.059),(.088,.059)],19)
    torus(b,'PumpBlue',.069,0,.066,.026,.006,15)
    return b
def cafe(b):
    b.turn('Ivygreen',0,0,[(0,.29),(.036,.286),(.113,.069),(.573,.052),(.681,.208)],16)
    b.turn('Pine',0,0,[(.677,.423),(.731,.433),(.747,.409)],24)
    return b
def sash(b,w,tone,wood):
    for s in (-1,1):
        b.box(wood,s*w/2,.478,1.825,.114,.314,1.644,-.007)
        b.box('Limewash',s*(w/2-.091),.517,1.835,.067,.113,1.49)
        b.box(wood,s*w*.487,.313,1.806,.053,.024,1.447)
    for z in (1.033,2.613):
        b.box(wood,0,.487,z,w+.22,.308,.131,-.01)
    b.box('Ivory',0,.417,.957,w+.309,.487,.086,-.007)
    b.box('Powder',.025,.253,1.01,w+.134,.14,.051,-.016)
    b.box('Limewash',0,.5,1.853,w-.121,.098,.062)
    b.box('Limewash',0,.5,1.833,.054,.096,1.491)
    b.box('Pane',0,.542,1.818,w-.155,.016,1.497)
    b.box('Fondant',0,.363,2.749,w+.254,.171,.118,-.007)
    b.box('Rafter',0,.394,2.702,w+.234,.097,.061)
    b.box('Ash',0,.622,.983,w+.153,.212,.093,-.009)
def wall(b,key,length,face):
    W,name,tone,wood,tile=SHOPS[key]
    end=length-.57
    front=face in (0,2)
    openings=[(length*.5,1.618,True)] if front else []
    openings+=([(1.632,1.326,False),(length-1.632,1.326,False)] if not front or W==9 else
               [(1.337,.877,False),(length-1.337,.877,False)])
    openings.sort()
    left=.57
    def fac(a,c,z,u):
        if c-a<.001:return
        b.block(tone,a,c,.361,.574,z,u)
        b.block('Wash',a+.0002,c-.0002,.573,.589,z,u)
        if tone=='Brick':
            for k in range(15):
                p=.302+k*.204
                if p<z or p+.167>u:continue
                for i in range(-1,20):
                    x=.149+(i+.5*(k%2))*.453
                    v=min(x+.419,c-.005);w=max(a+.005,x)
                    if v-w>.085 and (k*3+i*5+face)%9 in (0,1,2):b.block(('Buff','LightBrick','BrownBrick')[(i+k)%3],w,v,.345,.363,p,p+.161,.005)
        else:
            for k in range(14):
                p=.342+k*.218
                if p>z and p+.019<u:b.block('Chamfer' if tone=='Putty' else 'PineGrey',a+.001,c-.001,.347,.364,p,p+.022)
        if z<.46:
            b.block(wood,a+.001,c-.001,.322,.578,.214,.518)
            b.block('Calcite',a+.0018,c-.0018,.312,.568,.487,.545,.005)
    for x,w,door in openings:
        l=x-w/2;h=x+w/2
        fac(left,l,.22,3.334)
        fac(l,h,2.614,3.334)
        if door:
            for s in (-1,1):
                b.box(wood,x+s*w/2,.469,1.441,.136,.349,2.474,-.008)
                b.box('Gold',x+s*w/2,.302,1.099,.071,.028,.652)
                b.box('PaleWood',x+s*w/2,.45,2.579,.201,.372,.218,-.01)
            b.box(wood,x,.452,2.676,w+.285,.364,.147,-.01)
            b.box('OldOak',x,.2015,.204,w+.119,.344,.072,-.006)
            b.box('Rafter',x,.29,.089,w+.083,.214,.173)
            if front:
                b.box('Limestone',x,.173,.0605,w+.248,.341,.119,-.004)
                b.box('Granite',x,.25,.146,w+.162,.232,.06)
            for i in range(4):
                b.box('Rub',x-.372+i*.071,.132+i*.018,.2398,.185,.018,.003,.005)
        else:
            fac(l,h,.22,1.027)
            with b.at(x,0,0):sash(b,w,tone,wood)
        left=h
    fac(left,end,.22,3.334)
    b.box(wood,length/2,.456,3.23,length-.888,.269,.211,-.008)
    for i in range(round(length/.45)-2):
        if face in (0,2) and abs(.758+i*.45-length/2)<1.604:continue
        b.box(wood,.758+i*.45,.281,3.142,.091,.25,.221,-.012)
    if face==0:
        plate(b,length/2,.284,2.936,3.014 if W==9 else 2.531,.446,name,wood,'Ivory',.15)
        for side in (-1,1):
            x=length*.5+side*1.058
            b.box('Iron',x,.309,2.058,.131,.13,.427,-.009)
            b.turn('Lamp',x,.181,[(1.959,.047),(2.064,.096),(2.179,.088)],12)
            b.turn(wood,x,.181,[(2.163,.131),(2.247,.049)],12)
    if face==2:plate(b,length/2,.32,2.931,1.869,.424,'YARD',wood,'Linen',.099)
def roof(b,h,mat,main):
    W=h
    rise=2.065 if main else 1.763
    for s in (-1,1):
        a=-s*atan(rise/2.941)
        width=hypot(rise,2.941)
        with b.at(W/2,3+1.47*s,3.457+rise/2,rx=a):
            b.box('Rafter',0,0,-.081,W-.067,width+.043,.165,-.011)
            b.box(mat,0,0,.037,W-.048,width+.05,.093,-.008)
            b.box('Drift',0,0,.122,W-.109,width-.224,.126,-.028)
            b.box('Powder',0,-.044*s,.182,W-.148,width-.324,.119,-.042)
            for i in range(1,W*2):
                b.oval('Powder',.499*i-W/2,s*(width/2-.28),.151,.315,.116+.034*(i%3),.083,10,5)
            for x in (-1,1):
                b.box('Fondant',x*(W/2-.081),0,-.014,.132,width-.018,.201,-.008)
        b.box('Rafter',W/2,3+s*2.866,3.359,W-.181,.116,.214,-.008)
    b.rod('Powder',(.067,3,3.578+rise),(W-.067,3,3.578+rise),.191,16)
    for side in (-1,1):
        with b.at(.48 if side<0 else W-.48,3,0,az=pi/2):
            b.profile('Putty',[(-2.666,3.272),(2.666,3.272),(0,3.429+rise)],-.104,.104)
            for x in (-1,1):b.beam('Cedar',(0,0,3.381+rise),(x*2.57,0,3.319),.201,.231)
            b.box('Cedar',0,0,3.346+rise/2,.146,.248,rise)
    x=1.17
    b.box('RedBrick',x,3.81,3.69+rise,.481,.58,1.613,-.021)
    b.box('OakDark',x,3.81,4.448+rise,.626,.704,.146,-.018)
    b.box('Powder',x,3.81,4.54+rise,.648,.716,.072,-.029)
    for u in (-.141,.141):
        b.turn('Terracotta',x+u,3.81,[(4.541+rise,.123),(4.721+rise,.1),(4.786+rise,.12)],12)
        b.turn('Coal',x+u,3.81,[(4.785+rise,.08),(4.789+rise,.082)],12)
    if main:
        with b.at(W/2,3,3.457+rise):
            b.box('Ivygreen',0,0,.539,1.315,1.315,1.553,.045)
            for i in range(4):
                with b.at(az=pi*i/2):
                    with b.at(0,-.662,.711):clock(b)
                    b.box('Limewash',.612,.611,.58,.126,.124,1.518,-.012)
            b.box('Oak',0,0,1.315,1.645,1.645,.14,-.017)
            b.loft('CopperRoof',[[(x,y,z) for x,y in rect(w,w,.021)] for z,w in [(1.36,1.79),(2.267,.421),(2.281,.405)]])
            b.loft('Powder',[[(x,y,z) for x,y in rect(w,w,.026)] for z,w in [(1.58,1.58),(1.644,1.582),(2.38,.413)]])
            b.turn('Brass',0,0,[(2.307,.094),(2.68,.032)],14)
            with b.at(0,0,2.647,az=-.316):mini(b,0,.935)
    for side in (1,-1):
        with b.at(W/2,3+2.78*side,0,az=0 if side<0 else pi):
            for i in range(W//3):
                with b.at(1.5+i*3-W/2,0,0):
                    chain=[(j*.242,-.083,(3.281 if W==6 or i==1 else 3.104)+(.121 if W==6 or i==1 else .298)*(j/6)**2) for j in range(-6,7)]
                    b.pipe('Bough',chain,.037,8)
                    for j,(x,y,z) in enumerate(chain):
                        b.oval(['Filament','Redcoat','Gold','Lamp'][j%4],x,y-.018,z-.043,.05,.048,.064,8,6)
                        if abs(x)>1.44:b.rod('Brass',(x,y,z),(x,.225,z),.022)
def building(b,key):
    W,name,tone,wood,tile=SHOPS[key]
    main=W==9
    with b.section('Floor and piers'):
        b.box('Granite',W/2,3,.075,W-.709,5.292,.15)
        for i in range(20):
            b.box('Birch' if i%2 else 'PaleWood',W/2,.505+i*.263,.195,W-.709,.261,.09)
        for x in [.47,W-.47]:
            for y in [.47,5.53]:
                b.box(wood,x,y,1.746,.239,.239,3.172,.007)
                b.box('Calcite',x,y,.373,.299,.299,.467,.009)
                b.box('Calcite',x,y,3.172,.289,.289,.268,.007)
    for i,(x,y,w) in enumerate([(0,0,W),(W,0,6),(W,6,W),(0,6,6)]):
        with b.section(['Entrance','East wall','Yard side','West wall'][i]),b.at(x,y,0,i*pi/2):
            wall(b,key,w,i)
    with b.section('Roof'):roof(b,W,tile,main)
    with b.section('Room'):
        with b.at(1.937,3,.24,az=pi/2):
            counter(b)
            if main:
                with b.at(.299,.201,1.0565):tickets(b)
                with b.at(-.669,.078,1.0565):paintcan(b)
                with b.at(.341,-.143,1.05623):blocktoy(b)
                for j in range(5):
                    b.oval('Redcoat',-.636+.066*j,-.169+.045*sin(j),1.0565,.036,.016,.002,9)
            elif key=='Cocoa-Cabin':
                for i in range(4):
                    with b.at(-.732+.49*i,0,1.0565):tea(b)
            else:
                for i in range(3):
                    with b.at(-.656+.653*i,0,1.0565):ribbon(b,h=.196+i*.107,paper=['Holly','Cranberry','Dusk'][i])
        if main:
            for j in range(2):
                with b.at(6.86,1.913+2.156*j,.24,az=-pi/2):
                    counter(b)
                    for k in range(3):
                        with b.at(-.693+.677*k,0,1.05623):
                            if j:mini(b,k,.479)
                            else:blocktoy(b,k)
            with b.at(1.332,3.32,.24):stool(b)
        elif key=='Cocoa-Cabin':
            for i in range(2):
                with b.at(4.307,2+1.988*i,.24):
                    cafe(b)
                    with b.at(0,0,.747):tea(b)
                    with b.at(.75,0,0):stool(b)
        else:
            for j in range(4):
                with b.at(4.677,1.156+j*1.123,.24):ribbon(b,.912,.813,.38+.15*(j%3),['Ivory','Cranberry','Dusk','Holly'][j],'Redcoat' if j==0 else 'Gold')
        with b.at(W-1.6,.904,.24):
            b.box('Oak',0,0,.4,1.488,.478,.8,-.025)
            b.box('Gold',0,0,.833,1.511,.491,.084,-.01)
            for i in (-1,0,1):
                with b.at(i*.462,0,.875,az=-.445):
                    if main:mini(b,1+i,.325)
                    elif key=='Wrap-House':ribbon(b,.291,.276,.228)
                    else:tea(b)
    return b

