"""Market Day • orchard, kitchen and pantry models. All lengths in metres."""
from fittings import *
import json
from pathlib import Path
PLAN=json.loads(Path(__file__).with_name('catalog-plan.json').read_text())
MODELS={}
def item(code,note,layer='Body',lot=None):
    """One buyer-facing collectable model per label."""
    def decorator(fn):
        assert code not in MODELS and any(code in v for v in PLAN.values()),code
        MODELS[code]=(fn,layer,note,lot)
        return fn
    return decorator

def put_item(b,name,x=0,y=0,z=0,yaw=0,rx=0,ry=0,size=1,layer=None):
    with b.at(matrix=pose(x,y,z,yaw,rx,ry)@Matrix.Scale(size,4)), b.section(layer or b.layer):
        MODELS[name][0](b)

PALETTE.update(Rustic='B66847',Mocha='6E4136',Celadon='7DADA0',Seafoam='AAC8B8',
    LemonZest='F6C438',Blueberry='463454',Sprout='A4B757',Chard='365B3F',Peel='75A13D',
    Marinara='B43025',Watermelon='EC6556',Buttercup='FFDD80',Maple='AA5724',HoneyCake='ECAD5E',
    Toast='AE6130',Cinnamon='B9693A',Custard='FCE8A6',Biscuit='C78243',Clotted='FFEDC0',
    PlumSkin='592D4C',Fudge='693427',Fondant='EFB5A7',Almond='FFD7A4',Trout='699591',
    SilverFish='C7D3C3',Bass='496A65',Ice='CBE2E0',Crab='C8563A',SeaSalt='DDDACE',
    ApronBlue='254B63',Sandbar='F4C6A0',Rattan='B37A41',Latte='A5643F',Mist='D2E3DE')
for key in SIZE:
    note={
        'Jam-jar':'Fruit preserve with a checked cloth lid.',
        'Honey-pot':'Apiary jar with a stamped bee label.',
        'Tea-caddy':'Square tea tin with a fitted lid.',
        'Tea-cup':'Blue stoneware cup with a loop handle.',
        'Ginger':'Branched root for the spice stall.',
        'Citrus-half':'Cut orange with nine segments.',
        'Pepper-mill':'Turned grinder with a brass screw.',
        'Portobello':'A dark cap with exposed gills.',
        'Chanterelle':'Lobed golden mushroom.',
    }.get(key, key.replace('-',' ')+' from the stand builder. Place individually or fill a tray.')
    item(key,note,'Stock')(lambda b,k=key:new_good(b,k))

def leaves(b,z,depth,width,rise,count,mat=('Basil','Leaf','Sprig')):
    for j,(u,v) in enumerate(ring(count)):
        blade(b,mat[j%len(mat)],(0,0,z),(u*depth,v*depth,z+rise*(.88+.2*sin(4*j))),width,.3*j)

@item('Beet','Purple root with ribbed stems.')
def beet(b):
    b.turn('Beet',0,0,[(0,.003),(.017,.009),(.03,.023),(.052,.049),(.075,.048),(.092,.022)],13,True)
    for i,(x,y) in enumerate(ring(5)):
        b.pipe('Berry',[(0,0,.083),(.019*x,.019*y,.119),(.06*x,.06*y,.172)],[.005,.004,.002],6)
        blade(b,('Leaf','Basil')[i%2],(.02*x,.02*y,.119),(.074*x,.074*y,.168+.058*cos(i*2.31)),.026,i)

def folded_leaf(b,mat,r,h,s,base=.003,roll=0):
    # Curled margin and folded spine, modelled on both faces.
    stations=[]
    for i in range(10):
        t=i/9
        w=(.06+sin(t*pi*.95)**.64)*s
        x=r*(sin(t*1.929)+.22*t-roll*max(0,t-.59)**1.3)
        z=base+h*(1-cos(t*1.59))
        dx=r*(1.929*cos(t*1.929)+.22-1.3*roll*max(0,t-.59)**.3)
        dz=h*1.59*sin(t*1.59)
        d=.0011/max(.000001,(dx*dx+dz*dz)**.5)
        stations.append([(x+(u*.005-d*a)*dz*d/.0011,w*v,z+(-u*.005+d*a)*dx*d/.0011) for u,v,a in
                         [(0,-1,-1),(1,0,-1),(0,1,-1),(0,1,1),(1,0,1),(0,-1,1)]])
    b.skin(mat,stations,True)
    b.pipe('Sprout',[(a[4][0]+.001,0,a[4][2]) for a in stations[:-2]],.00176,5)

