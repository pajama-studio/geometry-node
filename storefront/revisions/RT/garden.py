"""Courtyard planting, benches, landmarks and pedestrian paths."""
from gallerykit import *
PALETTE.update(BlossomPink='EDB4AC',Spruce='3B695C',GrassDark='65824B',Meadow='91A857',Mulch='745136')
def linden(b,var):
    # Different branching habits. Silhouettes stay inside a single three metre tile.
    H=[3.308,3.042,3.526,3.92][var]
    m=['Walnut','Teak','Tusk','Teak'][var]
    a=['Vine','BlossomPink','Saffron','Spruce'][var]
    c=['Fennel','Petra','SiennaGold','Vine'][var]
    if var==3:
        b.rod('Walnut',(0,0,0),(0,0,3.343),.114,10)
        for z in (.278,.411,.603):b.band('Teak',0,0,z,.118,.013)
        for k in range(4):
            z=.667+.566*k
            r=.658-.095*k
            b.turn(c if k<2 else a,0,0,[(z,.487*r),(z+.109,r),(z+.672,.653*r),(z+1.394,.081*r)],11,True)
        return
    b.pipe(m,[(0,0,0),(-.029,.033,.321),(.074,.041,.871),(-.077,-.048,1.556),(.089,-.061,H-.542)],[.184,.146,.107,.093,.047],12)
    for j in range(5):
        with b.at(az=j*TAU/5):b.pipe(m,[(.014,0,.325),(.122,0,.083),(.318,0,.022)],[.109,.077,.019],8)
    for i in range(9):
        angle=2.388*i+.41*var
        z=1.143+i*.104
        radius=(.763-.05*i) if var!=2 else .479-.024*i
        top=H-1.194+.12*i+.106*sin(i*3.49)
        with b.at(az=angle):
            b.pipe(m,[(.014,0,z),(.321,.026,z+.21),(radius,0,top-.109),(radius+.041,.012,top+.071)],[.068,.039,.026,.017],8)
            r=.437+.073*cos(i*5.1) if var!=2 else .318+.06*cos(i*5.2)
            b.oval(c if i%3==0 else a,radius,0,top,r,r*.927,r*1.104,11,6)
            b.oval(a if i%3==0 else c,radius*.84,.262,top-.085,r*.792,r*.778,r*.72,10,5)
            if var==1:
                for j in [-1,0,1]:
                    b.oval('Ivory',radius+r*.887,j*.319*r,top+.083*cos(j+1),.053,.054,.051,8,5)
        if var==2:
            h=.113+.159*i
            steps=[(0,0,0,.184),(.321,-.029,.033,.146),(.871,.074,.041,.107),(1.556,-.077,-.048,.093)]
            p0,p1=next((a,d) for a,d in zip(steps,steps[1:]) if a[0]<=h<=d[0])
            t=(h-p0[0])/(p1[0]-p0[0])
            _,cx,cy,r=[a+(d-a)*t for a,d in zip(p0,p1)]
            with b.at(cx,cy,h,az=angle):b.oval('WalnutShade',r*.88,0,0,.028,.062,.014)
    b.oval(c if var else a,0,0,H-.212,.495,.536,.531,12,7)
def hedge(b,L=2.615,corner=False):
    for a in ([0,pi/2] if corner else [0]):
        with b.at(az=a):
            s=1 if a==0 else -1
            f=-L*.416 if corner else 0
            dx=(-.038 if a==0 else .217) if corner else 0
            width=L-(.536 if a and corner else .054)
            x=s*dx
            b.box('Tweed',x,s*f,.114,width,.473,.228,-.034)
            b.box('Mulch',x,s*f,.225,width-.074,.414,.028,.036)
            n=7 if not corner else 5
            for k in range(n):
                with b.at(x+(k+.5-n/2)*(width-.061)/n,f*s):
                    b.oval('Vine',0,0,.432,.249,.26,.317,12,6)
                    b.oval('Fennel' if k%3 else 'LeafMid',-.041,.037,.596,.258,.246,.197+.03*sin(k*1.596),11)
