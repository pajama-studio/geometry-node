"""Family Table | a tabletop neighbourhood and a board for the week."""
from maple import *
def week(b,width=1.527,height=.946):
    w=width;h=height
    b.box('Teak',0,-.03,h/2,w,.06,h,-.013)
    b.box('Ivory',0,-.066,h/2,w-.061,.019,h-.06)
    with b.at(0,-.079,h/2):
        pitch=(w-.145)/7
        for j,c in enumerate('MTWTFSS'):
            x=(j-3)*pitch
            b.box('CloudCover' if j<5 else 'Tusk',x,0,.034,pitch-.006,.008,h-.197)
            letters(b,c,x,-.007,h*.341,.068,'Cypress')
            for k in range(4):
                if (3*j+k*5)%9<5:continue
                z=.172*h-.148*h*k
                with b.at(x,-.012,z,ry=.087*sin(j+k)):
                    b.box(('Saffron','Lichen','Petra')[(k+j)%3],0,0,0,pitch*.812,.017,h*.111,-.004)
                    b.box('Ivory',0,-.009,.003,pitch*.433,.004,.013)
                    angled_disc(b,'Lido',(0,-.007,h*.042),.012,.018,9)
        b.box('Teak',0,-.051,-h*.415,w-.212,.139,.041,-.006)
        for j,c in enumerate(('Maroon','Teal','Saffron')):
            with b.at(.281-.157*j,-.064,-h*.415+.031):
                b.rod(c,(-.063,0,0),(.064,0,0),.01)
                b.rod('Ivory',(-.048,0,0),(.052,0,0),.011)
def peg(b,c='Terra',h=.166,shape=0):
    r=h*(.213+.014*shape)
    if shape==0:
        b.turn(c,0,0,[(0,r),(.032,r*1.053),(.68*h,.73*r),(.721*h,.592*r)],15,True)
    elif shape==1:
        b.turn(c,0,0,[(0,1.189*r),(.314*h,r),(.395*h,.727*r),(.623*h,.929*r),(.676*h,.567*r)],16)
        b.band('Tusk',0,0,.453*h,.787*r,.003,15)
    else:
        b.turn(c,0,0,[(0,.784*r),(.397*h,1.117*r),(.554*h,1.019*r),(.73*h,.712*r)],16,True)
    b.oval('Maple',0,0,.828*h,r*.776,r*.776,r*.784,14,7)
    for s in [-1,1]:b.oval('WalnutShade',s*r*.294,-r*.691,.852*h,.0029,.0024,.0032,7,4)
def house_block(b,c='Tusk',roof='Terra',w=.16):
    b.profile(c,[(-w/2,0),(w/2,0),(w/2,.734*w),(0,1.051*w),(-w/2,.734*w)],-.359*w,.359*w)
    b.profile(roof,[(-w*.61,w*.73),(0,w*1.154),(w*.61,w*.73),(w*.525,w*.691),(0,w*1.031),(-w*.525,w*.691)],-w*.418,w*.418)
    b.box('Walnut',-.205*w,-w*.36,.233*w,.266*w,.021,w*.466)
    b.box('Lido',.205*w,-w*.36,.49*w,.231*w,.022,.224*w)
    b.box('Walnut',.29*w,w*.196,w*.971,w*.122,w*.124,w*.336)
def mat_map(b):
    pad(b,'Lichen',0,0,.007,.856,.684,.014,.041,.004)
    outline(b,'Oatmilk',0,0,.014,.821,.651,.046,.002,3)
    b.box('PaleWillow',-.068,.019,.0145,.051,.587,.001)
    b.box('PaleWillow',.018,-.101,.0147,.717,.049,.0014)
    for j in range(4):
        with b.at((.258 if j%2 else -.244),(-.21 if j<2 else .167),.014):
            disc(b,'Tweed',0,0,0,.073,.002,21)
    ell(b,'Glaze',.281,.003,.014,.091,.058,.002)
def tree_token(b):
    disc(b,'Teak',0,0,0,.047,.022,14)
    b.rod('Teak',(0,0,.018),(0,0,.116),.013)
    for i in range(2):
        b.turn(('Cypress','Agave')[i],0,0,[(.068+.045*i,.053-.007*i),(.159+.043*i,.009)],11)
def marker_tray(b,w=.336,n=6):
    pad(b,'Maple',0,0,.013,w,.226,.026,.028,.008)
    outline(b,'Teak',0,0,.031,w-.018,.213,.025,.009,4)
    for i,c in enumerate(['Cayenne','Loquat','Saffron','Fennel','Lido','BlueInk','Heather'][:n]):
        with b.at(x=(i-(n-1)/2)*(w-.078)/(n-1),y=.008*sin(i)):
            b.rod('Tusk',(0,-.069,.038),(0,.068,.038),.012,10)
            b.rod(c,(0,.045,.038),(0,.089,.038),.014,10)
            b.rod(c,(0,-.076,.038),(0,-.059,.038),.0125,10)
