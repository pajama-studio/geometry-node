"""Joinery and furnished rooms. All dimensions are local metres."""
from math import pi,cos,sin
from mathutils import Matrix
class Rooms:
    def cut(self,x0,x1,z0,z1):
        self.gaps[self.elevation].append((x0,x1,z0,z1))
    def open_sash(self,x,z,w,h,trim):
        self.cut(x-w*.5+.021,x+w*.5-.021,z-h*.5+.019,z+h*.5-.019)
        for e in (-1,1):
            self.box('Oak',x+e*(w/2-.013),.084,z,.054,.283,h+.019)
            self.box('Oak',x,.086,z+e*(h/2-.012),w-.067,.282,.061)
            self.box('Ivory',x+e*w/2,.23,z,.096,.052,h+.063)
        self.box('Ivory',x,.21,z-h/2,w+.179,.176,.059)
        self.box('Ivory',x,.23,z+h/2,w+.111,.059,.074)
    def course(self,m,z,d,h):
        length=5.32+d
        for e in (-1,1):
            self.box(m,3,3+e*(length/2-.091),z,length,.182,h)
            self.box(m,3+e*(length/2-.086),3,z,.172,length-.345,h-.001)
    def wall_panels(self,idx,color,height):
        for k,holes in enumerate(self.gaps):
            self.group='Street wall' if k==0 else 'Party and yard walls'
            self.face(k)
            edges=(.221,5.099) if k%2 else (0,5.32)
            xs=sorted(set(list(edges)+[p[i] for p in holes for i in range(2)]))
            inside='Salt' if k!=2 else {1:'Honey plaster',2:'Sage plaster',3:'Salt',4:'Ice',5:'Sage plaster',6:'Sand',7:'Rose plaster'}[idx]
            def panel(a,b,l,u):
                if b-a<.0001 or u-l<.0001:return
                self.block(color,a,b,.0,.206,l,u)
                self.block(inside,a,b,.205,.222,l,u)
            for a,b in zip(xs,xs[1:]):
                low=.167
                for l,u in sorted((l,u) for x,y,l,u in holes if x<(a+b)*.5<y):
                    panel(a,b,low,l)
                    low=max(u,low)
                panel(a,b,low,height-.081)
            self.box('Walnut',2.66,.118,height-.078,edges[1]-edges[0],.236,.056 if k%2 else .062)
            self.emit('Wall returns')
    def floorboards(self,z,upper=False):
        def lay(x1,x2,y1,y2,n):
            self.block('Walnut',x1,x2,y1,y2,z-.158 if upper else z-.034,z-.017)
            for i in range(n):
                self.block(('Deck','Deck','Oak','Teak','Deck','Oak')[i%6],x1,x2,
                      y1+(y2-y1)*i/n+.002,y1+(y2-y1)*(i+1)/n-.002,z-.022,z)
        if upper:
            lay(.531,5.471,.531,2.02,7)
            lay(.531,4.368,2.02,4.539,12)
            lay(.531,5.471,4.539,5.471,5)
            lay(5.361,5.471,2.02,4.539,12)
            for i in range(10):
                self.box('Oak',4.337,2.031+i*.276,z+.396,.047,.047,.793)
            self.box('Walnut',4.337,3.263,z+.784,.082,2.592,.079)
            for i in range(4):self.box('Oak',4.535+i*.273,1.99,z+.396,.047,.047,.793)
            self.box('Walnut',4.879,1.99,z+.784,1.132,.076,.079)
        else:lay(.511,5.489,.511,5.489,24)
        self.emit('Floorboards',.003)
    def stair(self):
        h=(3.532-.205)/16
        step=.212
        for i in range(16):
            y=1.126+i*step
            z=.205+(i+1)*h
            self.box('Oak',4.87,y+.105,z-.031,.938,.227,.062)
            self.box('Deck',4.87,y+.028,z-h/2-.021,.919,.036,h)
            if i%2==0:self.box('Teak',4.424,y+.044,z+.343,.043,.043,.707)
        for x in (4.451,5.297):
            self.rod('Walnut',(x,1.137,.268),(x,4.486,3.501),.094,8)
        self.rod('Oak',(4.424,1.126,1.03),(4.424,4.505,4.327),.044,8)
        self.emit('Oak stairs',.004)
    def rug(self,x,y,w,h,tone):
        for i,(m,c) in enumerate([(tone,0),('Linen',.126),(tone,.181)]):
            self.box(m,x,y,.008+.005*i,w-c,h-c,.007)
        for s in (-1,1):
            for j in range(7):
                a=x+w*(j-3)/9
                self.rod("Cord",(a,y+s*h*.5,.009),(a,y+s*(h*.5+.061),.009),.013,6)
    def table(self,x,y,w,d,h=.798):
        for i in (-1,1):
            for j in (-1,1):
                self.box('Teak',x+i*(w*.5-.097),y+j*(d*.5-.091),h*.47-.0002,.09,.09,h*.94+.0004)
        self.box('Walnut',x,y,h-.113,w-.112,d-.105,.129)
        self.box('Oak',x,y,h-.039,w,d,.078)
    def chair(self,x,y,back=1):
        self.table(x,y,.483,.46,.463)
        if back:
            for s in (-1,1):self.box('Teak',x+s*.188,y+.195*back,.699,.044,.053,.533)
            self.box('Oak',x,y+.195*back,.857,.449,.069,.157)
    def lampstand(self,x,y,h,shade):
        self.turn('Brass',x,y,[(h-.0004,.183),(h+.042,.174),(h+.092,.066)],16)
        self.rod('Bronze',(x,y,h+.079),(x,y,h+.736),.022)
        self.turn(shade,x,y,[(h+.468,.259),(h+.535,.226),(h+.781,.134)],20)
        self.turn('Brass',x,y,[(h+.461,.262),(h+.483,.257)],20)
        self.bead('Bulb',x,y,h+.475,.087,n=10)
    def leaves(self,x,y,z,m='Aegean'):
        self.turn(m,x,y,[(z-.0003,.101),(z+.231,.153),(z+.269,.159)],12)
        for i in range(9):
            a=2.4*i
            dest=(x+.182*cos(a),y+.172*sin(a),z+.41+.097*cos(5*a))
            self.rod('Myrtle',(x,y,z+.215),dest,.013,5)
            self.oval(('Myrtle','Fern','Apple')[i%3],dest,(.083,.082,.113),7)
    def books(self,x,y,z,n):
        for i in range(n):
            h=.191+.079*(i%3)
            self.box(('Aegean','Merlot','Oak','Frame','Linen')[i%5],x+i*.069,y,z+h/2-.0004,.064,.171,h)
            self.box('Gold',x+i*.069,y-.087,z+.074,.051,.011,.019)
    def bowl(self,m,x,y,z,h=.271):
        self.turn(m,x,y,[(z-.00035,.063),(z+.185*h,.11),(z+.545*h,.123),(z+.79*h,.064),
                         (z+.925*h,.058),(z+h,.076)],14)
        self.turn('Dark',x,y,[(z+h-.011,.058),(z+h+.001,.054)],12)
    def clockface(self,x,y,z,r):
        for m,k,d in [('Walnut',1,.059),('Brass',.907,.071),('Chalk',.816,.078)]:
            self.rod(m,(x,y,z),(x,y-d,z),r*k,24)
        for j in range(12):
            a=j*pi/6
            self.bead('Dark',x+r*.673*cos(a),y-.088,z+r*.673*sin(a),.016,n=6)
        self.rod('Brass',(x,y-.069,z),(x,y-.121,z),.021)
        for a,f in ((.648,.58),(2.34,.419)):
            self.rod('Soot',(x,y-.103,z),(x+r*f*cos(a),y-.103,z+r*f*sin(a)),.016,7)
    def dresser(self,x,y,w,what,low=False):
        h=.713 if low else 2.162
        for i in (-1,1):self.box('Teak',x+i*(w-.066)/2,y,h*.5-.0002,.067,.449,h+.0004)
        self.box('Deck',x,y+.198,h*.5-.0002,w,.046,h+.0004)
        self.box('Walnut',x,y,.333,w,.413,.666)
        for i in range(3):
            u=x+(i-1)*w/3
            self.box('Oak',u,y-.212,.354,w/3-.055,.056,.578)
            self.bead('Brass',u,y-.263,.421,.038,n=7)
        for i in range(1 if low else 4):
            z=.688+.483*i
            self.box('Teak',x,y,z-.033,w,.47,.066)
            if i==3:break
            if what=='books' and i!=1:self.books(x-w*.41,y-.051,z,int(w*.76/.069))
            elif what=='clock':
                for j in (-1,0,1):
                    self.box('Teak',x+j*w*.307,y,z+.052,.423,.208,.11)
                    self.clockface(x+j*w*.307,y,z+.241,.177)
            else:
                for j in range(5 if w>1.48 else 3):
                    u=x+(j-2)*w*.184 if w>1.48 else x+(j-1)*w*.296
                    if what=='bread':self.loaf(u,y,z)
                    else:self.bowl(('Basin','Chalk','Pot','Sea','Ivory')[(i+j)%5],u,y-.029,z,.269+.098*(j%2))
    def loaf(self,x,y,z):
        self.oval('Ash',(x,y,z+.0954),(.184,.124,.096),10)
        for u in (-.074,0,.074):
            self.rod('Linen',(x+u-.027,y-.083,z+.1494),(x+u+.023,y+.045,z+.1894),.013,6)

    def bed(self,x,y,tone):
        for i in (-1,1):
            for j in (-1,1):
                self.box('Oak',x+i*.646,y+j*.969,.055,.116,.116,.111)
        self.box("Teak",x,y,.296,1.464,2.138,.456)
        self.box("Walnut",x,y+1.026,.56,1.503,.094,1.105)
        self.box("Linen",x,y,.559,1.433,2.003,.17)
        self.box(tone,x,y-.269,.635,1.479,1.483,.123)
        self.box('Lace',x,y+.419,.693,1.481,.167,.091)
        for s in (-1,1):self.oval('Sail',(x+s*.352,y+.704,.723),(.32,.209,.108),11)
    def sofa(self,x,y,tone):
        for i in (-1,1):
            for j in (-1,1):
                self.box('Teak',x+i*.849,y+j*.316,.038,.101,.099,.077)
        self.box('Oak',x,y,.233,1.987,.805,.376)
        self.box(tone,x,y+.329,.683,2.045,.243,.658)
        for s in (-1,1):
            self.box(tone,x+s*.911,y,.511,.182,.857,.481)
            self.box(tone,x+s*.411,y-.063,.464,.805,.603,.208)
            self.oval('Linen' if s==1 else 'Golden cloth',(x+s*.584,y+.083,.794),(.199,.139,.244),9)
    def desk(self,x,y,shade):
        self.table(x,y,1.81,.791)
        self.chair(x-.112,y+.667)
        self.lampstand(x-.56,y,.798,shade)
        self.books(x+.373,y+.01,.798,6)
        self.box('Paper',x-.028,y-.126,.807,.462,.298,.018)
        self.rod('Blue',(x-.156,y-.196,.83),(x+.133,y-.011,.83),.016,6)
    def dining(self,x,y):
        self.table(x,y,1.573,.88)
        for s in (-1,1):
            self.chair(x+s*.219,y+s*.671,s)
            self.turn('Ivory',x+s*.226,y+s*.24,[(.79765,.112),(.829,.173)],14)
            self.bowl('Basin',x+s*.519,y+.086*s,.798,.172)
        self.bowl('Merlot',x,y,.798,.39)
    def rooms(self,idx,color,z):
        self.wall_panels(idx,color,z)
        self.orient()
        self.group='Ground room'
        self.floorboards(.205)
        if z>6:self.stair()
        self.transform(0,0,.205)
        if idx==1:
            self.dresser(2.464,4.946,2.651,'clock',True)
            self.table(2.242,2.695,2.503,.892,.913)
            self.clockface(2.143,2.559,1.224,.319)
            self.lampstand(1.403,2.713,.913,'Ivory reveal')
            self.bowl('Brass',3.087,2.515,.913,.25)
            self.chair(2.541,3.518)
            self.box('Walnut',1.056,1.29,1.039,.726,.445,2.08)
            self.box('Oak',1.056,1.051,1.14,.582,.052,1.746)
            self.rod('Walnut',(1.056,1.062,1.848),(1.056,.994,1.848),.281,24)
            self.clockface(1.056,1.003,1.848,.36)
            self.rod('Brass',(1.056,.958,.59),(1.056,.958,1.512),.02)
            self.rod('Gold',(1.056,.911,.582),(1.056,.988,.582),.168,18)
        if idx==2:
            self.dresser(2.492,4.94,2.847,'china',True)
            self.dining(1.739,1.76)
            self.box('Teak',2.168,3.626,.537,2.641,.534,1.074)
            self.box('Oak',2.168,3.626,1.094,2.79,.721,.116)
            for x in (1.156,1.468,3.213):self.bowl('Bottle',x,3.64,1.152,.389)
        if idx==3:
            self.dresser(2.839,4.954,2.169,'bread',True)
            self.box('Red brick',1.083,4.351,.63,.971,1.38,1.261)
            self.oval('Sand',(1.09,4.373,1.187),(.55,.682,.633),14)
            self.rod('Soot',(1.09,3.659,1.183),(1.09,3.866,1.183),.346,20)
            self.rod('Bronze',(1.185,4.536,1.463),(1.185,4.536,z-.314),.176,14)
            self.table(3.925,2.352,2.383,.926,.937)
            for i in range(5):self.loaf(3.081+i*.412,2.334,.937)
            self.rod('Ash',(3.29,2.665,.998),(4.017,2.665,.998),.065)
        if idx==4:
            self.dresser(2.594,4.962,2.552,'pots',True)
            self.table(4.876,2.839,.751,2.533)
            for i in range(5):self.bowl(('Sea','Pot','Aegean')[i%3],4.863,1.911+.461*i,.798,.38+.16*(i%2))
            self.turn('Teak',2.713,2.326,[(0,.441),(.119,.433),(.155,.109),(.72,.135)],20)
            self.turn('Oak',2.713,2.326,[(.718,.431),(.804,.417)],24)
            self.bowl('Pot',2.713,2.326,.804,.496)
            self.chair(2.703,3.041,0)
        if idx in (5,7):
            self.rug(2.483,2.585,2.957,2.241,'Merlot' if idx==5 else 'Sea')
            self.sofa(2.539,3.593,'Sea' if idx==5 else 'Merlot')
            self.table(2.541,2.354,1.519,.644,.507)
            self.box('Paper',2.499,2.369,.5202,.446,.368,.027)
            self.bowl('Basin',2.958,2.343,.507,.184)
            self.table(1.166,3.537,.608,.621)
            self.lampstand(1.166,3.537,.798,'Ivory reveal')
            self.leaves(3.881,1.017,0)
            self.dresser(1.891,4.899,2.167,'books',True)
        if idx==6:
            self.table(3.097,2.885,3.553,1.604,.919)
            self.box('Lace',3.118,2.918,.9352,2.736,1.38,.033)
            for j in range(3):
                self.rod(('Sea','Sail','Rust')[j],(1.916+j*.286,2.198,1.069),(1.916+j*.286,3.639,1.069),.121)
            for i in range(8):
                x=1.113+i*.413
                self.rod(('Sail','Sea','Lace')[i%3],(x,4.968,-.00035),(x,4.968,1.982+.418*(i%3)),.163)
                self.rod('Brass',(x,4.968,.881),(x,4.968,.955),.171)
            self.chair(4.551,1.624,0)
        self.emit('Contents',.011)
        if z>6:
            self.group='Upper room'
            self.floorboards(3.532,True)
            self.transform(0,0,3.532)
            self.rug(2.614,2.689,2.587,2.091,'Sea' if idx in (2,7) else 'Merlot')
            if idx in (2,5):
                self.bed(1.546,4.183,'Rust' if idx==2 else 'Aegean')
                self.desk(2.811 if idx==5 else 1.892,1.534,'Ivory reveal')
                self.leaves(4.609,.959,0,'Pot')
                self.dresser(3.013,5.063,1.143,'books')
                self.table(2.749,3.971,.638,.592,.64)
                self.lampstand(2.746,3.978,.64,'Ivory reveal')
            elif idx==1:
                self.dresser(3.013,5.018,1.151,'books')
                self.desk(2.621,2.417,'Sea')
                self.leaves(1.078,1.322,0)
                self.leaves(3.948,4.462,0)
            elif idx==7:
                self.dining(2.262,2.388)
                self.dresser(2.97,4.933,1.134,'china')
                self.table(3.911,1.154,.661,.63,.784)
                self.leaves(3.911,1.154,.784)
            self.emit('Upper contents',.012)

