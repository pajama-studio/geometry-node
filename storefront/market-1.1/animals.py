"""Small residents of the market."""
from garden import *
PALETTE.update(GingerCat='C97438',MarmaladeCat='DC8F4F',StripeCat='96532B',Tuxedo='30323B',
               Dove='8C939F',SkyGrey='B8C3CF',Throat='35776E',MallardGreen='146654',
               Down='F3BE42',Chestnut='8C4732',SteelBlue='3666AE',ShellPink='F1C9AD',Hare='B99A7A',Shell='F9E8D4')

def button_eye(b,x,y,z,r=.01):
    b.oval('Eye',x,y,z,r,r*.912,r*1.081,11,6)
    b.oval('Cream',x-.21*r,y-.79*r,z+.41*r,.248*r,.223*r,.246*r,6,4)

@item('Tabby','Ginger market cat sitting with its tail wrapped around one paw.')
def cat(b):
    b.oval('GingerCat',0,.038,.126,.106,.128,.123,13,8)
    body(b,'MarmaladeCat',[(.083,.084,.073,.023),(.169,.083,.078,-.008),(.267,.074,.078,-.033),
             (.334,.067,.067,-.046)],16)
    b.oval('Shell',0,-.086,.207,.056,.031,.097)
    for s in (-1,1):
        b.oval('GingerCat',s*.082,.049,.084,.051,.102,.076)
        b.oval('Shell',s*.087,-.015,.021,.049,.073,.021)
        b.pipe('MarmaladeCat',[(s*.045,-.077,.234),(s*.046,-.088,.119),(s*.049,-.108,.035)],[.034,.029,.025],8)
        b.oval('Shell',s*.049,-.119,.024,.033,.049,.024)
    b.pipe('GingerCat',[(0,.129,.091),(.1,.15,.061),(.156,.065,.029),(.164,-.046,.027),(.149,-.114,.026),(.081,-.174,.03),(.043,-.177,.03)],
           [.034,.031,.028,.027,.026,.026,.021],10)
    b.oval('Shell',.039,-.178,.031,.025,.023,.021)
    for x,y,z in ((.161,-.019,.028),(.16,-.06,.027),(.143,-.117,.026)):b.oval('StripeCat',x,y,z,.028,.017,.026)
    with b.at(0,-.062,.345,.432,.008,-.091):
        b.oval('MarmaladeCat',0,0,0,.112,.09,.094,17,9)
        for s in (-1,1):
            b.profile('GingerCat',[(s*.103,.014),(s*.097,.131),(s*.022,.058)],-.039,.017)
            b.profile('ShellPink',[(s*.089,.05),(s*.09,.108),(s*.049,.064)],-.042,-.034)
            b.oval('Shell',s*.024,-.079,-.027,.03,.016,.023)
            button_eye(b,s*.048,-.078,.012,.011)
            b.pipe('StripeCat',[(s*.068,-.064,-.022),(s*.089,-.055,-.014),(s*.102,-.029,-.004)],.006)
            for i in range(3):
                b.rod('Linen',(.034*s,-.092,-.03),(.132*s,-.103+i*.016,-.057+i*.019),.0017,5)
        b.oval('Chocolate',0,-.092,-.019,.013,.011,.008)
        for k in (-1,0,1):
            b.pipe('StripeCat',[(k*.033,-.019,.086),(k*.027,-.064,.064),(k*.019,-.083,.037)],[.011,.008,.003],7)

