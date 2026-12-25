"""Painted objects and props for a miniature practice."""
from figures import *
def bench(b,w=1.306,d=.482,h=.455,m='Cherrywood',linen='Twill',variant=0):
    feet(b,w-.061,d-.062,h-.081,m,.032,.048,.036,variant%2)
    pad(b,m,0,0,h-.108,w,d,.052,.024,.008)
    if variant==0:pad(b,linen,0,0,h-.043,w-.024,d-.021,.086,.051,.027,'Ivory')
    elif variant==1:
        for i in (-1,1):pad(b,linen,i*w*.246,0,h-.043,w*.483,d-.029,.086,.064,.033,'Oatmilk')
        b.box(m,0,0,.171,w-.118,.026,.046,-.005)
        for t in [-1,1]:b.box(m,t*(w/2-.078),0,.171,.042,d-.083,.045,-.005)
    else:
        for i in range(6):b.box(linen,0,(i-2.5)*d/6,h-.046,w-.012,d/6-.013,.092,-.013)
        for s in (-1,1):
            with b.at(0,.46*d,.724+.127*s,rx=-.141):pad(b,m,0,0,0,w-.035,.069,.127,.022,.012)
            b.beam(m,(s*(w*.5-.113),.3*d,.339),(s*(w*.5-.113),.55*d,.918),.051,.059,.006)
def radio(b):
    pad(b,'Teak',0,0,.142,.398,.178,.263,.037,.021)
    for s in (-1,1):disc(b,'Brass',s*.142,0,0,.031,.017)
    b.box('Inkwood',0,-.088,.141,.361,.017,.198,-.013)
    for i in range(13):b.box('Jute',-.15+.013*i,-.099,.141,.006,.008,.148,-.002)
    for j in range(2):
        x=.066+j*.069
        angled_disc(b,'Brass',(x,-.0955,.098),.029,.018,22)
        b.box('Inkwood',x,-.113,.11,.002,.004,.021)
    b.box('Oatmilk',.096,-.097,.182,.132,.009,.044,-.004)
    for i in range(8):
        b.box('Walnut',.041+i*.015,-.103,.191,.002,.004,.016-.006*(i%2))
    b.box('Pimento',.085,-.103,.178,.004,.005,.027)
    b.pipe('WalnutShade',[(-.137,0,.268),(-.134,.005,.304),(-.101,.005,.332),(.097,.005,.332),(.132,0,.304),(.133,0,.268)],.012,8)
def dial(b,r=.114,c='Cypress',icon=0):
    pad(b,c,0,0,.019,r*1.51,r,.038,.04,.007)
    with b.at(0,.049,r+.031,rx=pi/2):
        disc(b,c,0,0,0,r,.096)
        disc(b,'Oatmilk',0,0,.096,r*.867,.007)
        if icon:
            a0=.256+icon*.552
            b.slab('Pimento',[(0,0)]+[(.69*r*sin(a0*i/15),.69*r*cos(a0*i/15)) for i in range(16)],.103,.105)
            for i in range(30):
                with b.at(az=i*TAU/30):b.box('Walnut',0,r*.773,.105,.003,.014 if i%5==0 else .007,.006)
            b.rod('Walnut',(0,0,.108),(.714*r*sin(a0),.714*r*cos(a0),.108),.003,6)
        else:
            for i in range(12):
                with b.at(az=i*pi/6):b.box('Maroon' if i%3==0 else 'Walnut',0,.72*r,.105,.008,.016,.007)
            for a,k in [(.436,.65),(-1.9,.48)]:b.rod('Inkwood',(0,0,.111),(k*r*sin(a),k*r*cos(a),.111),.005)
        disc(b,'Brass',0,0,.102,r*.112,.021,18)
