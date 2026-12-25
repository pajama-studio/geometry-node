"""Room to Talk. Metric joinery, stitched upholstery and a small set dressing vocabulary."""
from registry import *
from math import atan, hypot
import random
PALETTE.update(
    Flint='BAD0CD',RoofGlass='86B3C1',SeaGlass='489899',LeafGlass='99D1D2',PoolWater='5B9AA6',
    Inkwood='2A4747',Cypress='255D56',Lichen='87A78E',OldPine='558277',Reed='8BB098',
    ReedLight='B8CCB0',Euca='A4BDAA',TeaLeaf='437369',Pond='5F9C9D',Lido='3A7680',
    Canal='2B5A69',Storm='456073',DenimWash='668197',Wave='93B8C1',Harbor='7EA6A7',
    Mist='CAD7D1',Pool='A5C8CD',Glaze='478E8C',Foam='E0EBDF',GreenCeladon='A8C8A5',
    Lapis='37526B',Fig='69394D',FadedFig='90526A',Heather='977690',HeatherDust='B899A3',
    Crocus='BFACC0',Damson='714459',Maroon='893932',Madras='B75C43',Cayenne='BD5532',
    Pimento='CB6949',Terra='C47F5A',Loam='9B533A',Petra='D58C74',BuffRose='E3A594',
    BrickBlush='D6977B',ClayPink='E2B49F',Oatmilk='F4EBD8',Tusk='F6E5C6',Creamy='FFEED0',
    Ivory='FFF7E7',Twill='E3D3B4',Tweed='BDA27E',Jute='BF9365',CanvasRaw='E9CD99',
    Straw='E3BD78',CornSilk='F3CC8C',Saffron='E8A53C',SiennaGold='CE8B39',Butterscotch='DD9332',
    Loquat='E69548',Rosewood='7B4031',Beech='BE8759',Maple='D8A269',Rattan='CD985F',
    WoodWax='9B6243',Teak='B46E47',Cherrywood='915034',Walnut='74442E',WalnutShade='54392B',
    Fennel='7B934B',Dill='9AAF6C',Vine='447050',Laurel='365841',LeafMid='6E9C64',Haze='D5E1CD',
    SlateGreen='587267',BottleBlue='324C5D',Ironwork='3F4241',Wicker='BE8D59',SageGold='AA9858',
    SmokedGlass='8CC6CD',CloudCover='D8E5DD',DotRed='B84A30',Cameo='EBC9AB',Pottery='D6855C',
    DelftWhite='EBEEE3',LightBulb='FFD791',SunLit='FCE3AE',BlushWall='EBC7B0',TeaWall='BDD4BF',
    CreamWall='F3E3C9',BlueWall='C0D1D1',RyeWall='F0D4A2',RainWall='BCD0DA',LilacWall='D8C1C3',
    Clove='976354',PaleWillow='C7D8AE',WoolRose='C06D60',SofaSage='598370',Honeysuckle='F4B75F',
    PaperSky='B2C9C3',SandPaper='DACCB9',PinePaper='7C9891',NightPaper='627782',OchrePaper='DDA670',
    WestWall='A2BDB1',Agave='5F9282',CaramelLeather='B06B39',OrangePeel='EC8346',
    BlueInk='375272',BerryInk='A44754',Turmeric='D59836',Dove='E0DAD2',ShellPink='F1C9AD',
    SnowWhite='FEFBF2',DeepGrey='384347',SkyGrey='A9BEBC',Blonde='BC8149',Cinnamon='AC5536',
    SilverHair='97928B',BlackHair='2A2024',BrownHair='60372B',Chestnut='713723',Plait='4F322B',
    SoftRed='DF7756',Weft='D6996B',PineNeedle='294E45',NewLeaf='97AA49',Coffee='45302A',SlateBlue='5E7D8C')
ANCHORS={}
RECORDS={s:[] for s in SETS}
SLOTS={}
CONTACTS={}
def add_asset(groupname,name,kind,note,fn,*args,anchor=None,lot=None,lights=(),**kwargs):
    if anchor:ANCHORS[name]=anchor
    part(groupname,name,kind,note,lot,lights)(lambda b:fn(b,*args,**kwargs))
    return name