@item('Savoy','Curled outer leaves around a pale cabbage heart.')
def cabbage(b):
    b.oval('Sprout',0,0,.078,.082,.079,.078,14,8)
    for j in range(11):
        with b.at(az=j*2.4):folded_leaf(b,('Basil','Peel','Leaf','Sprig')[j%4],.083-.002*j,.094+j*.006,.065,base=.009,roll=j*.12)

@item('Cucumber','A slightly curved cucumber with a line of pale seeds.')
def cucumber(b):
    b.pipe('Basil',[(-.134,0,.029),(-.121,0,.03),(-.057,.009,.034),(.048,.008,.033),(.106,-.004,.028),(.122,-.006,.026)],
           [.006,.024,.034,.033,.026,.012],12)
    vs=b.layers[b.layer][0][-72:]
    inv=b.matrix.inverted()
    def green_bump(a,d,k):
        point=(inv@vs[12*a+k]).lerp(inv@vs[12*(a+1)+k],d)
        b.oval('Thyme',*point,.003,.002,.0021,7,4)
    for i in (1,2,3):
        green_bump(i,.24,11)
        green_bump(i,.64,0)
        green_bump(i,.46,10)
        green_bump(i,.79,1)

@item('Leek','White stalk splitting into broad flat leaves.')
def leek(b):
    b.turn('Sash',0,0,[(0,.018),(.017,.025),(.081,.019),(.166,.022)],10,True)
    b.turn('Sprig',0,0,[(.145,.021),(.171,.022),(.206,.016)],10,True)
    for k in range(6):
        with b.at(az=k*2.42):
            b.loft(('Sprig','Leaf','Basil')[k%3],[[(x+u,v,z) for u,v in rect(.006,w)] for x,w,z in
            [(0,.018,.17),(.012,.031,.209),(.021+k*.006,.037,.271+k*.005),(.049+.007*k,.006,.313-.017*sin(k))]],True)

@item('Aubergine','Glossy aubergine tapering to a green cap.')
def aubergine(b):
    body(b,'PlumSkin',[(0,.016,.017),(.019,.041,.039),(.061,.05,.048),(.115,.034,.033,-.006),
        (.153,.028,.027,-.019),(.176,.014,.014,-.022)],16)
    with b.at(0,-.022,.174,rx=.28):
        calyx(b,.004,.037,6)
        b.pipe('Leaf',[(0,0,-.01),(0,0,.005),(.009,.004,.031)],[.018,.013,.005],7)

@item('Sweetcorn','Partly shucked cob with individually modelled kernels.')
def corn(b):
    b.turn('Vanilla',0,0,[(0,.017),(.038,.03),(.159,.025),(.21,.006)],9,True)
    for i in range(10):
        z=.043+i*.0168
        r=.029-.007*(i/9)**2
        for k,(u,v) in enumerate(ring(10)):
            b.oval(('Pollen','Buttercup','Maize','Pollen')[(k+2*i)%4],r*u,r*v,z,.0093,.0093,.0095,5,3)
    for j in range(6):
        with b.at(az=.62*j-.11):folded_leaf(b,('Sprig','Thyme','Sprout')[j%3],.045,.128+.039*cos(j),.025,base=.013)
    leaves(b,.023,.098,.021,.129,3)

@item('Potato','Oval potato with a few shallow eyes.')
def potato(b):
    b.oval('Root',0,0,.041,.066,.044,.041,13,7)
    for x,y in ((-.031,-.008),(.036,-.007),(.017,.025),(-.013,-.026),(.007,.006)):
        z=.041*(1+sqrt(1-(x/.066)**2-(y/.044)**2))
        b.oval('Caramel',x,y,z-.0009,.004,.003,.0019,7,4)
    b.oval('Root',0,0,.006,.026,.013,.006,7,4)

