"""Heads share a crown profile and an axis at the base of the skull."""
from core import *
from directory import dyes
PALETTE.update(CoralWarm='CA6951',CoralCool='AA5848',DeepBlush='913C33',MouthSoft='783A2E',
               CocoaEye='2D2023',AshBrown='64514B',OchreTool='DB9234',StrawShade='CE923D')
tints=['D7936A','AC694F','74422F','F1B786','D58761','B87453','874A37','DA9661']
for j,s in enumerate(tints,1):
    PALETTE['Tone'+str(j)]=s
    rgb=[int(s[i:i+2],16) for i in (0,2,4)]
    PALETTE['Flush'+str(j)]=''.join('%02X'%int(c*.69+d*.31) for c,d in zip(rgb,(202,51,47)))
def specs(b,p):
    metal='Gold' if p.id%3==0 else 'WalnutShade'
    for s in (-1,1):
        with b.at(.073*s,-.164,.004,az=s*.292):
            rx,rz=(.063,.051) if p.id%2 else (.064,.059)
            if p.id%2:rim=[(x,0,z) for x,z in softrect(rx*2,rz*2,.032,6)]
            else:rim=[(rx*u,0,rz*v) for u,v in ring(24)]
            closed(b,metal,rim,.0055,8)
            b.loft('Clear',[[(x,k,z) for x,_,z in rim] for k in (-.0012,.0012)],False)
            b.oval('Brass',s*.063,0,.011,.007,.006,.007,8,5)
        b.pipe(metal,[(s*.132,-.146,.016),(s*.17,-.094,.021),(s*.177,-.028,.018),(s*.176,.019,.008)],.0056,8)
    b.pipe(metal,[(-.016,-.181,.011),(0,-.183,.018),(.016,-.181,.011)],.006,8)
def face(b,p):
    skin='Tone'+str(p.tone)
    shade='Flush'+str(p.tone)
    j=p.id;mode=p.expression;hair=p.colour
    chin=.014*(.5+.5*cos(j*4.8))
    # The cheeks round out below the eyes. A short chin leaves room for scarves.
    body(b,skin,[(-.18,.044,.047,-.028),(-.169,.085+chin,.087,-.024),(-.143,.124+chin,.118,-.02),
        (-.111,.150+chin*.6,.142,-.012),(-.075,.17,.159,-.006),(-.036,.176,.164,-.004),
        (.018,.175,.158,-.002),(.091,.165,.149),(.143,.135,.128,.006),(.18,.086,.089,.009),(.199,.029,.032,.011)],36)
    for s in [-1,1]:
        b.oval(skin,s*.172,.003,-.036,.032,.026,.048,14,8)
        b.oval(shade,s*.184,-.015,-.036,.013,.008,.026,10,6)
        if (j*5+2)%11<4:b.oval('Gold',s*.185,-.011,-.079,.009,.011,.011,11,6)
        with b.at(.068*s,-.148,-.002+.0027*sin(j),az=s*.366):
            b.oval('CocoaEye',0,-.001,.002,.0128,.0095,.0185+.002*cos(j),16,9)
            b.oval('Ivory',-.003,-.009,.008,.0038,.0022,.0041,9,5)
            brow='AshBrown' if hair in ('SilverHair','Blonde') else hair
            with b.at(0,.005,.047,ry=s*.136*sin(j*1.6)+.063*cos(j)):
                b.pipe(brow,[(-.024,.003,0),(-.014,0,.004),(.002,-.001,.006),(.016,.001,.004),(.022,.003,-.001)],[.0024,.0046,.0054,.0046,.0025],7)
            b.oval(shade,s*.025,-.007,-.049,.024,.0042,.01,13,7)
            if mode=='freckles':
                for i in range(3):
                    b.oval('Toffee',s*(.003+.015*i),-.009+.0013*i,-.046+.003*cos(i*3+s),.003,.0045,.0032,8,4)
    b.oval(skin,0,-.16,-.036,.022+.002*cos(j),.023,.027,17,10)
    sm=.0075+.004*sin(j*1.14)
    side=.032+.004*cos(j*.81)
    b.pipe('Chocolate' if p.tone in (3,7) else 'MouthSoft',
        [(-side,-.161,-.082+sm),(-.017,-.164,-.081),(0,-.165,-.082),(.017,-.164,-.08),(side,-.161,-.081+sm+.002)],
        [.0022,.0035,.004,.0035,.0021],8)
    if mode=='glasses':specs(b,p)
    if mode=='beard':
        b.pipe(hair,[(-.163,-.046,-.062),(-.142,-.086,-.112),(-.097,-.13,-.148),
          (-.04,-.14,-.158),(.025,-.142,-.161),(.098,-.127,-.146),(.144,-.086,-.112),(.163,-.046,-.062)],
          [.012,.025,.033,.036,.038,.032,.026,.011],14)
    if mode in ('moustache','beard'):
        for s in (-1,1):
            with b.at(s*.026,-.167,-.063,ry=s*.12):b.oval(hair,0,0,0,.033,.012,.011,14,7)