class Set:
    def __init__(self,groupname):
        self.id=groupname
        self.rows=RECORDS[groupname]
        self.refs={}
    def piece(self,code,kind,note,maker,place,*params,anchor=None,lights=(),lot=None,**kw):
        add_asset(self.id,code,kind,note,maker,*params,anchor=anchor,lights=lights,lot=lot,**kw)
        return self.put(code,place) if place is not None else code
    def put(self,code,p):
        if hasattr(p,'code'):row=p._replace(code=code)
        else:
            x,y,*extra=p
            z,a=(extra+[0,0])[:2]
            row=rec(code,x,y,a,z)
        self.rows.append(row)
        self.refs[code]=row
        return row
    def on(self,parent,x=0,y=0,z=0,a=0):
        ref=self.refs[parent] if isinstance(parent,str) else parent
        return turned(rec(None,x,y,a,z),ref.x,ref.y,ref.yaw,ref.z)
    def wall(self,name,note,fn,position,*args,**kw):
        return self.piece(name,'Print',note,fn,position,*args,anchor='Wall face at lower centre',**kw)

def softrect(w,d,r,steps=5):
    r=min(r,w*.496,d*.496)
    return [((w/2-r)*(1 if j in (0,3) else -1)+r*cos((j+i/steps)*pi/2),
             (d/2-r)*(1 if j in (0,1) else -1)+r*sin((j+i/steps)*pi/2))
             for j in range(4) for i in range(steps+1)]
def outline(b,m,x,y,z,w,d,r,t,n=5):
    pts=[(x+u,y+v,z) for u,v in softrect(w,d,r,n)]
    b.pipe(m,pts+pts[:1],t,6)
def pad(b,m,x,y,z,w,d,h,r=.08,edge=.026,seam=None):
    edge=min(w*.224,d*.224,h*.451,edge)
    edge=max(edge,.0003)
    levels=[(-h/2,edge),(-h/2+.285*edge,edge*.31),(-h/2+edge,0),(h/2-edge,0),(h/2-.285*edge,edge*.31),(h/2,edge)]
    b.loft(m,[[(x+u,y+v,z+v0) for u,v in softrect(w-2*k,d-2*k,max(.002,r-k*.56),4)] for v0,k in levels],True)
    if seam:
        outline(b,seam,x,y,z+h/2-edge*.76,w-.001,d-.001,r,max(.002,min(edge*.161,.006)),4)
def pillow(b,m,x,y,z,w,d,h,piping,pattern=0):
    # Curved sides, a welt sewn around the outer seam, and stitched accents.
    rows=[]
    for f,t in [(.76,-.94),(.93,-.71),(.997,-.27),(1,0),(.994,.25),(.919,.72),(.73,.94)]:
        rows.append([(x+a,y+v,z+t*h/2) for a,v in softrect(w*f,d*f,.118*min(w,d),5)])
    b.loft(m,rows,True)
    outline(b,piping,x,y,z,w,d,.118*min(w,d),.005)
    if pattern:
        for j in range(-2,3):
            u=j*w*.128
            if pattern==1:
                b.pipe(piping,[(x+u-.045*w,y-.29*d,z+.47*h),(x+u+.05*w,y,z+.484*h),(x+u-.045*w,y+.29*d,z+.47*h)],.007)
            else:
                b.oval(piping,x+u,y+sin(j*3.14/2)*.12*d,z+.47*h,.016,.016,.006,9,5)
def closed(b,m,points,r,n=6):
    b.pipe(m,points+[points[0]],r,n)
def disc(b,m,x,y,z,r,h,n=32,bev=.006):
    v=min(bev,h*.29,r*.31)
    b.turn(m,x,y,[(z,r-v),(z+v,r),(z+h-v,r),(z+h,r-v)],n)
def curve(b,m,pts,r=.009,n=8):
    b.pipe(m,pts,r,n)
def bow(b,m,x,y,z,r,t,start=0,end=TAU,n=24):
    b.pipe(m,[(x+r*cos(start+(end-start)*i/n),y+r*sin(start+(end-start)*i/n),z) for i in range(n+1)],t)
def angled_disc(b,m,p,r,h,n=28,ang=0):
    with b.at(*p,az=ang,rx=pi/2):disc(b,m,0,0,0,r,h,n)
def wrap(b,m,y,z,x0,x1,h):
    b.box(m,(x0+x1)/2,y,z,x1-x0,.011,h,-.001)
def feet(b,w,d,h,m='Walnut',r=.03,inset=.06,kick=.033,rail=False):
    for s in (-1,1):
        for t in (-1,1):
            x,y=s*(w/2-inset),t*(d/2-inset)
            x0,y0=x+s*kick,y+t*kick
            b.pipe(m,[(x0,y0,0),(x0,y0,.021),(x,y,h)],[r*.65,r*.76,r],10)
            if rail:
                disc(b,'Brass',x0,y0,0,r*.762,.02,12)