@item('Pea-pod','Open pod with six peas.')
def pod(b):
    for sign in (-1,1):
        b.pipe('Peel',[(.021*i,sign*.012*(1-(i/4)**2),.011+.006*(i/4)**2) for i in range(-4,5)],
            [.002,.007,.011,.011,.011,.011,.011,.007,.002],7)
    for k in range(6):
        b.oval('Sprout',.021*(k-2.5),0,.021,.0108,.011,.011,9,5)
    b.pipe('Basil',[(.081,0,.017),(.088,.006,.023),(.088,.016,.027)],.003,6)

@item('Bell-pepper','A four-lobed pepper with a bent stalk.')
def pepper(b):
    lobed(b,'Poppy',[(0,.029),(.013,.043),(.068,.048),(.087,.043),(.095,.024),(.087,.012)],4,.114)
    b.pipe('Leaf',[(0,0,.084),(0,0,.11),(.017,0,.124)],[.013,.008,.006],7)
    calyx(b,.096,.022,4)

@item('Melon','Green melon with tapered radial stripes.')
def melon(b):
    b.oval('Forest',0,0,.127,.121,.12,.127,24,14)
    for j in range(10):
        with b.at(az=TAU*j/10):
            b.pipe('Thyme',[(.121*sin(i*pi/16),.007*sin(i*1.17),.127*(1-cos(i*pi/16))) for i in range(1,16)],
              [.002+.006*sin(i*pi/16) for i in range(1,16)],7)
    b.pipe('Stem',[(0,0,.25),(.002,0,.262),(.017,0,.266)],.004,6)

@item('Melon-slice','A watermelon wedge with a white inner rind and dark seeds.')
def wedge(b):
    for r,depth,mat in ((.124,.044,'Basil'),(.112,.045,'Cloud'),(.105,.046,'Watermelon')):
        b.profile(mat,[(r*cos(i*pi/18),.124+(.124-r)*.055-r*sin(i*pi/18)) for i in range(19)],-depth/2,depth/2)
    for i in range(10):
        a=(.57+i)*pi/10
        for side in (-1,1):
            b.oval('Chocolate',.081*cos(a),side*.023,.125-.079*sin(a),.0024,.0016,.0042,7,4)

@item('Grapes','Tapering cluster of grapes with vine leaves.')
def grapes(b):
    for i,(n,r) in enumerate(((1,0),(4,.018),(6,.03),(7,.032),(5,.021))):
        for k,(x,y) in enumerate(ring(n)):
            with b.at(az=i*.42):
                b.oval(('Blueberry','Bilberry','PlumSkin')[(i+k)%3],r*x,r*y,.016+i*.021,.016,.016,.016,8,5)
    b.pipe('Stem',[(0,0,.09),(.003,.001,.113),(.021,.004,.133)],.004,6)
    leaves(b,.112,.055,.021,.006,5)

@item('Cherry-pair','Two cherries joined by a forked stem.')
def cherries(b):
    for s in (-1,1):
        b.oval('Cherry' if s==-1 else 'Poppy',s*.017,0,.017,.017,.016,.017,12,6)
        b.pipe('Stem',[(s*.017,0,.03),(s*.013,0,.059),(0,0,.084)],.0016,6)
    blade(b,'Leaf',(0,0,.084),(.04,.012,.089),.013,1.41)

@item('Pineapple','Diamond-textured fruit with a crown of pointed leaves.')
def pineapple(b):
    b.turn('Caramel',0,0,[(0,.044),(.019,.061),(.104,.071),(.168,.058),(.193,.033)],13,True)
    for j in range(8):
        r=.049+.017*sin((j+.31)*pi/8)
        with b.at(az=j*.28):
            for i,(u,v) in enumerate(ring(11)):
                with b.at(u*r,v*r,.021+.021*j,i*TAU/11):
                    b.oval('Maize' if (i+3*j)%4 else 'Mustard',0,0,0,.01,.017,.021,6,4,False)
    b.turn('Basil',0,0,[(.173,.028),(.212,.019)],8)
    for j in range(3):leaves(b,.173+.014*j,.082-.02*j,.021,.076+.032*j,9,('Basil','Olive','Leaf'))