def story_stack(b,c='Maroon',n=3):
    pad(b,'Walnut',0,0,.014,.418,.221,.028,.023,.008)
    for s in [-1,1]:
        b.box('Teak',.187*s,.0,.098,.032,.189,.151,-.008)
        angled_disc(b,'Brass',(.187*s,-.093,.117),.011,.01)
    with b.at(0,-.026,.026,rx=-.147):
        b.box('Walnut',0,.041,.098,.375,.03,.193)
        for j in range(n):
            b.box(('Tusk','Cameo','Euca','Terra')[j%4],0,.019-.017*j,.123,.315,.017,.223-.01*j,-.005)
        with b.at(0,.01-.017*n,.058):
            house_block(b,'Ivory',c,.114)
def notebook_open(b,w=.396,d=.265,c='Walnut',v=0):
    pad(b,c,0,0,.008,w,d,.016,.012,.005)
    for s in (-1,1):
        with b.at(s*w*.239,0,.013,ry=-s*.045):
            b.box('Ivory',0,0,.008,w*.477,d-.013,.017,-.003)
            for i in range(7):
                if v and s==1 and i<5:continue
                b.box('Reed' if i>0 else 'Saffron',-.009,d*.323-.029*i,.0164,w*(.324+.041*sin(i)),.0027 if i>0 else .008,.001)
            if v and s==1:
                disc(b,'Saffron',.041,.066,.016,.025,.001,14)
                for j,k in enumerate(('Cypress','Glaze','Storm')):
                    b.pipe(k,[(-.076+i*.014,.013-.024*j+.019*sin(i/2+j),.019) for i in range(12)],.003,6)
    b.box('Maroon',0,-.048,.024,.008,.239,.004)
def family_caddy(b):
    pad(b,'Walnut',0,0,.016,.421,.278,.032,.031,.012)
    for s in [-1,1]:
        b.box('Wicker',s*.198,0,.113,.027,.249,.205,-.009)
        b.box('Lido',0,s*.124,.081,.379,.029,.119,-.006)
    b.rod('Brass',(-.205,0,.192),(.205,0,.192),.013)
    for j,m in enumerate(('Glaze','Petra','CornSilk','Tusk','Maroon','Cypress')):
        with b.at((j%3-1)*.114,.059 if j<3 else -.059,.092,ry=.118*sin(j*2.1)):
            pad(b,m,0,0,0,.103,.083,.169+.027*cos(j),.014,.004)
def crayons(b,c='Teak',n=5):
    for j in range(n):
        with b.at(x=.029*(j-(n-1)/2),y=.017*sin(1.73*j),z=.012,az=.077*cos(j),rx=-pi/2):
            mat=('Pimento','Saffron','Agave','Canal','Crocus','Cypress','Honey')[j]
            b.turn(mat,0,0,[(-.068,.011),(.049,.011),(.067,.004)],10)
            disc(b,'Tusk',0,0,-.051,.012,.087,10)
            b.band(mat,0,0,-.016,.012,.001,11)
