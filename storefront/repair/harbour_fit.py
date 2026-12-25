"""Migrate the two Quayside editions without changing any archived release."""
import os,sys
from pathlib import Path
H=Path(os.environ['HB'])
def batch(rel,rules):
    file=H/rel
    src=file.read_text()
    for key,change in rules:
        if src.count(key)!=1:raise ValueError((rel,key,src.count(key)))
        src=src.replace(key,change,1)
    file.write_text(src)
for d in [H,H/'dev',H/'block']:
    for file in d.iterdir():
        if file.suffix in ('.py','.html','.md'):
            t=file.read_text()
            s=t.replace('1.0.1','1.0.2').replace('2.0.1','2.0.2').replace('"version": (1, 0, 1)','"version": (1, 0, 2)')
            if s!=t:file.write_text(s)
batch('quayside.py',[
('course("Roof",-.19,DEPTH+.053,4.071,4.142','course("Roof",-.19,DEPTH+.053,4.066,4.142'),
('course("Roof",-.106,.026,4.142,4.184','course("Roof",-.106,.026,4.14,4.184'),
('y = -.174 if z<.5 else -.118','y = -.167 if z<.5 else -.115'),
('y= -.175 if dz<.549 else (-.189 if dz<.961 else -.131)','y= -.17226 if dz<.549 else (-.18625 if dz<.591 else (-.15675 if dz<.961 else -.11876))'),
('self.mesh("Rub",pts,[range(6)])','self.shape("Rub",[(p[0],p[2]) for p in pts],y,y+.0011)'),
('s*(a+.038),-.254','s*(a+.038),-.244'),
('s*(a+.038),-.267','s*(a+.038),-.260'),
('(c,-.065,.092),(c,-.072,.092)','(c,-.061,.092),(c,-.07,.092)'),
('(handle,-.07,.81),(handle,-.079,.81)','(handle,-.063,.85),(handle,-.074,.85)'),
('],-.653,-.649)','],-.6516,-.641)'),
('[(z+.024,.066)','[(z+.0219,.066)'),
('x,.923,z+.094,.23','x,.923,z+.093,.23'),
('self.mesh("Rub",pts,[range(len(pts))])','self.shape("Rub",[(p[0],p[2]) for p in pts],y,y+.0015)'),
('(-.873,.237,.021,.179),(-.839,.21,.013,.114),(-.884,.394,.009,.093)','(-.864,.237,.021,.179),(-.839,.21,.013,.114),(-.866,.394,.009,.093)'),
('(.823,.209,.033,.221),(.87,.219,.006,.093),(.805,1.063,.014,.089)','(.832,.209,.026,.221),(.86,.219,.006,.093),(.831,1.063,.014,.089)'),
('(.911,.212,.018,.087),(-.876,1.254,.011,.042)','(.846,.212,.018,.087),(-.856,1.254,.011,.042)'),
('mark(u,-.092,v,w,h)','mark(u,-.08929,v,w,h)'),
('mark(x,-.056,z,w,h)','mark(x,(-.0693 if -.777<=x<-.703 and .837<z<1.187 else (-.05485 if -.804<x<-.782 else -.05035)),z,w,h)'),
('(-.425,.905,.129,.009)','(-.425,.89,.129,.009)'),
('(-.71,1.074,.007,.085)','(-.71,1.074,.007,.085)'),
('(-.211,s*.043,.042)','(-.211,s*.040,.042)'),
('-.343*size,.401,1.034,.225','-.343*size,.401,1.0327,.225'),
('(x,s*.146,.249)','(x,s*.134,.251)'),
('(x-.051,s*.148,.245),(x+.051,s*.148,.245)','(x-.051,s*.134,.257),(x+.051,s*.134,.257)'),
('self.box("Pear",x,0,.296,.105,.443,.062)','self.box("Pear",x,0,.296,.105,.443,.065)'),
('for x in (-.49,.0,.49):\n            self.rod("Ash",(x,-.237,.711),(x,.237,.711),.014,8)','''for j in (3,7,11):
            # Each cross-spall bears on both frames at its own breadth.
            x,b,z=rows[j][-2]
            self.rod("Ash",(x,-b-.002,z),(x,b+.002,z),.014,8)'''),
('self.box("Ash" if i%2 else "Oak",.602+.018*i,-.173+.009*i,.023+.041*i,.807-.044*i,.129,.039)','self.box("Ash" if i%2 else "Oak",.602+.018*i,-.173+.009*i,.01922+.03884*i,.807-.044*i,.129,.039)'),
('def plan(u,v,dz=0):\n            return (u,v*.572-.301,.018+.26*(.5-.5*cos(min(1,v*2.32)*pi))+dz)','''def plan(u,v,dz=0):
            t=v*24
            j=min(23,int(t))
            def lift(e):
                return .018+.26*(.5-.5*cos(min(1,e*2.32/24)*pi))
            return (u,v*.572-.301,lift(j)+(t-j)*(lift(j+1)-lift(j))+dz)'''),
('plan(-.422,v,.006),plan(.422,v,.006)','plan(-.422,v,.00085),plan(.422,v,.00085)'),
('plan(u,v/24,.002)','plan(u,v/24,.00085)'),
('(.536-.035*i)*abs(v/24)**2.33,.004)','(.536-.035*i)*abs(v/24)**2.33,.00125)'),
])
batch('dev/street.py',[
('self.box("Bulb",0,.315,2.844,1.501,.041,.033)','''self.box("Bulb",0,.314,2.844,1.501,.041,.033)
        self.box("Bronze",0,.314,2.867,1.54,.061,.021)
        for u in (-.697,.697):
            self.rod('Bronze',(u,.314,2.871),(u,.314,3.35),.009,8)'''),
('((1.087,(-.672','((1.0852,(-.672'),('(1.692,(-.591','(1.6902,(-.591'),('(2.26,(-.692','(2.2582,(-.692'),
('b=z+h*.069','b=z+h*.0465'),
('s*.09,-.166,1.179','s*.09,-.149,1.179'),
('[(0,-.063,3.174)','[(0,-.021,3.174)')
])
batch('block/architecture.py',[
('self.tube(\'Ash\',row,.018)','''# Pinch the end frames towards the keel without overlapping the inside bend.
            self.tube('Ash',row,[min(.018,.0045+.075*(1-t*t)+.0026*abs(k)) for k in range(-8,9)])'''),
])
batch('block/district.py',[
('''                self.tube("Basin",[(1.154*cos(t)+radius*cos(pi*j/8),1.154*sin(t)+radius*sin(pi*j/8),
                            .614) for j in range(17)],.013,6)''','''                # Use one shared section at the seam of a continuous ripple.
                ring=[(1.154*cos(t)+(radius+.013*cos(k*TAU/6))*cos(j*TAU/24),
                       1.154*sin(t)+(radius+.013*cos(k*TAU/6))*sin(j*TAU/24),
                       .614+.013*sin(k*TAU/6)) for j in range(24) for k in range(6)]
                self.mesh("Basin",ring,[(6*j+k,6*((j+1)%24)+k,6*((j+1)%24)+(k+1)%6,
                                     6*j+(k+1)%6) for j in range(24) for k in range(6)],True)'''),
])