def hair(b,p):
    j=p.id;mat=p.colour;kind=p.hair
    c,lining,trim,*_=dyes[p.palette]
    shaped=kind in ('puffs','side','bun','waves','quiff','tied','braid','bob','part','pencil','crop')
    # The hidden inside is a shallow dome. Its short underside closes the hair shell.
    rows=[]
    for u in (-1,0,1,2,3,4,5,6,7,8,9):
        sect=[]
        for i in range(36):
            t=TAU*i/36
            cut=-.119+.211*min(1,max(0,(-sin(t)+.035)/.591))+.013*cos(3*t+j*.47)
            a=asin(cut/.225)
            a=a+(1.51-a)*max(0,u)/9
            scale=.785 if u<0 else 1.0
            sect.append((.191*cos(t)*cos(a)*scale,.015+.192*sin(t)*cos(a)*scale,.225*sin(a)*scale))
        rows.append(sect)
    b.loft(mat,rows,True)
    if kind in ('puffs','crop','waves'):
        for i in range(12):
            t=i*TAU/12+.17
            r=.044+.008*cos(j+4*i)
            b.oval(mat,.148*cos(t),.017+.146*sin(t),.105+.039*sin(t)+.014*cos(i*4+j),r,r*1.07,r*1.18,13,7)
        if kind=='puffs':
            for s in (-1,1):
                b.oval(mat,s*.139,.109,.148,.106,.098,.105,17,9)
                for i in range(6):
                    t=TAU*i/6
                    b.oval(mat,s*(.144+.057*cos(t)),.127+.01*sin(t),.164+.061*sin(t),.055,.073,.055,11,7)
        if kind=='waves':
            for s in (-1,1):
                b.oval(mat,s*.145,.073,.004,.065,.125,.151,16,9)
                b.oval(mat,s*.124,.127,-.058,.078,.095,.113,16,9)
            b.oval(mat,0,.147,-.036,.158,.076,.144,18,8)
    else:
        for s in (-1,1):b.oval(mat,s*.159,-.046,.063 if shaped else .029,.028,.052,.079 if shaped else .043,14,8)
        if shaped or kind=='headset':
            sign=1 if j%3 else -1
            path=[(-.133,-.066,.079),(-.104,-.113,.108),(-.041,-.127,.122),(.025,-.126,.132),(.082,-.106,.154),(.117,-.07,.155)]
            b.pipe(mat,[(x*sign,y,z) for x,y,z in path],[.023,.043,.049,.055,.051,.035],15)
            b.oval(mat,.122*sign,-.075,.102,.062,.052,.077,16,9)
        if kind=='bob':
            for s in (-1,1):b.oval(mat,s*.161,.061,-.005,.052,.119,.15,18,9)
            b.oval(mat,0,.116,-.018,.175,.104,.156,22,11)
        if kind in ('bun','tied','braid'):
            h=.175 if kind=='bun' else .095
            b.oval(mat,.008,.148,h,.102,.099,.105,19,10)
            with b.at(0,.145,h-.044,rx=-.811):b.band(c,0,0,0,.09,.009,22)
            if kind=='braid':
                for i in range(4):b.oval(mat,.011*(-1)**i,.17,-.004-.054*i,.073-.007*i,.056,.061,14,8)
                b.band(c,.011,.17,-.178,.046,.006,14)
        if kind=='quiff':b.oval(mat,.011,-.069,.171,.126,.092,.086,18,9)
    if kind=='pencil':
        b.rod('OchreTool',(-.184,-.111,.027),(-.186,.09,.052),.009)
        b.rod('Pimento',(-.186,.068,.049),(-.186,.095,.053),.0095)
    if not shaped:headwear(b,p,c,lining,trim)