def flowerbed(b,c=0,w=1.833):
    pad(b,'Teak' if c else 'Travertine',0,0,.175,w,.509,.35,.089,.019)
    pad(b,'Mulch',0,0,.351,w-.064,.431,.039,.05,.009)
    for j in range(10):
        u=(j-4.5)*(w-.116)*.1
        v=.082*cos(j*2.891)
        h=.551+.137*sin(j*2.519)
        b.pipe('Vine',[(u,v,.358),(u-.023,v,.455),(u+.029,v-.041,h+.093)],.009,6)
        for t in (-1,1):
            with b.at(u,v,.422,az=t*1.383+j*.339,ry=-.42):b.oval('GrassDark' if j%2 else 'Dill',.078,0,0,.104,.036,.013,10,5)
        if c==0:
            blossom(b,u+.029,v-.041,h+.096,.072,'Oatmilk' if j%3 else 'Saffron',j)
        else:
            with b.at(u+.029,v-.041,h+.063):
                b.turn('Heather' if j%3 else 'Damson',0,0,[(0,.032),(.061,.045),(.157,.022)],9)
                b.oval('Crocus',0,0,.151,.022,.022,.03,8)
def low_pot(b):
    disc(b,'Teak',0,0,0,.351,.046)
    b.turn('Terra',0,0,[(.025,.219),(.099,.27),(.461,.382),(.492,.413),(.547,.411),(.549,.374)],24)
    disc(b,'Mulch',0,0,.526,.373,.016)
    for j in range(25):
        with b.at(z=.543,az=2.38*j,ry=-.503-.046*j):
            b.oval('Fennel' if j%2 else 'Cypress',.259,0,0,.328,.062,.022,11)
            b.rod('Dill',(.02,0,.024),(.533,0,.015),.005,6)
def fern_tub(b):
    pad(b,'Cypress',0,0,.315,.648,.648,.63,.076,.016)
    for s in [-1,1]:
        for j in range(5):
            x=(j-2)*.104
            b.box('Glaze',x,s*.326,.298,.077,.024,.487,-.009)
            b.box('Glaze',s*.326,x,.298,.024,.077,.487,-.009)
    pad(b,'Mulch',0,0,.631,.527,.527,.022,.063,.009)
    for j in range(13):
        with b.at(0,0,.613,az=j*2.412):
            h=.452+.277*sin(j*1.412)
            b.pipe('Vine',[(0,0,0),(.103,.032,h*.669),(.253,0,h),(.444,0,h-.093)],[.018,.015,.011,.008])
            for k in range(4):
                x=.156+k*.079
                for s in [-1,1]:
                    b.rod('Vine',(.252,0,h),(x,.067*s,h-.054+.043*cos(k-1.4)),.006,6)
                    with b.at(x,.057*s,h-.054+.043*cos(k-1.4),az=.784*s,ry=.265):
                        b.oval('Fennel' if k%2 else 'Vine',.027,0,0,.098,.038,.017,9,5)
def forest_dot(b):
    for i,(u,v) in enumerate(ring(9)):
        b.oval('LakeStone' if i%3==0 else 'Tweed',.353*u,.317*v,.046,.148,.112,.079+.026*sin(i),9,5)
    disc(b,'Mulch',0,0,0,.349,.083,15)
    for j in range(15):
        with b.at(az=j*2.38):
            x=.069+.186*(j%3)/3
            b.oval('Dill' if j%3 else 'LeafMid',x,0,.131,.173,.088,.121,9)
            if j%3:
                b.rod('Vine',(x,0,.177),(x,0,.304),.007,6)
                blossom(b,x,0,.304,.068,'Tusk' if j%4 else 'Petra',.8*j)
