"""A stepped-gable bookshop with its own printing room and street kiosk."""
from joinery import *
PALETTE.update(BookRed='A94C3A',Papyrus='E9CE93',Printer='223E41',InkTeal='215150',GoldFoil='D2A154',
    Tanned='814529',Indigo='43415C',PrintGreen='498378',Album='97715F',BookBlue='4A6975',Gilt='F3BF64')
def folio_mark(b,x,y,z,m='Cream',frame='Claret',width=1.262):
    for s in (-1,1):
        w=width*.5
        for k,t in enumerate((frame,'Oat',m)):
            d=y-.032*k
            b.profile(t,[(x,z-w*.32),(x+s*.34*w,z-w*.194+k*.025),
                    (x+s*(w-.029*k),z-w*.293+k*.035),(x+s*(w-.029*k),z+w*.327),(x+s*w*.37,z+w*(.525+.045*k)),(x,z+w*.369)],d-.038,d+.011)
        for j in range(3):
            dz=z+(.22-j*.133)*w
            b.beam('Brass',(x+s*w*.196,y-.105,dz),(x+s*w*.411,y-.105,dz+w*.059),.018)
            b.beam('Brass',(x+s*w*.411,y-.105,dz+w*.059),(x+s*w*.774,y-.105,dz),.018)
    b.rod('GoldFoil',(x,y-.109,z-w*.325),(x,y-.109,z+w*.371),.022,8)
@books('Ink-and-Paper','Building','Gabled bookshop with a splayed glazed bay, brass book emblem and a full-depth print room.',(6,9),
        ((3.113,2.642,2.76,161),(3.341,6.609,2.879,172)))
def book_house(b):
    w,d,h=6,9,4.218
    front=[bay(2.122,2.552,.741,2.976,3),door(4.459,1.305,2.829,.154)]
    right=[win(1.974,1.743,.867,2.886,0,3),win(5.295,1.13,1.62,2.902),win(7.228,1.213,1.592,2.902)]
    rear=[door(1.829,1.549,2.705,.323,True),win(4.091,1.905,1.038,2.791,.318,3)]
    left=[win(2.513,2.656,1.026,2.91,0,4),win(6.878,1.671,1.568,2.91,0,2)]
    shell(b,w,d,h,[front,right,rear,left],('Dune','plain','InkTeal','Cornice'),'dark')
    with b.section('Front'):
        for u in (.769,3.586,5.235):
            b.box('InkTeal',u,.459,1.708,.169,.167,3.179,.008)
            b.box('Printer',u,.427,.291,.247,.227,.332,.013)
            b.box('GoldFoil',u,.413,2.999,.219,.232,.11,.008)
            b.box('InkTeal',u,.413,3.134,.238,.266,.174,.008)
        for j in range(3):
            b.box('InkTeal',1.281+j*.881,.456,.368,.889,.189,.496,.008)
            b.box('PrintGreen',1.281+j*.881,.347,.368,.726,.041,.307,.016)
        sash_sign(b,'INK AND PAPER',3,4.845,3.561,'Printer','Cream','Gilt',.24,.673)
        b.box('InkTeal',3,.377,3.938,5.212,.411,.145,-.013)
        lamp_on_wall(b,3.592,2.423,'InkTeal')
        for x,y,a,l in sides(w,d)[1::2]:
            with b.at(x,y,0,a):
                for u in (.928,8.072):drain(b,u,h,'Zinc')
                for u in [1.143,4.5,7.857]:
                    b.box('Cornice',u,.513,3.802,.158,.119,.401,.007)
                    b.beam('InkTeal',(u,.527,3.578),(u,.184,4.202),.093,.137)
                b.box('InkTeal',4.5,.488,.444,7.996,.118,.106,.006)
        with b.at(w,d,0,pi):
            lamp_on_wall(b,2.879,2.59)
            sash_sign(b,'PRINT ROOM',3,3.291,3.548,'InkTeal','Cornice','GoldFoil',.371,.522)
    pitch=2.057
    gable(b,w,d,h+.061,pitch,'Plaster','BurntUmber','ClayTile',False,.354)
    with b.section('Gables'):
        angle_letters(b,w,d,h-.022,'BurntUmber','Dune',2.611,6)
        with b.at(w,d,0,pi):
            for i in range(7):
                b.box('InkTeal',3,.277,h+.49+.125*i,1.13-.108*i,.097,.087,.009)
        for x1 in (1.76,4.24):
            b.box('Cornice',x1,.268,h+.343,.134,.116,.71,.012)
        b.box('Printer',3,.318,h+.854,1.777,.236,1.334,.067)
        b.box('GoldFoil',3,.196,h+.866,1.546,.051,1.163,.021)
        b.box('InkTeal',3,.172,h+.866,1.487,.055,1.123,.024)
        folio_mark(b,3,.145,h+.811)
        for j in range(2):b.box('InkTeal',3,.251,h+1.805+j*.172,.715-.239*j,.163,.086,-.009)
        spire(b,3,.451,h+2.582)
    with b.section('Roof'):
        surface=lambda x,y:h+.061+pitch*(min(x,w-x)-.354)/(w/2-.354)
        x0=1.531;y0=6.973
        chimney(b,x0,y0,h+.312,.713,.67,2.257,'Russet','BurntUmber')
        flashing(b,x0,y0,.719,.678,surface,'Copper')
@books('News-Kiosk','Structure','Open newsstand with inclined magazine rack and a side entrance.',(3,3))
def news_hut(b):
    for x in (.458,2.542):
        for y in (.726,2.514):
            b.box('Printer',x,y,1.249,.114,.126,2.498,.015)
            b.box('GoldFoil',x,y,1.071,.139,.154,.079,.007)
    b.box('InkTeal',1.5,2.514,1.147,2.088,.131,2.289,.009)
    b.box('InkTeal',.458,1.632,.738,.129,1.804,1.465,.011)
    b.box('PrintGreen',1.5,.758,.477,2.123,.413,.954,.019)
    b.box('Oak',1.5,.749,.972,2.286,.608,.104,-.017)
    for x in (.843,1.493,2.143):
        b.box('Printer',x,.539,.483,.576,.096,.763,.026)
        b.box('InkTeal',x,.482,.483,.526,.041,.683,.019)
    for i in range(3):
        b.box('WaxOak',1.5,2.334,.881+i*.43,2.016,.335,.066,.013)
        b.box('Brass',1.5,2.179,.952+i*.43,2.026,.022,.015)
        for u in (.515,2.485):b.box('Brass',u,2.179,.928+i*.43,.036,.021,.104)
    with b.section('Roof'):
        cap(b,3,3,2.517,3.288,'CopperRoof','Aqueduct',.121,1.234)
        b.box('InkTeal',1.5,.778,2.377,2.19,.14,.174,.013)
        placard(b,'NEWS',1.5,.704,2.351,2.222,.542,'Printer','Cornice','Brass')