def sand_timer(b,h=.292,wood='Walnut',sand='Saffron',variant=0):
    R=h*.285
    for z in [0,h-.021]:disc(b,wood,0,0,z,R,.021,24)
    for u,v in ring(3+variant):b.rod('Brass',(u*R*.86,v*R*.86,.018),(u*R*.86,v*R*.86,h-.018),.005,9)
    def turn(c,levels):b.turn(c,0,0,[(z*h,r*R) for z,r in levels],22,True)
    turn('Clear',[(.061,.582),(.118,.68),(.231,.615),(.419,.273),(.473,.132),(.512,.112),(.572,.207),(.791,.631),(.882,.659),(.94,.548)])
    turn(sand,[(.076,.531),(.143,.585),(.215,.558),(.269,.33),(.341,.041)])
    turn(sand,[(.496,.067),(.571,.148),(.656,.341),(.728,.423)])
    b.rod(sand,(0,0,h*.299),(0,0,h*.537),.0017,5)
def pouch(b,c='Leather',m='WalnutShade',size=1,zipper=False):
    with b.at(matrix=Matrix.Scale(size,4)):
        pad(b,c,0,0,.139,.376,.165,.278,.057,.034)
        for s in [-1,1]:
            with b.at(0,.082*s):
                b.pipe(m,[(-.079,0,.204),(-.069,0,.318),(-.05,0,.361),(-.02,0,.375),(.036,0,.373),(.067,0,.345),(.081,0,.209)],.011,9)
                for k in [-1,1]:b.oval('Brass',k*.081,s*.006,.223,.009,.007,.009,10)
        pad(b,m if zipper else c,0,-.075,.126,.229,.051,.161,.022,.014)
        b.box('Brass',0,-.102,.137,.043,.009,.023,-.003)
        if zipper:
            for j in range(3):
                with b.at(x=(j-1)*.081,ry=.144-.13*j):
                    b.box(('Tusk','Petrol','Petra')[j],0,0,.249,.051,.114,.195,-.007)
        else:b.rod('Walnut',(-.113,0,.277),(.132,0,.277),.004)
def woven_bin(b,w=.43,d=.348,h=.311,lid=False,color='Wicker',rim='Straw'):
    pad(b,color,0,0,.022,w-.027,d-.027,.044,.06,.009)
    for j in range(9):
        z=.031+j*(h-.043)/8;t=.043*(1-j/8)
        outline(b,rim if j in (0,7,8) else color,0,0,z,w-t,d-t,.049,.017,3)
    for x,y in softrect(w-.017,d-.017,.064,4):
        b.rod(color,(x*.91,y*.91,.026),(x*1.049,y*1.049,h-.011),.008,6)
    for s in [-1,1]:
        for j in range(7):
            x=(j-3)*w*.096
            b.rod(rim,(x,s*(d/2-.029),.018),(x,s*(d/2+.012),h-.019),.006,6)
    if lid:
        pad(b,rim,0,0,h+.012,w+.04,d+.04,.038,.066,.009,color)
        b.box('Leather',0,-d*.5-.023,h-.009,.076,.011,.061,-.004)
        angled_disc(b,'Brass',(0,-d*.5-.028,h-.013),.008,.007)
def blanket(b,c='Cypress',e='TeaLeaf',w=.491,d=.39,k=3):
    for j in range(k):
        H=.059
        with b.at(z=H*j,az=(-1)**j*.018):
            pad(b,c,0,0,H/2,w,d,H,.061,.024,e)
            for s in (-1,1):
                for q in (0,1):
                    b.box(e,s*(w*.313+.021*q),0,H/2,.012,d+.003,H+.001,-.003)
    for j in range(14):
        x=w*(j-6.5)*.058
        b.pipe(e,[(x,-d*.496,k*H-.016),(x,-d*.509,k*H-.022),(x+.004*sin(j*2.5),-d*.52,k*H-.063)],.0047,6)
def carafe(b,m='Flint',handle=True,h=.285,cap='Walnut'):
    with b.at(matrix=Matrix.Scale(h/.285,4)):
        b.turn(m,0,0,[(0,.063),(.015,.074),(.139,.071),(.198,.039),(.214,.031),(.255,.034),(.259,.041)],24,True)
        if m in ('Clear','Flint','SeaGlass'):disc(b,'Pane',0,0,.009,.066,.128,24)
        if handle:
            b.pipe(cap,[(.038,0,.199),(.105,0,.2),(.121,0,.177),(.12,0,.102),(.107,0,.071),(.073,0,.054)],.011,10)
            b.pipe(m,[(-.026,0,.227),(-.074,0,.256)],[.022,.014])
        disc(b,cap,0,0,.258,.039,.027,23)