@item('Sheepdog','Black and white herding dog with a red collar and one raised ear.')
def dog(b):
    b.oval('Tuxedo',0,.02,.416,.171,.354,.184,16,10)
    b.oval('Shell',0,-.208,.456,.165,.181,.212,14,8)
    b.pipe('Tuxedo',[(0,.23,.461),(.047,.371,.501),(.12,.449,.632),(.183,.398,.722)],[.048,.061,.053,.032],11)
    b.pipe('Shell',[(.153,.426,.69),(.191,.386,.749),(.192,.354,.761)],[.047,.034,.01],9)
    for s in (-1,1):
        for j in (-1,1):
            x=s*.096
            y=j*.224+.046*s
            b.oval('Tuxedo' if j==1 else 'Shell',x,y,.367,.082,.112,.153)
            b.pipe('Tuxedo' if j==1 else 'Cloud',[(x,y,.314),(x,y-.042,.225),(x,y+.02*j,.117)],[.066,.054,.041],10)
            b.oval('Cloud',x,y-.016,.099,.051,.067,.089)
            b.oval('Shell',x,y-.061,.036,.056,.094,.036,12,6)
    with b.at(0,-.232,.642,rx=.16):
        b.turn('Poppy',0,0,[(-.056,.139),(.005,.143)],16)
        b.oval('Gold',0,-.14,-.053,.029,.011,.034)
    with b.at(.017,-.297,.735,.312,-.066,-.12):
        b.oval('Tuxedo',0,0,0,.158,.149,.154,17,9)
        b.oval('Shell',0,-.126,.019,.042,.03,.126)
        b.oval('Shell',0,-.152,-.056,.095,.099,.071)
        b.oval('Ink',0,-.237,-.039,.047,.031,.029)
        b.oval('Rose',0,-.193,-.119,.026,.044,.033)
        for s in (-1,1):
            b.oval('Caramel',s*.079,-.119,.047,.022,.014,.013)
            b.oval('Caramel',s*.071,-.126,.011,.021,.021,.025,9,5)
            button_eye(b,s*.073,-.142,.012,.016)
        b.pipe('Tuxedo',[(-.098,0,.084),(-.126,-.019,.152),(-.149,-.01,.241)],[.067,.061,.014],9)
        b.pipe('Tuxedo',[(.088,0,.104),(.151,.007,.131),(.18,-.034,.082),(.175,-.075,.013)],[.058,.079,.064,.016],10)
        b.pipe('Chestnut',[(-.113,-.044,.127),(-.126,-.074,.149),(-.14,-.044,.209)],[.023,.021,.005],7)

def bird_feet(b,w,height,mat='Maize',web=False):
    for s in (-1,1):
        x,y=s*w,.014*s
        b.pipe(mat,[(x,y-.006,.008),(x,y+.019,height*.48),(x,y,height*1.133)],[.007,.006,.01],7)
        if web:
            b.slab(mat,[(x,y+.018),(x-.037,y-.058),(x-.019,y-.056),(x,y-.068),(x+.018,y-.057),(x+.037,y-.059)],0,.01)
        else:
            for j in (-1,0,1):
                b.rod(mat,(x,y+.011,.008),(x+.023*j,y-.044+.009*abs(j),.004),.0046,6)

def seagull(b,gull=True):
    plumage='Cloud' if gull else 'Dove'
    bird_feet(b,.041,.161,'Maize' if gull else 'Rose',gull)
    with b.at(0,.027,.226,rx=.093):
        b.oval(plumage,0,0,0,.116,.216,.111,13,8)
        for s in (-1,1):
            b.oval('SkyGrey' if gull else 'Slate',.076*s,.047,.026,.057,.19,.081,12,7)
            for k in range(3):
                b.pipe('Tuxedo' if gull else 'Ink',[(.116*s,.115+.021*k,.037-.011*k),(.052*s,.298+.031*k,.056)],
                       [.025,.006],7)
            if not gull:
                for y in (.077,.123):
                    b.pipe('Linen',[(s*.093,y-.046,.109),(s*.138,y,.055),(s*.12,y+.011,.002)],.009,6)
        b.oval(plumage,0,.217,.022,.049,.162,.041,9,5)
    b.pipe(plumage if gull else 'Throat',[(0,-.104,.244),(0,-.122,.338),(0,-.155,.393)],[.106,.071,.066],11)
    with b.at(0,-.161,.407,.427 if gull else -.29,.108 if gull else .226):
        b.oval(plumage if gull else 'Charcoal',0,0,0,.083,.095,.087,14,8)
        for s in (-1,1):
            b.oval('HoneyCake' if gull else 'Poppy',.064*s,-.047,.005,.016,.017,.018,9,6)
            button_eye(b,.069*s,-.054,.005,.0125)
        if gull:
            b.pipe('Pollen',[(0,-.069,-.021),(0,-.164,-.021),(0,-.206,-.038)],[.026,.021,.006],9)
            b.oval('Poppy',0,-.157,-.034,.022,.014,.013)
        else:
            b.oval('Linen',0,-.091,-.016,.036,.036,.021)
            b.pipe('Iron',[(0,-.104,-.024),(0,-.142,-.034),(0,-.153,-.049)],[.022,.015,.004],8)

@item('Pigeon','Street pigeon with a teal neck and two wing bars.')
def pigeon(b):
    with b.at(matrix=Matrix.Scale(.627,4)):seagull(b,False)
@item('Gull','Pier gull with webbed feet and dark flight feathers.')
def gull(b):seagull(b)