@item('Fig','A halved fig with seeded pink flesh.')
def fig(b):
    for mat,rx,ry,z in [('PlumSkin',.04,.044,0),('Vanilla',.037,.04,.003),('Rose',.031,.034,.005)]:
        outline=[(rx*u*(1-.28*v),ry*v+ry*.38*max(0,v)**5) for u,v in ring(18)]
        b.slab(mat,outline,0 if not z else .018,.021+z)
    for j in range(17):
        r=.026*sqrt(j/17)
        b.oval('Almond',r*cos(2.4*j),r*sin(2.4*j),.026,.0018,.002,.001,5,3)

@item('Avocado-half','Open avocado with a round stone.')
def avocado(b):
    for mat,s,z in [('Forest',1,.039),('Sprout',.93,.04),('Vanilla',.759,.041)]:
        b.loft(mat,[[(.048*u*(1-.38*v)*s*k,.075*v*s*k,h) for u,v in ring(20)] for h,k in
                    ([(0,.3),(.017,.83),(z,1.)] if s==1 else [(.037,.91),(z,1.)])],True)
    b.oval('Sienna',0,-.021,.036,.026,.026,.024,14,7)

@item('Rhubarb','A tied bunch of rhubarb stalks.')
def rhubarb(b):
    for i,(x,y) in enumerate(ring(6)):
        b.pipe('Berry' if i%2 else 'Rose',[(.021*x,.021*y,0),(.019*x,.019*y,.111),(.035*x,.035*y,.212+.032*y)],[.011,.009,.012],7)
        blade(b,'Sprig',(.034*x,.034*y,.201+.032*y),(.078*x,.078*y,.265+.028*x),.025,i)
    b.band('Loop',0,0,.114,.028,.003,12)

def brassica(b,white=True):
    b.turn('Sprig',0,0,[(0,.026),(.039,.027),(.079,.035),(.096,.049)],10,True)
    mat='Clotted' if white else 'Basil'
    for i in range(18):
        r=.077*sqrt(i/18)
        x,y=r*cos(i*2.4),r*sin(i*2.4)
        z=.156-.74*r
        b.rod('Sprout',(x*.16,y*.16,.061),(x,y,z),.013,6)
        for j in range(4):
            a=j*2.38+i*.77
            b.oval(mat if j!=1 else 'Linen' if white else 'Leaf',x+.014*cos(a),y+.014*sin(a),z+.011*sin(j),
                   .021,.021,.023,6,4)
    if white:leaves(b,.015,.119,.046,.113,9)

@item('Cauliflower','Cream curds cradled by broad green leaves.')
def cauliflower(b):brassica(b)

@item('Broccoli','Clustered green florets and a branching stem.')
def broccoli(b):brassica(b,False)

@item('Artichoke','Spiralled bracts and a cut stem.')
def artichoke(b):
    b.turn('Thyme',0,0,[(0,.014),(.039,.017),(.068,.044),(.103,.04),(.128,.015)],11,True)
    for i in range(29):
        with b.at(az=2.4*i):
            x=.034-.00076*i
            blade(b,('Olive','Leaf','Sprout')[i%3],(x*.48,0,.036+i*.0023),(x*1.76,0,.102+i*.0015),.023,0)

@item('Asparagus','Tips of asparagus tied in a market bunch.')
def asparagus(b):
    for i in range(14):
        r=.029*sqrt(i/14)
        x,y=r*cos(i*2.4),r*sin(i*2.4)
        h=.209+.024*cos(i*1.69)
        b.rod('Sprig',(x,y,0),(x,y,h),.0076,7)
        b.turn('Basil',x,y,[(h-.021,.007),(h-.006,.009),(h+.017,.003)],7,True)
    for h in (.056,.144):b.band('Loop',0,0,h,.034,.003,14)