def robin_set():
    s=room_set(3)
    p=s.piece;on=s.on
    p('Path-Rug','Rug','A family-size rug with knotted ends.',study_rug,(0,-.113),4.252,3.956,'Twill','Canal','Terra',6)
    t=p('Round-Robin','Table','Generous round activity table at 715 mm.',roundtable,(0,-.041,.016),1.743,.715,'Maple',0,'Teak')
    a=p('Fanback','Seating','A wooden chair with a fan of spindles.',meeting,(-1.381,-.113,.016,77),'Teak','Lido',0,.659,.983)
    r=p('High-Crossbar','Seating','Open cross back and ochre cushion.',meeting,(1.402,-.102,.016,-82),'Walnut','Butterscotch',2,.691,.952)
    k=p('Patch-Chair','Seating','A deep padded back with a light welt.',meeting,(0,1.294,.016,4),'Cypress','Tweed',1,.676,1.047)
    person(s,0,on(a),'Parent with one hand open over the table.')
    person(s,1,on(r),'Young person in a hooded sweater.')
    person(s,2,on(k),'Group host making a raised-hand gesture.')
    p('Village-Board','Activity','Portable tabletop map with a pond and four circles.',mat_map,on(t,0,.003,.715))
    for q,(code,x,y,c,h,f) in enumerate([('Tall-Peg',-.169,.089,'Cypress',.182,0),('Skirt-Peg',.045,.164,'Maroon',.166,1),('Round-Peg',-.161,-.193,'Turmeric',.139,2)]):
        p(code,'Activity','Turned tabletop figure, with two painted eyes.',peg,on(t,x,y,.731,25*q),c,h,f)
    p('Pocket-House','Activity','Small wooden house with a tiled red roof.',house_block,on(t,.236,.177,.731,-12))
    p('Pine-Counter','Activity','A little pine tree playing piece.',tree_token,on(t,-.313,.231,.731))
    p('Swap-Crayons','Activity','Five loose crayons and paper sleeves.',crayons,on(t,-.355,-.474,.715,-37))
    p('Robin-Sketchbook','Books','Open notebook with an abstract landscape sketch.',notebook_open,on(t,.119,-.527,.715,-9),.394,.249,'Lido',1)
    p('Small-Flowers-Card','Activity','Single floral prompt card.',cue_card,on(t,.555,.039,.715,72),'Terra',3)
    p('Wave-Card','Activity','Single wave prompt card.',cue_card,on(t,-.601,.054,.715,-77),'Canal',4)
    p('Marker-Tray','Activity','Trays of six colour-coded markers.',marker_tray,on(t,-.115,.55,.715,7))
    s.wall('Week-by-Week','Seven removable-style colour note columns.',week,(-2.82,.011,1.137,90),1.857,1.142)
    s.wall('Robin-Art','Painted rainbow in a maple frame.',wall_art,(2.138,2.82,1.184),.947,.89,1,'Maple')
    s.wall('Family-Leaves','A small paper botanical print.',wall_art,(-2.053,2.82,1.277),.89,1.176,2,'Cypress')
    s.wall('Kite-Garland','A hanging arrangement of coloured shapes.',mobile,(-2.82,-1.75,1.316,90),.838,.985,'Teak',5)
    c=p('Eight-Cubbies','Storage','Cubby shelf with a separate stock layer. Top at 890 mm.',shelving,(.025,2.322),2.821,.409,.89,'Teak','Lido',6,2,4,'books',3)
    p('File-Caddy','Office','Handled carry box of exercise packs.',family_caddy,on(c,-1.001,-.038,.89))
    p('Robin-Story-Rack','Books','Display for three picture books.',story_stack,on(c,.859,-.012,.89,-4),'Pimento',3)
    p('Stack-of-Four','Books','Four illustrated book spines.',stack,on(c,.303,.038,.89,4),('Saffron','Lapis','Cayenne','Tusk'),.317,.234,.035)
    p('Small-Timer','Time','Pine green counter dial.',dial,on(c,-.223,-.043,.89,0),.167,'Cypress',5)
    p('Wing-Lamp','Light','A dome on a tripod stand.',talllamp,(-2.366,2.301),1,'Brass','Lido',1.593,.298,lights=((0,0,1.273,15),))
    p('Family-Palm','Plant','Tall potted palm with wide leaves.',plant,(2.182,2.11),6,1.452,'Tusk','Agave',168)
    d=p('Spare-Bench','Seating','Split pad bench for extra family members.',bench,(-2.444,-.654,0,90),1.866,.469,.455,'Beech','Lido',1)
    p('Dotty-Pillow','Textile','Spotted pillow with scalloped sides.',cushion,on(d,-.448,0,.455,-6),'Tweed','Cream',.445,.371,.172,2)
    p('Family-Satchel','Personal','Canvas project bag with colourful file dividers.',pouch,on(d,.504,-.017,.455,4),'Terra','Cypress',1.14,True)
    p('Robin-Lidded-Box','Storage','Square basket with tab and lid.',woven_bin,(-2.36,1.003),.467,.447,.417,True,'TeaLeaf','ReedLight')
    p('Round-Robin-Plant','Plant','Ceramic pot and small fleshy leaves.',plant,(-2.36,1.003,.448),2,.753,'Tusk','Dill',106)
    v=p('Story-Shelf','Storage','Low book rack against the entrance wall.',shelving,(-1.617,-2.486,0,180),1.753,.355,.801,'Teak','Canal',7,2,3,'books',67)
    p('Robin-Audio','Sound','Small wooden speaker.',mini_speaker,on(v,.391,0,.801,8),'Canal',.336,2)
    p('One-more-Story','Books','A notebook with a gold elastic.',notebook,on(v,-.023,-.011,.801,8),'Pimento',.217,.18,True)
    s.put('Pine-Counter',on(v,-.48,.024,.801))
    p('Robin-Stool','Seating','Round extra seat with a solid beech plinth.',ottoman,(2.435,-1.243), 'Lido','Twill',.559,.44,2)
    return s
def mini_speaker(b,m='Walnut',h=.329,n=2):
    pad(b,m,0,0,h/2,.178,.167,h,.026,.014)
    for k in range(n):
        z=(k+.5)*h/n;r=min(.076,h/n*.423)
        angled_disc(b,'WalnutShade',(0,-.078,z),r,.016,21)
        angled_disc(b,'Tweed',(0,-.092,z),r*.79,.006,20)
        angled_disc(b,m,(0,-.098,z),r*.346,.007,20)
PALETTE['Teal']='337F79'
robin=robin_set()