def duck(b,chick=False):
    plumage='Down' if chick else 'Stone'
    bird_feet(b,.054,.107,'Squash',True)
    b.oval(plumage,0,.026,.194,.127,.234 if not chick else .162,.126,14,8)
    for s in (-1,1):
        b.oval('Buttercup' if chick else 'SlateBlue',s*.086,.068,.211,.052,.177 if not chick else .117,.077,11,7)
        if not chick:
            b.oval('SteelBlue',s*.131,.103,.201,.011,.083,.038,11,6)
            b.pipe('Cream',[(.126*s,.026,.208),(.127*s,.062,.244),(.126*s,.163,.225)],.006)
    b.pipe(plumage,[(0,.125,.206),(0,.217,.228),(0,.299 if not chick else .205,.286)],[.064,.043,.009],8)
    b.oval('Chestnut' if not chick else plumage,0,-.086,.237,.114,.124,.12,12,8)
    b.turn('Linen',0,-.107,[(.292,.092),(.337,.078)],13)
    c='Down' if chick else 'MallardGreen'
    b.oval(c,0,-.123,.385,.102,.109,.112,15,8)
    for s in (-1,1):button_eye(b,s*.079,-.182,.407,.016 if chick else .013)
    b.oval('Squash' if chick else 'Pollen',0,-.24,.363,.063,.099,.027,12,6)
    for s in (-1,1):b.oval('OakDark',.019*s,-.257,.388,.005,.01,.004,6,4)

@item('Mallard','A standing mallard for the stone bank.')
def mallard(b):duck(b)
@item('Duckling','A young duck with yellow down and an orange bill.')
def chick(b):
    with b.at(matrix=Matrix.Scale(.489,4)):duck(b,True)

@item('Rabbit','A small seated rabbit with a tilted head and long ears.')
def hare(b):
    b.oval('Hare',0,.041,.104,.112,.144,.104,14,8)
    b.oval('Cloud',0,.173,.111,.052,.048,.049)
    b.oval('Shell',0,-.052,.124,.089,.074,.096)
    for s in (-1,1):
        b.oval('Hare',.077*s,.047,.083,.058,.092,.079)
        b.oval('Shell',.094*s,-.007,.021,.039,.082,.021)
        b.oval('Hare',.052*s,-.083,.074,.033,.042,.065)
        b.oval('Shell',.054*s,-.109,.022,.032,.049,.022)
    with b.at(0,-.093,.226,.109,-.127,.076):
        b.oval('Hare',0,0,0,.11,.094,.093,14,8)
        for s in (-1,1):
            with b.at(s*.046,.019,.125,ry=s*(.306 if s==1 else .42)):
                b.oval('Hare',0,0,0,.037,.032,.115,11,9)
                b.oval('ShellPink',0,-.021,.014,.024,.016,.082,11,8)
            button_eye(b,s*.064,-.074,.009,.0134)
            b.oval('Shell',s*.021,-.081,-.026,.031,.02,.024)
        b.oval('Rose',0,-.099,-.016,.012,.008,.009)

@item('Hen','A russet laying hen with a red comb and three curved tail feathers.')
def hen(b):
    bird_feet(b,.046,.128)
    b.oval('Chestnut',0,.039,.241,.156,.214,.153,14,8)
    for s in (-1,1):
        b.oval('GingerCat',s*.097,.043,.238,.069,.168,.102)
        for i in range(3):
            b.pipe('MarmaladeCat',[(s*.159,.063,.26-i*.019),(s*.169,.131,.224-i*.014),(.102*s,.214,.219-i*.012)],
                   [.013,.014,.005],7)
    for k in (-1,0,1):
        b.pipe('Throat' if k else 'Tuxedo',[(.041*k,.172,.281),(.048*k,.235,.352),(.073*k,.297,.403),(.08*k,.363,.388)],
               [.043,.041,.027,.009],9)
    b.pipe('HoneyCake',[(0,-.109,.247),(0,-.131,.376),(0,-.15,.464)],[.117,.083,.068],13)
    b.oval('Biscuit',0,-.153,.469,.091,.092,.09,13,8)
    for i in range(4):b.oval('Poppy',0,-.21+.038*i,.552+.012*sin(i*1.84),.022,.03,.053,9,6)
    for s in (-1,1):
        button_eye(b,.069*s,-.201,.482,.012)
        b.oval('Cherry',.016*s,-.218,.408,.022,.018,.047)
    b.pipe('Maize',[(0,-.216,.459),(0,-.254,.454),(0,-.29,.436)],[.026,.021,.003],8)