def pull(b,x,y,z,mat='Brass',w=.094):
    b.pipe(mat,[(x-w/2,y,z),(x-w/2,y-.022,z),(x-w/2+.011,y-.035,z),(x+w/2-.011,y-.035,z),(x+w/2,y-.022,z),(x+w/2,y,z)],.0065,7)
def small_button(b,m,x,y,z,r=.014):
    angled_disc(b,m,(x,y+.006,z),r,.027,13)
def footbar(b,w,d,z,m='WoodWax',leg=.032):
    for s in (-1,1):
        b.box(m,w*s/2,0,z,leg,d,leg,-.002)
        b.box(m,0,d*s/2,z,w+leg,leg,leg,-.002)
def legplate(b,x,y,h,w,d,mat,c=.018):
    pad(b,mat,x,y,h/2,w,d,h,c,min(.008,h*.23))
def blossom(b,x,y,z,r=.048,c='Ivory',ang=0):
    for i in range(5):
        with b.at(x,y,z,az=ang+i*TAU/5,ry=-.232):b.oval(c,.53*r,0,0,.61*r,.34*r,.21*r,8,5)
    b.oval('Pollen',x,y,z+.12*r,.31*r,.31*r,.25*r,8,5)
def bookrow(b,x,y,z,w,h=.28,d=.21,seed=3,palette=None,slant=True):
    rnd=random.Random(seed)
    colors=palette or ['Teak','Canal','Tusk','Laurel','SiennaGold','FadedFig','Pond','Madras']
    n=max(2,round(w/(h*.204)))
    widths=[rnd.uniform(.15,.32) for k in range(n)]
    px=x-w/2
    for i,v in enumerate(widths):
        bw=v*w/sum(widths)
        tall=h*rnd.uniform(.786,1.026)
        depth=d*rnd.uniform(.89,1.015)
        c=rnd.choice(colors)
        with b.at(px+bw/2,y+rnd.uniform(-.008,.008),z):
            b.box(c,0,0,tall/2,bw-.0015,depth,tall,-.003)
            b.box('Oatmilk',0,.003,tall-.002,bw*.74,depth-.017,.005)
            y0=-depth/2
            b.box('Saffron' if i%4 else 'Foam',0,y0,tall*.755,bw*.61,.003,.008)
            if i%2:
                b.box('Oatmilk',0,y0,tall*.573,bw*.68,.003,.066)
                b.box('Cypress',0,y0-.002,tall*.58,bw*.488,.002,.006)
            if i%3==0:
                for k in range(2):b.box('Brass',0,y0,tall*.19+.014*k,bw*.813,.003,.006)
        px+=bw
def stack(b,colors=('Petrol','Tusk','Terra'),w=.29,d=.2,h=.039):
    for j,c in enumerate(colors):
        with b.at(0,0,j*h,az=.11*sin(j*2.7)):
            b.box('Ivory',0,0,h*.5,w*.982,d*.964,h-.006)
            for v in [.002,h-.002]:b.box(c,0,0,v,w,d,.004,-.001)
            b.box(c,0,-d/2+.002,h/2,w,.006,h,-.002)
            for s in (-1,1):b.box('Gold',s*w*.39,-d/2-.001,h/2,.009,.002,h*.82)
            b.box('Oatmilk',0,-d/2-.001,h/2,w*.4,.003,h*.16)
def cord(b,pts,c='Ironwork',thick=.004):b.pipe(c,pts,thick,6)
def ell(b,m,x,y,z,a,d,h,n=24):
    b.loft(m,[[(x+a*i,y+d*j,t) for i,j in ring(n)] for t in [z,z+h]])