def grove_seat(b):
    # Full circular seat with an opening for a tree or a planter.
    for i in range(18):
        with b.at(az=i*TAU/18):
            b.slab('Teak' if i%3 else 'Beech',[(.449,-.074),(.921,-.154),(.921,.154),(.449,.074)],.407,.455)
            if i%3==0:b.box('Ironwork',.704,0,.206,.37,.072,.412,-.008)
    for r in [.501,.863]:b.band('Cypress',0,0,.385,r,.031,36)
def arc_seat(b):
    for j in range(13):
        with b.at(0,-1.854,0,az=(j-6)*.1):
            b.slab('Rattan' if j%2 else 'Beech',[(-.078,1.619),(.078,1.619),(.099,2.101),(-.099,2.101)],.393,.455)
            b.beam('Teak',(0,2.057,.331),(0,2.17,.945),.083,.046,.006)
            if j%4==0:
                pad(b,'Walnut',0,1.872,.199,.112,.422,.398,.023,.012)
    for z,y in [(.405,1.696),(.748,2.124),(.882,2.161)]:
        b.pipe('Walnut',[(y*sin(t*.051),-1.854+y*cos(t*.051),z) for t in range(-12,13)],.038,10)
def swing(b):
    for s in [-1,1]:
        for t in [-1,1]:
            b.beam('Teak',(1.137*s,.678*t,.034),(1.137*s,0,2.161),.123,.111,.011)
            pad(b,'Walnut',1.137*s,.678*t,.038,.177,.183,.076,.022,.009)
        b.beam('Teak',(1.137*s,-.379,.957),(1.137*s,.379,.957),.08,.08,.009)
        for v in [-.217,.195]:
            b.pipe('Tweed',[(.792*s,v,.437),(.816*s,.012,1.271),(.816*s,.0,2.087)],.017)
    b.box('Teak',0,0,2.114,2.597,.137,.132,-.009)
    for k in range(6):
        b.box('Cypress',0,(k-2.5)*.09,.438,1.723,.081,.049,-.009)
    for s in [-1,1]:b.box('Teak',.761*s,0,.401,.083,.556,.065,-.006)
    for s in [-1,1]:
        b.beam('Walnut',(.738*s,.221,.416),(.738*s,.331,.918),.046,.05,.004)
    for i in range(4):b.box('OldPine',0,.218+.025*i,.521+i*.121,1.722,.053,.11,-.011)
    # Three purlins and a pair of rafters carry the pitched canopy.
    with b.at(z=2.233,rx=.119):
        for y in (-.485,0,.485):
            b.box('Teak',0,y,-.053,2.543,.052,.052,-.005)
        for x in (-1.137,1.137):
            b.box('Teak',x,0,-.098,.078,1.249,.061,-.007)
    # Three purlins and a pair of rafters carry the pitched canopy.
    with b.at(z=2.233,rx=.119):
        for y in (-.485,0,.485):
            b.box('Teak',0,y,-.053,2.543,.052,.052,-.005)
        for x in (-1.137,1.137):
            b.box('Teak',x,0,-.098,.078,1.249,.061,-.007)
    for i in range(11):
        with b.at(x=(i-5)*.234,z=2.233,rx=.119):
            b.box('Tusk' if i%2 else 'Fennel',0,0,0,.232,1.341,.061,-.007)
def pergola(b):
    for s in [-1,1]:
        for t in [-1,1]:
            x,y=s*1.237,t*1.217
            b.box('Teak',x,y,1.309,.128,.126,2.618,-.011)
            pad(b,'Travertine',x,y,.193,.32,.314,.386,.041,.017)
            b.beam('Teak',(x,y,1.956),(.743*s,y,2.483),.089,.09,.008)
            b.beam('Teak',(x,y,1.956),(x,.727*t,2.524),.089,.09,.008)
        b.box('Walnut',0,s*1.218,2.52,2.959,.137,.147,-.009)
    for j in range(11):
        b.box('Beech',.269*(j-5),0,2.661,.093,2.916,.164,-.01)