def headwear(b,p,c,lining,trim):
    kind=p.hair;j=p.id
    if kind in ('cap','visor','flat','souvenir'):
        with b.at(z=.083,rx=.088,ry=.052*sin(j)):
            # Low curved peak with a stitched underside.
            b.oval(c if kind=='cap' else 'Inkwood',0,-.135,-.005,.175,.139,.021,24,8)
            body(b,c,[(0,.181,.174),(.011,.207,.202),(.065,.204,.199),(.112,.161,.167),(.151,.087,.079),(.159,.028,.025)],28)
            if kind=='visor':
                rib(b,'Brass',.038,.205,.201,.008)
                angled_disc(b,'Gold',(0,-.196,.071),.024,.009,16)
                body(b,c,[(.06,.19,.19),(.100,.227,.218,-.018),(.126,.195,.193,-.013),(.144,.137,.14)],24)
            else:b.oval(trim,0,0,.158,.021,.02,.013,11)
    if kind in ('hardhat','helmet','helmetbike'):
        shield='Saffron' if kind=='hardhat' else 'Maroon' if kind=='helmet' else 'Teal'
        with b.at(z=.075):
            body(b,shield,[(-.004,.211,.209,-.017),(.004,.236,.239,-.018),(.018,.234,.239,-.018),(.026,.211,.196),
                  (.067,.206,.193),(.114,.178,.177),(.149,.125,.129),(.165,.076,.076),(.17,.024,.022)],30)
            if kind!='helmetbike':
                for u in (-1,0,1):
                    v=.06*u
                    b.pipe(shield,[(v,-.175,.083),(v,-.124,.134),(v,-.041,.163),(v,.045,.16),(v,.124,.13),(v,.173,.086)],.016,10)
            rib(b,lining,.044,.205,.198,.007)
            if kind=='helmet':
                angled_disc(b,'Brass',(0,-.206,.063),.045,.014,18)
                angled_disc(b,'Maroon',(0,-.219,.063),.028,.007,12)
    if kind in ('ranger','straw'):
        with b.at(z=.104,rx=-.01,ry=.05):
            a='Straw' if kind=='straw' else 'Laurel'
            body(b,a,[(-.008,.26,.251),(-.003,.317,.299),(.011,.317,.304),(.022,.271,.266),(.025,.195,.193),
                      (.119,.181,.171),(.142,.153,.157),(.145,.081,.08)],32)
            body(b,'Leather',[(.026,.195,.195),(.064,.193,.193)],30)
            if kind=='straw':
                for i in range(3):rib(b,'ReedGold',.022-i*.004,.249+.025*i,.239+.025*i,.0035)
    if kind in ('kerchief','wrap','scarf','band'):
        with b.at(0,.024,.111,ry=.039):
            body(b,lining if kind=='band' else c,[(-.04,.188,.193),(-.023,.207,.208),(.013,.207,.201),(.042,.206,.202),
                (.102,.183,.169),(.133,.137,.135),(.147,.067,.073)],27)
            rib(b,trim,.011,.205,.2,.007)
            b.oval(trim,.182,.1,.001,.041,.071,.044,14)
            for i in (-1,1):
                with b.at(.174,.129,-.034,ry=i*.57):b.oval(c,0,0,0,.031,.034,.075,14)
    if kind in ('pillbox','beret','beanie','toque'):
        mat='Oatmilk' if kind=='toque' else c
        with b.at(0,.013,.101,ry=.238 if kind=='beret' else .075):
            if kind=='toque':
                body(b,mat,[(-.008,.196,.191),(.123,.177,.17),(.17,.203,.194)],26)
                for x,y in ring(8):b.oval('Ivory',.127*x,.115*y,.179,.094,.094,.077,13,7)
                b.oval('Ivory',0,0,.196,.114,.114,.067,18,9)
            elif kind=='beret':
                body(b,mat,[(-.008,.186,.18),(.029,.217,.207),(.065,.228,.219),(.105,.194,.19),(.137,.126,.117),(.143,.031,.03)],26)
                disc(b,mat,0,0,.139,.014,.028,12)
            elif kind=='pillbox':body(b,c,[(-.014,.193,.186),(.119,.185,.183),(.137,.17,.165)],26)
            else:
                body(b,c,[(-.013,.193,.189),(.028,.206,.202),(.076,.19,.188),(.122,.156,.152),(.16,.107,.109),(.179,.047,.05)],26)
                b.oval(trim,0,0,.18,.061,.061,.05,14,8)
            rib(b,trim,.016,.198,.193,.014)
    if kind=='headset':
        for s in (-1,1):
            b.oval('Inkwood',s*.201,.004,-.026,.034,.066,.086,17,9)
            b.oval('Brass',s*.23,.002,-.026,.008,.044,.056,13,7)
        b.pipe('Inkwood',[(.216*cos(i*pi/24),.007,.253*sin(i*pi/24)) for i in range(25)],.014,11)
        b.pipe('Ironwork',[(.223,-.016,-.041),(.20,-.124,-.086),(.12,-.189,-.094)],.006)
        b.oval('Ironwork',.11,-.195,-.09,.027,.011,.012)