def tumbler(b,h=.137,r=.046,m='Clear',water=True):
    b.turn(m,0,0,[(0,r*.861),(.013,r*.898),(h,r),(h,r-.004),(.013,r*.831)],24,True)
    if water:b.turn('Pane',0,0,[(.0127,r*.805),(h*.618,r*.866)],20)
    b.band(m,0,0,h,r-.002,.003,24)
def stacked_stones(b,r=.109,n=4,c='Glaze'):
    disc(b,c,0,0,0,r,.019,29)
    z=.018
    for k in range(n):
        a=r*(.677-.088*k)
        with b.at(.014*sin(k),0,z+a*.413,az=k*.713):b.oval(('Inkwood','Pewter','Tweed','Terra','Haze')[k],0,0,0,a,a*.78,a*.427,15,7)
        z+=a*.822
def mobile(b,w=.69,h=.554,m='Walnut',variant=0):
    cols=('Terra','Glaze','Saffron','Damson','Petra','Cypress')
    b.rod(m,(-.51*w,-.057,h*.737),(.51*w,-.057,h*.737),.012)
    b.pipe('Tweed',[(-.467*w,-.057,h*.736),(0,-.014,h),(.467*w,-.057,h*.736)],.004,6)
    angled_disc(b,'Brass',(0,0,h),.016,.024)
    for k in range(7):
        x=(k-3)*.135*w
        z=h*(.115+.23*abs(k-3)/3+.09*sin(variant+2*k))
        b.rod('Jute',(x,-.057,.737*h),(x,-.057,z),.003,6)
        if k%2:angled_disc(b,cols[(k+variant)%6],(x,-.052,z),w*.058,.011,16)
        else:
            with b.at(x,-.055,z,ry=pi/4):b.box(cols[(k+variant)%6],0,0,0,w*.087,.019,w*.087,.01)
        b.oval('Brass',x,-.057,z+.121*h,.012,.012,.016,10)
def cushion(b,m,trim,w=.42,d=.39,h=.139,pattern=1):
    pillow(b,m,0,0,h*.47,w,d,h,trim,pattern)
def plaque(b,text,w=.682,h=.186,c='Cypress',m='Ivory'):
    b.box(c,0,-.019,h/2,w,.038,h,-.01)
    height=min(h*.51,(w-.085)/(len(text)*.93))
    letters(b,text,0,-.04,h*.5,height,m,.654,.068,.262)
    for s in [-1,1]:angled_disc(b,'Brass',(s*(w*.5-.026),-.037,h*.5),.007,.008,12)
def frame_photo(b,c='Cypress',w=.265,h=.225,n=0):
    pad(b,'Walnut',0,0,.017,w+.019,.118,.034,.019,.007)
    with b.at(y=-.033,z=.025,rx=-.119):wall_art(b,w,h,n,c,'Tusk')
def notebook(b,c='Lido',d=.221,w=.166,elastic=True,pen='Walnut'):
    pad(b,c,0,0,.017,w,d,.034,.011,.004)
    b.box('Ivory',0,-.002,.017,w-.009,d+.008,.021,-.001)
    if elastic:b.box('Brass',w*.284,0,.035,.011,d+.001,.003)
    with b.at(x=-w*.107,z=.0395,az=-.347):
        b.rod(pen,(0,-.078,0),(0,.069,0),.006,10)
        b.rod('Brass',(0,.05,0),(0,.063,0),.0064)
def coasters(b,c='Walnut',n=4,r=.059):
    for j in range(n):
        disc(b,c,.004*sin(j),0,j*.009,r,.009,21)
        b.band('Brass',.004*sin(j),0,.006+j*.009,r*.994,.0013,22)
def counter_tray(b,m='Walnut',w=.453,d=.283):
    pad(b,m,0,0,.012,w,d,.024,.044,.007)
    outline(b,m,0,0,.031,w-.018,d-.018,.042,.012,5)
    for s in (-1,1):
        b.pipe('Brass',[(s*w*.485,v,z) for v,z in [(-.058,.034),(-.058,.058),(.058,.058),(.058,.034)]],.005)