def garden_arch(b):
    for s in [-1,1]:
        x=1.131*s
        for t in [-1,1]:
            pad(b,'Teak',x,.257*t,1.033,.087,.107,2.066,.015,.006)
            pad(b,'Tweed',x,.257*t,.098,.18,.171,.196,.031,.017)
        for j in range(7):
            b.box('Teak',x,0,.266+.253*j,.054,.567,.049,-.009)
            if j%2:
                b.oval('Vine',x,-.226,.284+.254*j,.143,.163,.23,11,6)
                b.oval('Petra',x,-.361,.294+.27*j,.067,.077,.067)
    for s in (-1,1):
        arch(b,'Walnut',0,2.033,1.186,.781,.085,.237*s-.044,.088,31)
    for i in range(13):
        a=i*pi/12
        b.box('Beech',1.142*cos(a),0,2.033+.735*sin(a),.078,.766,.071,-.007)
def fence(b,short=False):
    for s in (-1,1):
        b.box('Teak',s*1.373,0,.526,.123,.123,1.052,-.011)
        pad(b,'Walnut',s*1.373,0,1.071,.187,.193,.052,.023,.012)
        b.oval('Terra',s*1.373,0,1.148,.081,.081,.081,14)
    for z in ((.211,.817) if not short else (.299,.411)):b.box('Teak',0,0,z,2.818,.069,.099,-.006)
    if not short:
        for j in range(19):
            x=(j-9)*.137
            b.profile('Tusk',[(x-.052,.131),(x+.052,.131),(x+.052,.921),(x,.984),(x-.052,.921)],-.068,-.022)
    else:
        for i in range(11):
            b.oval('Vine' if i%3 else 'Fennel',.224*(i-5),.006,.417,.186,.221,.34,10,6)
def armgarden(b):
    bench(b,1.893,.537,.455,'Walnut','Teak',2)
    for s in (-1,1):
        x=s*.861
        b.rod('Cypress',(x,-.196,.314),(x,-.196,.685),.026)
        pad(b,'Cypress',x,.009,.682,.084,.54,.062,.038,.012)
for i,k in enumerate(('Linden','Pink-Cherry','Gold-Birch','Tall-Spruce')):
    putkit(k,'Plant',['Broad summer tree.','Spring flowering tree.','Narrow birch canopy with gold leaves.','Columnar evergreen.'][i],linden,i)
putkit('Clipped-Hedge','Plant','Straight low hedge in a stone trough.',hedge)
putkit('Hedge-Turn','Plant','Right-angle clipped hedge.',hedge,2.211,True)
putkit('Daisy-Bed','Plant','Ten flowering stems in a cream trough.',flowerbed,0,1.864)
putkit('Heather-Bed','Plant','A shorter timber planter with purple spikes.',flowerbed,1,1.495)
putkit('Court-Agave','Plant','Stiff ribbon leaves in a clay pot.',low_pot)
putkit('Fern-Planter','Plant','Square wooden planter with arching fronds.',fern_tub)
putkit('Rock-Garden','Plant','Small ring of stones and wildflowers.',forest_dot)
putkit('Tree-Seat','Seating','An open centre with a ring of timber slats.',grove_seat)
putkit('Curve-Bench','Seating','Curved outdoor bench with tubular handrail.',arc_seat)
putkit('Swing-Seat','Seating','A static suspended swing under a striped canopy.',swing)
putkit('Pear-Pergola','Structure','Four-post pergola for one three metre tile.',pergola,lot=(3,3))
putkit('Rose-Arch','Structure','Curved walk-through arch with a flowering vine.',garden_arch)
putkit('Picket-Run','Structure','Straight cream fence with ball finials.',fence)
putkit('Shrub-Rail','Structure','Short rail with a line of shrubs.',fence,True)
putkit('Park-Seat','Seating','A long slatted bench with painted armrests.',armgarden)