def plant(b,style=0,scale=1,ceramic='Clay',leaves='Vine',seed=7):
    rng=random.Random(seed)
    with b.at(matrix=Matrix.Scale(scale,4)):
        r=.156
        if style in (1,5,6):
            b.turn(ceramic,0,0,[(0,.083),(.014,.101),(.06,.145),(.183,.148),(.239,.13)],22,True)
            for v in (.186,.204):b.band('Cream',0,0,v,.145-(v-.186)*.32,.004,24)
        else:
            b.turn(ceramic,0,0,[(0,.099),(.016,.112),(.195,.151),(.201,r),(.239,r),(.247,.15)],24)
            for i in range(14):
                with b.at(az=i*TAU/14):b.rod(ceramic,(.11,0,.022),(.151,0,.196),.006,6)
        disc(b,'Soil',0,0,.232,.156 if style==2 else .133,.017 if style==2 else .011,21)
        if style==2:
            b.rod('Vine',(0,0,.21),(0,0,.363),.033,10)
            for j in range(3):
                for i,(u,v) in enumerate(ring(8-j)):
                    with b.at(0,0,.232+.032*j,az=j*.46+atan2(v,u),ry=-.29-.461*j):
                        b.oval(leaves if j!=1 else 'Dill',.107,0,.037,.115-.012*j,.042,.023,10,5)
            return
        if style==4:
            for i in range(9):
                u,v=ring(9)[i]
                target=(u*rng.uniform(.075,.284),v*rng.uniform(.072,.281),rng.uniform(.51,.81))
                bloom(b,(.035*u,.035*v,.233),target,['Oatmilk','Honeysuckle','Petra'][i%3],.044)
            return
        count=[3,7,0,12,0,6,4][style]
        for j,(u,v) in enumerate(ring(count)):
            root=Vector((.044*u,.044*v,.235))
            end=Vector((u*rng.uniform(.092,.261),v*rng.uniform(.109,.256),rng.uniform(.847,1.23) if style==0 else rng.uniform(.51,.93)))
            if style==3:
                blade(b,leaves if j%2 else 'LeafMid',root,end,.062,1.43*j)
                continue
            if style==5:end.z=.246
            if style==6:end.z=1.08+.125*j
            mid=root.lerp(end,.6)+Vector((.016,.009,.065 if style!=5 else .18))
            if style==5:end.xy=Vector((u*.315,v*.315))
            b.pipe('Walnut' if style in (0,6) else 'Vine',[root,mid,end],[.013,.008,.0047])
            for k in range(7 if style in (0,6) else 4):
                f=.15+.84*(k+1)/(7 if style in (0,6) else 4)
                p=root.lerp(mid,f/.6) if f<.6 else mid.lerp(end,(f-.6)/.4)
                a=j*2.31+k*2.4
                L=rng.uniform(.13,.275)
                with b.at(*p,az=a,ry=-rng.uniform(-.23,.69) if style!=5 else rng.uniform(.05,.7)):
                    m=leaves if k%3 else 'LeafMid'
                    b.rod(m,(0,0,0),(.055,0,.01),.004,6)
                    b.oval(m,L*.61,0,.014,L*.49,L*(.24 if style!=6 else .173),.015,10,5)
                    b.rod('Dill',(.044,0,.029),(L*.961,0,.023),.003,5)
def vase(b,mat='Glaze',height=.245,shape=0):
    levels=[[(0,.057),(.03,.083),(.108,.093),(.179,.059),(.231,.029),(.25,.037)],
            [(0,.051),(.089,.067),(.143,.062),(.202,.038),(.25,.038)],
            [(0,.061),(.012,.076),(.17,.076),(.21,.044),(.245,.047),(.25,.038)]][shape]
    b.turn(mat,0,0,[(z*height*4,r*height*4) for z,r in levels],24,True)
    b.band('Brass',0,0,height-.007,(levels[-2] if shape==2 else levels[-1])[1]*height*4,.004,24)
def bouquet(b,mat,petals,h=.24,n=5,shape=1):
    vase(b,mat,h,shape)
    for j,(x,y) in enumerate(ring(n)):
        end=(x*.11,y*.092,h+.215+.037*cos(j*1.51))
        bloom(b,(0,0,h-.018),end,petals[j%len(petals)],.049+.01*sin(j))
def shade(b,x,y,z,r=.225,h=.26,color='Tusk',style=0):
    n=36 if style!=2 else 48
    if style in (0,2):
        hi=r*(.62 if not style else .92)
        rows=[[(x+(ra-(i%2)*r*.048)*u,y+(ra-(i%2)*r*.048)*v,z+zz) for i,(u,v) in enumerate(ring(n))]
              for zz,ra in [(0,r),(h,hi),(h,hi-.009),(0,r-.009)]]
        b.geometry(color,[v for row in rows for v in row],
                   [(t*n+i,t*n+(i+1)%n,(t+1)%4*n+(i+1)%n,(t+1)%4*n+i) for t in range(4) for i in range(n)])
        for zz,ra in ((z,r),(z+h,hi)):b.band('Rattan',x,y,zz,ra-.004,.006,n)
        for u,v in ring(3):b.rod('Brass',(x,y,z+h*.164),(x+u*(r*.985),y+v*(r*.985),z+h*.129),.005,7)
    else:
        b.turn(color,x,y,[(z,r),(z+.05*h,r),(z+.4*h,r*.91),(z+.81*h,r*.61),(z+h,.04)],28,True)
        b.band('Brass',x,y,z,r,.006,30)
    b.oval('Lamp',x,y,z+.038,.065,.065,.072,13,7)
