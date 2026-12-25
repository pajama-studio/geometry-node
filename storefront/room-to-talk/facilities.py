"""Shared equipment, visitor amenities and wayfinding."""
from garden import *
def lantern(b,var=0):
    if var==0:
        disc(b,'Charcoal',0,0,0,.177,.095,16)
        b.turn('Cypress',0,0,[(.084,.111),(.402,.083),(.476,.064),(.52,.045),(2.04,.036),(2.117,.097)],13)
        for h in [.186,.453,1.707,1.962]:b.band('Brass',0,0,h,.091 if h<.3 else .064 if h<.6 else .044,.009)
        b.turn('Lamp',0,0,[(2.084,.103),(2.499,.206)],6)
        for u,v in ring(6):b.beam('Inkwood',(u*.108,v*.108,2.081),(u*.208,v*.208,2.501),.021,.019,.003)
        b.turn('Cypress',0,0,[(2.49,.259),(2.551,.254),(2.727,.049)],6)
        b.oval('Brass',0,0,2.748,.061,.061,.063)
    elif var==1:
        pad(b,'Walnut',0,0,.347,.192,.192,.694,.039,.019)
        pad(b,'Cypress',0,0,.097,.206,.206,.194,.046,.017)
        pad(b,'Lamp',0,0,.613,.21,.21,.107,.047,.013)
        pad(b,'Teak',0,0,.699,.223,.223,.059,.043,.014)
    else:
        b.rod('Inkwood',(0,0,0),(0,0,1.309),.046,13)
        disc(b,'Inkwood',0,0,0,.137,.046,18)
        b.oval('Lamp',0,0,1.404,.165,.165,.179,19)
        b.turn('Teak',0,0,[(1.54,.198),(1.577,.176),(1.627,.057)],20)
def fountain(b):
    b.turn('Travertine',0,0,[(0,.821),(.05,.936),(.149,.918),(.277,.989),(.308,.988),(.32,.866),(.109,.856)],36)
    disc(b,'LakeWater',0,0,.097,.883,.164,36)
    for r in [.563,.68,.75]:b.band('Pool',0,0,.262,r,.005,33)
    b.turn('Teak',0,0,[(.123,.219),(.286,.16),(.589,.121),(.789,.231)],19)
    b.turn('Patina',0,0,[(.74,.132),(.821,.379),(.938,.514),(.973,.517),(.977,.471),(.872,.24)],25)
    disc(b,'Pond',0,0,.891,.432,.044,27)
    disc(b,'Brass',0,0,.935,.047,.061,13)
    for i in range(7):
        with b.at(az=i*TAU/7):
            b.pipe('Pane',[(.009*k*k,0,.995+.059*k-.009*k*k) for k in range(9)],.011,7)
            b.pipe('Pane',[(.464,0,.933),(.501,0,.983),(.543,0,.949),(.74,0,.264)],.014)
def sundial(b):
    disc(b,'Tweed',0,0,0,.334,.066,12)
    b.turn('Travertine',0,0,[(.042,.269),(.189,.213),(.237,.138),(.778,.114),(.832,.22),(.906,.224)],12)
    disc(b,'Patina',0,0,.901,.318,.056,28)
    for i in range(12):
        with b.at(az=i*pi/6):b.box('Brass',0,.25,.959,.014,.078,.011)
    b.profile('Brass',[(-.086,.958),(.216,.958),(-.086,1.18)],-.019,.019)
def birdhouse(b):
    disc(b,'Travertine',0,0,0,.197,.087,13)
    b.box('Walnut',0,0,.674,.11,.11,1.303,-.011)
    b.box('Teak',0,0,1.303,.598,.437,.048,-.008)
    b.profile('Twill',[(-.207,1.302),(.207,1.302),(.207,1.677),(0,1.859),(-.207,1.677)],-.172,.172)
    for s in [-1,1]:b.beam('Cayenne',(s*.267,0,1.654),(0,0,1.876),.486,.056,.009)
    angled_disc(b,'WalnutShade',(0,-.171,1.544),.079,.018)
    b.rod('Teak',(0,-.149,1.427),(0,-.301,1.427),.016)
def bin_b(b):
    disc(b,'Charcoal',0,0,0,.245,.067,18)
    disc(b,'WalnutShade',0,0,.059,.218,.708,21)
    for u,v in ring(18):
        with b.at(.224*u,.224*v,0,az=atan2(v,u)):
            b.box('Teak',0,0,.416,.039,.069,.692,-.009)
    for z in [.113,.693]:b.band('Cypress',0,0,z,.245,.021,25)
    disc(b,'Cypress',0,0,.747,.262,.043,26)
    for s in [-1,1]:b.box('Inkwood',.203*s,0,.851,.032,.041,.137)
    b.turn('Cypress',0,0,[(.913,.264),(.964,.253),(1.013,.128)],22)
def cycle(b):
    for x in (-.524,.521):
        with b.at(x,0,.341,rx=pi/2):
            b.band('Charcoal',0,0,0,.316,.025,32,8)
            b.band('Tin',0,0,0,.293,.009,30)
            for u,v in ring(13):b.rod('Pewter',(0,0,0),(.29*u,.29*v,0),.003,5)
            disc(b,'Brass',0,0,-.047,.038,.094,14)
    for p,q in [((-.524,.341),(-.041,.31)),((-.524,.341),(-.168,.728)),((-.041,.31),(-.181,.909)),((-.162,.722),(.37,.739)),((-.046,.316),(.387,.643)),((.52,.341),(.31,.959))]:
        b.rod('Lido',(p[0],0,p[1]),(q[0],0,q[1]),.022,9)
    with b.at(-.041,0,.315,rx=pi/2):disc(b,'Steel',0,0,-.04,.093,.071,21)
    b.oval('Walnut',-.176,0,.927,.136,.077,.031,16,7)
    b.pipe('Charcoal',[(.252,-.37,.98),(.36,-.23,.985),(.309,0,.946),(.36,.218,.986),(.252,.37,.98)],.014)
    for s in [-1,1]:
        b.rod('Leather',(.262,.36*s,.98),(.32,.283*s,.982),.018)
        b.rod('Pewter',(-.048,0,.318),(-.074,s*.092,.318+.103*s),.012)
        b.box('Charcoal',-.074,s*.108,.318+s*.103,.121,.073,.017,-.005)
    b.beam('Charcoal',(-.13,0,.348),(-.237,-.19,.008),.015,.013,.002)
    with b.at(x=.552,z=.649):
        pad(b,'Wicker',0,0,.135,.276,.37,.27,.067,.017)
        for j in range(4):outline(b,'Tweed',0,0,.055+.054*j,.28,.372,.058,.009,3)
        b.rod('Pewter',(-.144,0,.117),(-.216,0,.117),.012)
def stand(b):
    for s in (-1,1):
        disc(b,'Teak',s*.436,0,0,.094,.053,15)
    b.pipe('Ironwork',[(-.436,0,.025),(-.436,0,.749),(-.368,0,.805),(.36,0,.805),(.436,0,.741),(.436,0,.025)],.034,12)
    b.rod('Steel',(-.439,0,.408),(.437,0,.408),.022,10)
def marker_post(b):
    pad(b,'Travertine',0,0,.112,.291,.293,.224,.039,.013)
    b.box('Walnut',0,0,1.151,.107,.11,2.29,-.009)
    b.oval('Brass',0,0,2.318,.092,.092,.089,14)
    for j,(label,c) in enumerate([('GARDEN','Cypress'),('WELCOME','Maroon'),('EXIT','Canal')]):
        z=2.003-j*.238
        s=(-1)**j
        b.profile(c,[(-s*.492,z-.097),(s*.39,z-.097),(s*.519,z),(s*.39,z+.097),(-s*.492,z+.097)],-.117,-.043)
        letters(b,label,0,-.122,z,.099,'Tusk')
def patio_chair(b):
    for s in [-1,1]:
        x=s*.225
        b.pipe('Cypress',[(x,-.242,0),(x,-.242,.042),(x,.16,.35),(x,.244,.883)],.019,10)
        b.pipe('Cypress',[(x,.242,0),(x,.242,.041),(x,-.222,.411)],.019,10)
        b.rod('Brass',(x-.031,0,.223),(x+.031,0,.223),.015)
        b.box('Cypress',x,0,.396,.039,.431,.045,-.005)
    for k in range(5):b.box('Maple',0,(k-2)*.087,.432,.535,.077,.046,-.009)
    for k in range(3):b.box('Maple',0,.184+.021*k,.644+.093*k,.526,.051,.08,-.011)
def bistro(b):
    disc(b,'Cypress',0,0,0,.265,.042,18)
    b.turn('Cypress',0,0,[(.038,.203),(.122,.073),(.635,.04),(.697,.16)],18)
    disc(b,'Teak',0,0,.69,.451,.057,30)
    disc(b,'Tusk',0,0,.747,.427,.012,28)
    for j in range(12):
        with b.at(az=j*pi/6):b.box('Terra',0,.376,.759,.042,.043,.005,.006)