def talllamp(b,style=0,metal='Brass',c='Tusk',height=1.58,r=.26):
    disc(b,'Walnut',0,0,0,.202,.052)
    disc(b,metal,0,0,.049,.14,.016)
    b.rod(metal,(0,0,.06),(0,0,height-.02),.018,12)
    if style==0:
        for v in (.09,height-.361):b.turn('Walnut',0,0,[(v,.039),(v+.035,.044),(v+.215,.027)],14)
    if style==2:
        for u,v in ring(3):b.rod('Beech',(.187*u,.187*v,.038),(0,0,height-.347),.022)
    b.rod(metal,(0,0,height-.19),(0,0,height+.052),.022)
    b.oval(metal,0,0,height+.063,.033,.033,.046)
    shade(b,0,0,height-.267,r,.291,c,style)
def cradlelamp(b,ceramic,c,h=.46,style=0):
    vase(b,ceramic,h*.59,style%3)
    b.rod('Brass',(0,0,.074),(0,0,h-.045),.019)
    shade(b,0,0,h*.52,.162,h*.48,c,style)
def teacup(b,m='Ivory',a=1,h=.105,saucer=False,liquid='Coffee',steam=False):
    if saucer:disc(b,m,0,0,0,.102,.014,26)
    with b.at(z=.014 if saucer else 0):
        b.turn(m,0,0,[(0,.033),(.005,.043),(h*.82,.051),(h-.003,.051),(h,.052),(h+.002,.05),(h+.002,.046),(h,.044),(h*.86,.043)],22,True)
        disc(b,liquid,0,0,h*.854,.04345,.002,22)
        with b.at(az=pi if a<0 else 0,rx=pi/2):
            bow(b,m,.049,h*.535,0,.028,.007,-pi*.596,pi*.596,14)
        if steam:
            cord(b,[(0,-.019,h*.872),(0,-.052,h+.004),(.006,-.058,h*.346)],'Oatmilk',.0015)
            b.box('Petra',.006,-.057,h*.345,.022,.005,.024,-.002)
def bottle(b,c='Flint',lid='Tusk',h=.25,r=.044):
    b.turn(c,0,0,[(0,r*.8),(.018,r),(h*.72,r),(h*.82,r*.56),(h*.95,r*.56)],18)
    disc(b,lid,0,0,h*.926,r*.626,.074*h,18)
    b.turn('Tusk',0,0,[(h*.284,r+.001),(h*.633,r+.001)],18)
    b.box('Cypress',0,-r-.001,h*.44,r*1.11,.004,.012,-.001)
def tissue(b,mat='Lichen',rim='Walnut',w=.247,d=.143,h=.106,folds=3):
    pad(b,mat,0,0,h*.475,w,d,h*.95,.022,.011)
    pad(b,rim,0,0,h-.007,w+.004,d+.004,.018,.021,.003)
    ell(b,'WalnutShade',0,0,h+.002,.062,.022,.003)
    # Two-ply fold turning out of the recessed slot.
    for k in range(folds):
        with b.at(x=.029*(k-1),y=.003*k,z=h,az=-.41+.352*k):
            b.loft('Ivory',[[(x+pl,y+sin(4*i)*.005,z) for i,(x,y) in enumerate(rect(wd,.005))] for pl,z,wd in [(0,0,.043),(.002,.036,.047),(.009*(k-1),.071+.01*(k%2),.068),(.031*(k-1),.103-.012*k,.079)]])
def timepiece(b,m='Brass',r=.158):
    with b.at(0,0,r*1.11,rx=pi/2):
        disc(b,m,0,0,0,r*1.09,.046)
        disc(b,'Creamy',0,0,.046,r,.005)
        b.band(m,0,0,.048,r,.006,36)
        for i in range(12):
            with b.at(az=i*pi/6):b.box('Walnut',0,r*.81,.054,.008,.15*r,.007)
        for a,L in [(.634,.57),(-1.79,.71)]:
            b.rod('Canal',(0,0,.062),(sin(a)*r*L,cos(a)*r*L,.062),.006)
        disc(b,'Cayenne',0,0,.046,.012,.028,14)