def retreat_sign(b):
    for s in [-1,1]:
        pad(b,'Teak',s*.629,0,.851,.097,.115,1.702,.024,.009)
        pad(b,'Travertine',s*.629,0,.113,.265,.262,.226,.047,.013)
    pad(b,'Cypress',0,0,1.193,1.33,.094,.911,.023,.013)
    letters(b,'ROOM TO TALK',0,-.052,1.463,.107,'Ivory')
    letters(b,'GARDEN',0,-.054,1.165,.136,'Tusk',.786,.07,.422)
    letters(b,'PRACTICE',0,-.054,.963,.123,'Tusk',.713,.062,.357)
    b.box('Teak',0,0,1.693,1.519,.256,.084,-.012)
def directory(b):
    pad(b,'Teak',0,0,.042,.934,.479,.084,.057,.012)
    for s in (-1,1):b.rod('Brass',(.293*s,0,.079),(.293*s,0,1.771),.029,12)
    pad(b,'Inkwood',0,0,1.337,1.014,.093,1.271,.041,.013)
    letters(b,'ROOMS',0,-.05,1.804,.091,'Tusk')
    for j in range(8):
        z=1.641-j*.117
        label=SCHEMES[j][5]
        b.box('Tusk',0,-.057,z,.844,.024,.101,-.006)
        angled_disc(b,SCHEMES[j][1],(-.357,-.068,z),.039,.011,12)
        letters(b,str(j+1),-.357,-.079,z,.043,'Cream')
        letters(b,label,.021,-.07,z,.057,'Inkwood',.731,.074,.491)
def meeting_pod(b):
    lounge(b,'Lido','Canal','Teak',6,1.631,.792,1.39,2)
    for s in [-1,1]:
        pad(b,'Canal',s*.766,.067,.907,.096,.693,1.082,.045,.026,'Tweed')
    pad(b,'Canal',0,.336,1.371,1.627,.102,.182,.036,.026)
def quiet_desk(b):
    desk(b,1.812,.744,.736,'Teak','Fig',0)
    pad(b,'Fig',0,.348,.986,1.814,.072,.538,.026,.011)
    for s in [-1,1]:
        pad(b,'Fig',.877*s,.046,.956,.066,.593,.481,.027,.013)
        b.box('Tweed',.636*s,.297,1.041,.265,.032,.182,-.004)
def callseat(b):
    meeting(b,'Teak','Pond',1,.667,.911)
    for s in [-1,1]:
        x=s*.311
        b.pipe('Teak',[(x,-.195,.388),(x,-.193,.617),(x,-.161,.661),(x,.238,.661)],.024)
def deskbeam(b):
    pad(b,'Cypress',0,0,.027,.328,.24,.054,.039,.011)
    b.pipe('Brass',[(0,.018,.045),(0,.052,.269),(.034,.063,.423),(.033,-.027,.491)],.016,11)
    with b.at(.033,-.032,.413,az=.151):
        b.turn('Cypress',0,0,[(0,.167),(.051,.149),(.091,.082),(.115,.036)],23)
        b.oval('Lamp',0,0,.005,.048,.048,.054,14)
def handrail(b):
    for x in [-1.386,0,1.386]:
        disc(b,'Charcoal',x,0,0,.063,.026)
        b.rod('Inkwood',(x,0,.026),(x,0,.957),.026)
    for z in [.257,.516,.776]:b.rod('Ironwork',(-1.381,0,z),(1.381,0,z),.016)
    pad(b,'Teak',0,0,.967,2.913,.085,.071,.037,.016)
def corkboard(b):
    pad(b,'Cypress',0,0,.04,1.334,.573,.08,.063,.011)
    for x in [-.552,.552]:b.rod('Walnut',(x,0,.067),(x,0,1.85),.041)
    b.box('Teak',0,0,1.333,1.345,.111,1.094,-.008)
    b.box('Tweed',0,-.063,1.331,1.259,.034,1.005,-.017)
    letters(b,'WORKSHOPS',0,-.086,1.699,.087,'Inkwood')
    for j in range(5):
        with b.at(x=-.4+(j%3)*.411+.156*(j//3),y=-.081,z=1.396-.339*(j//3),ry=.102*sin(j*2.7)):
            b.box('Tusk',0,0,0,.324,.015,.28,-.006)
            angled_disc(b,'Lido' if j%2 else 'Terra',(0,-.007,.022),.056,.016,16)
            for k in range(2):b.box('Walnut',0,-.01,-.074-.027*k,.193-.036*k,.006,.008)
            angled_disc(b,'Maroon',(0,-.006,.111),.014,.018)
def padded_pod(b):
    for s in [-1,1]:
        with b.at(.633*s,.016):
            pad(b,'Walnut',0,0,.024,.211,.513,.048,.039,.011)
            b.rod('Walnut',(0,0,.031),(0,0,1.883),.039)
    for i in range(6):
        pad(b,('Terra','Twill','Canal','Lido','Cypress','ReedLight')[i],0,0,.618+i*.249,1.429,.103,.242,.016,.028)
    outline(b,'Walnut',0,0,.521,1.434,.13,.03,.011)
def voice_podium(b):
    pad(b,'Walnut',0,0,.027,.669,.493,.054,.041,.011)
    pad(b,'Teak',0,0,.568,.398,.29,1.114,.061,.011)
    b.box('Cypress',0,-.149,.677,.351,.032,.674,-.007)
    with b.at(z=1.082,rx=-.163):pad(b,'Walnut',0,0,0,.731,.466,.071,.063,.011)
    angled_disc(b,'Tusk',(0,-.162,.774),.102,.027,23)
    b.rod('Brass',(-.279,-.153,1.047),(-.269,-.065,1.352),.009)
    b.oval('Iron',-.266,-.051,1.366,.022,.028,.031)


def planter_wall(b):
    b.box('Teak',0,-.171,.25,1.986,.332,.27,-.014)
    for i in range(15):b.box('Cypress',.127*(i-7),-.333,.242,.104,.029,.22,-.006)
    for s in [-1,1]:b.beam('Walnut',(.635*s,-.02,.023),(.635*s,-.281,.151),.057,.064,.007)
    b.box('Mulch',0,-.164,.388,1.919,.28,.015)
    for i in range(12):
        x=(i-5.5)*.149
        b.oval(('Vine','LeafMid','Fennel')[i%3],x,-.197,.417,.134,.147,.127+.039*sin(i*3.335),10,6)
        b.rod('Vine',(x,-.186,.401),(x,-.271,.533+.041*cos(i*2.76)),.009,6)
        blossom(b,x,-.271,.533+.041*cos(i*2.76),.064,('Pimento','Tusk','CornSilk')[i%3],i*1.7)
def louver(b):
    for s in [-1,1]:
        b.box('Walnut',s*1.202,-.042,.198,.084,.084,.396,-.008)
        b.beam('Walnut',(s*1.202,-.048,.074),(s*1.202,-.584,.359),.063,.053,.005)
        b.beam('Walnut',(s*1.202,-.048,.371),(s*1.202,-.608,.33),.063,.044,.005)
    for i in range(6):b.box('Teak',0,-.069-i*.1,.406-.011*i,2.979,.089,.044,-.003)
def harp(b):
    pad(b,'Walnut',0,0,.042,.57,.306,.084,.03,.007)
    b.profile('Teak',[(-.263,.071),(-.153,.071),(.173,.736),(.073,.718)],-.072,.072)
    b.pipe('Cherrywood',[(.211,0,.088),(.199,0,.709),(.133,0,.756),(-.095,0,.663),(-.231,0,.702)],.038,12)
    for i in range(10):
        x=-.184+.037*i
        z=.14+i*.064
        b.rod('Brass',(x,0,z),(x,0,.671+.049*cos(i*.634+.887)),.003,6)
    b.rod('Walnut',(.187,0,.75),(.12,0,.731),.047)
def ladder(b):
    for s in [-1,1]:
        b.beam('Teak',(.347*s,-.191,.01),(.347*s,.106,1.758),.057,.051,.009)
        disc(b,'Charcoal',.347*s,-.192,0,.047,.026,12)
    for i in range(5):b.rod('Beech',(-.342,-.143+i*.055,.316+i*.321),(.342,-.143+i*.055,.316+i*.321),.022)
    for i,c in enumerate(['Lido','Petra','Tweed']):
        x=-.143+.055*(2+i)
        z=.316+(2+i)*.321
        pad(b,c,.0,x-.046,z-.111,.536,.081,.311,.037,.019)
        for s in (-1,1):b.box('Tusk',.21*s,x-.089,z-.111,.021,.006,.286,-.002)
def entrymat(b):
    pad(b,'Jute',0,0,.008,1.381,.78,.016,.041,.004)
    outline(b,'Walnut',0,0,.016,1.277,.676,.032,.004)
    letters_floor(b,'HELLO',.197,'Cypress')
def letters_floor(b,text,height,c):
    with b.at(z=.023,rx=pi/2):letters(b,text,0,0,0,height,c,.849,.056,.51)
def tea_island(b):
    pad(b,'Cypress',0,0,.43,1.486,.654,.86,.166,.021)
    for s in (-1,1):
        for j in range(14):b.box('Reed',.078*(j-6.5),s*.326,.434,.028,.026,.753,-.006)
    pad(b,'Teak',0,0,.869,1.536,.717,.064,.139,.018)
def wheel_easel(b):
    pad(b,'Teak',0,0,.031,.593,.387,.062,.041,.014)
    b.box('Teak',0,.066,.624,.081,.075,1.213,-.008)
    with b.at(0,.05,1.119,rx=pi/2):
        disc(b,'Walnut',0,0,0,.467,.061,32)
        for j,c in enumerate(['Cayenne','OrangePeel','Saffron','Lichen','Teal','Lido','Storm','Heather']):
            pts=[(.441*cos(j*pi/4+i*pi/32),.441*sin(j*pi/4+i*pi/32)) for i in range(9)]
            b.slab(c,[(0,0)]+pts,.06,.068)
            with b.at(az=(j+.5)*pi/4):disc(b,'Ivory',.326,0,.068,.049,.004,15)
        b.rod('Ivory',(0,0,.086),(-.213,.278,.086),.018,11)
        disc(b,'Brass',0,0,.067,.072,.044,19)
for i,k in enumerate(('Aisle-Lantern','Path-Bollard','Orb-Lamp')):
    z=[2.282,.663,1.461][i]
    putkit(k,'Light',['Tall lantern on a metal shaft.','Low timber marker with a luminous band.','Short globe lamp with a cap.'][i],lantern,i,lights=((.173,-.114,z,13),))
putkit('Willow-Fountain','Garden','Two levels of still water with sculpted arcs.',fountain)
putkit('Sun-Dial','Garden','A brass and patina dial on a stone base.',sundial)
putkit('Bird-Box','Garden','A little bird box on a post.',birdhouse)
putkit('Litter-Bin','Garden','Slatted street bin with hood.',bin_b)
putkit('Staff-Bicycle','Travel','Static bicycle with basket, pedals and kickstand.',cycle)
putkit('U-Rack','Travel','Simple steel bicycle stand.',stand)
putkit('Garden-Post','Sign','Double-sided arrow shapes. Painted direction labels on the front.',marker_post)
putkit('Patio-Fold','Seating','Folding-style outdoor cafe chair.',patio_chair)
putkit('Bistro','Table','Circular cafe table with a ceramic insert.',bistro)
putkit('Garden-Sign','Sign','Free-standing Garden Practice sign.',retreat_sign)
putkit('Rooms-Directory','Sign','Colour-coded names and numbers for the eight rooms.',directory)
putkit('Acoustic-Seat','Seating','Two-place sofa with a sheltered back and side panels.',meeting_pod)
putkit('Study-Carrel','Table','An enclosed writing station with a 736 mm surface.',quiet_desk)
putkit('Focus-Chair','Seating','Padded back, curved wooden arms.',callseat)
putkit('Library-Lamp','Light','Green reading lamp with a brass arm.',deskbeam,lights=((0,-.04,.358,4),))
putkit('Gallery-Rail','Structure','Free-standing rail, just under three metres.',handrail)
putkit('Workshop-Board','Sign','Floor notice board with five illustrated flyers.',corkboard)
putkit('Felt-Divider','Storage','Low, padded free-standing screen.',padded_pod)
putkit('Lectern','Table','Inclined podium with a built-in microphone.',voice_podium)
putkit('Window-Box','Wall','Flower box for the rear window. Face outwards.',planter_wall,anchor='Rear of bracket, lower edge')
putkit('Sun-Louvres','Wall','Timber window canopy with six blades.',louver,anchor='Wall at bottom of bracket')
putkit('Little-Harp','Activity','Small wooden instrument with ten brass strings.',harp)
putkit('Throw-Ladder','Storage','Three throws folded over a leaning rail.',ladder)
putkit('Hello-Mat','Rug','Welcome mat with raised lettering.',entrymat)
putkit('Coffee-Island','Table','Rounded refreshment counter. Top at 901 mm.',tea_island)
putkit('Colour-Wheel','Activity','Eight-colour disc with pointer on a classroom stand.',wheel_easel)
assert Counter(a.set for a in PARTS.values())==Counter({'Kit':80,**{k:40 for k in THEMES}}),Counter(a.set for a in PARTS.values())

