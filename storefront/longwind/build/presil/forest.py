from field import *

def stump(b):
 n=(26,18,12)[b.lod]
 def bark(j):return (j%n)*TAU/n
 outer=[.34*(1+.059*sin(7*bark(j)))for j in range(n)]
 vertices=[]
 for z,k in [(0,1.19),(.113,1.044),(.471,1.0),(.621,.968)]:
  for i,r in enumerate(outer):
   a=bark(i);v=moved((0,0,z),ray(a),k*r)
   if z>.6:v=plus(v,(.006,.01,-.086 if i==n-2 else .012*sin(a)))
   vertices.append(v)
 c=len(vertices);vertices.extend([(.002,0,0),(.007,.004,.612)])
 faces=[];col=[]
 for j in range(3*n):
  nxt=j//n*n+(j+1)%n
  faces.append((j,nxt,nxt+n,j+n));col.append(['Bole','Bark','Teak','Cocoa','Cedar','Bark'][j%n%6]if j<2*n else 'Teak')
 for j in range(n):
  i=(j+1)%n
  faces.extend([(c,i,j),(c+1,n*3+j,n*3+i)]);col.extend(['Bark','Cut'if j not in[n-3,n-2]else 'Inner'])
 b.raw(vertices,faces,col)
 for rad in ([.054,.091,.172,.208,.252]if b.med else[.091,.208]):
  pts=[]
  for j in range(n):
   t=rad/(outer[j]*.968)
   pts.append(plus(mix(vertices[c+1],vertices[j+3*n],t),(0,0,.0017)))
  b.rope(pts,.005,'Bole' if rad>.2 else 'Wood',4,closed=True)
 for j in range(4):
  a=j*pi*.5+.413
  b.bar(moved((0,0,.038),ray(a),.387),moved((0,0,.282),ray(a),.278),.051,'Bark',6,.079)
def log(b,c,L,r,tilt=0):
 with b.at(c,rot=tilt,tilt=pi/2):
  b.cyl(Z,r,L,'Bark',14,b=.009)
  for s in SIDES:
   b.cyl((0,0,s*L/2),r*.856,.012,'Cut',14,b=.002)
   if b.med:
    b.tube((.002,-.004,s*(L/2+.006)),r*.501,r*.584,.006,'Wood',12)
    b.cyl((.011,.006,s*(L/2+.006)),r*.192,.01,'Cedar',8)
def logs(b):
 for t in SIDES:
  with b.at((0,t*.323,0)):
   footed(b,0,0,0,1.284,.139,.159,'Bole',.009)
   for s in SIDES:
    b.timber((s*.448,0,.046),(s*.613,0,.918),.107,.108,'Wood')
    b.timber((s*.604,0,.081),(s*.496,0,.391),.062,.093,'Plank')
 for i in range(4):
  for j in range(4-i):
   x=(j-(3-i)/2)*.24;z=.274+i*.201;v=.041*sin(i*7.23+j*2.47)
   log(b,(x,v,z),1.148+v*1.79,.119)
def carrier(b):
 b.stave((0,0,.032),(.681,.314,.064),1,3,b=.003)
 for s in SIDES:
  taper(b,(s*.316,0,.035),[(0,.051,.321,0,0),(.271,.048,.312,0,0),(.502,.049,.114,0,0)],'Juniper',.008)
  b.box((0,s*.141,.148),(.613,.038,.126),'Wood',.007)
 b.bar((-.353,0,.5),(.353,0,.5),.032,'Wood',10)
 for s in SIDES:
  with b.at((s*.141,0,.06)):
   m='Gum'if s==-1 else 'Glass'
   b.turned([(0,.086),(.03,.108),(.252,.109),(.291,.072),(.331,.07),(.345,.077),(.36,.075),(.359,.062),(.321,.061),(.289,.063),(.249,.094),(.021,.094)],m,16,smooth=True)
   if s<0:
    band(b,(0,0,.356),.081,.039,'Brass')
    b.cyl((0,0,.373),.068,.034,'Cocoa',12)
    b.tube((0,0,.175),.104,.112,.125,'Milk')
    letter(b,(0,-.107,.182),.132,.068,'Milk','Red')
   elif b.med:b.torus((0,0,.344),.071,.007,'Mist',16)
def tools(b):
 for s in SIDES:
  footed(b,s*.422,0,0,.163,.541,.091,'Bole')
  footed(b,s*.422,0,.066,.102,.095,1.163,'Wood')
 b.box((0,0,.993),(.981,.103,.162),'Juniper',.01)
 b.box((0,.016,.557),(.883,.071,.112),'Cedar',.007)
 for x in (-.304,-.177,.122,.249):
  b.bar((x,.021,1.005),(x,-.164,1.005),.021,'Brass',8)
 with b.at((-.267,-.084,.788),axes=xz(-.107)):
  b.box(Z,(.067,.039,.424),'Steel',.007)
  for s in SIDES:
   b.bar((0,0,s*.19),(.032,0,s*.286),.018,'Iron',6)
   b.bar((.026,0,s*.237),(.073,0,s*.443),.04,'Wood',8,.029)
 with b.at((.177,-.103,.817),axes=xz(.028)):
  b.bar((0,0,-.411),(0,0,.28),.036,'Cut',8)
  b.bar((-.151,0,.281),(.151,0,.281),.084,'Teak',12)
  for s in SIDES:
   b.bar((s*.116,0,.281),(s*.152,0,.281),.091,'Steel',12)
def filter_table(b):
 table(b,Z,1.38,.682)
 bucket(b,(-.077,-.023,.838),.181,.304,'Steel','Honey',False)
 for x in(-.367,.216):footed(b,x,-.032,.835,.048,.064,.579,'Bark',.005)
 with b.at((-.075,-.032,1.133)):
  b.turned([(-.05,.041),(.109,.049),(.258,.244),(.308,.245),(.312,.221),(.286,.21),(.124,.029),(-.05,.026)],'Tin',20,seal=False)
  b.torus((0,0,.287),.249,.013,'Pewter',22)
  for t in SIDES:b.bar((t*.219,0,.249),(t*.317,0,.249),.019,'Brass',8)
  if b.med:
   for q in range(-4,5):
    d=q*.043;x=sqrt(.232**2-d*d)
    b.bar((-x,d,.28),(x,d,.28),.005,'Pewter',5)
    b.bar((d,-x,.287),(d,x,.287),.005,'Steel',5)
  b.cyl((0,0,.161),.081,.067,'Gum',14,.145)
 bucket(b,(.464,.093,.838),.114,.197,'Juniper',None,False)
def postbox(b):
 b.turned([(0,.308),(.061,.328),(.134,.285),(.186,.243),(.713,.236),(.761,.288)],'Juniper',20)
 b.turned([(.72,.275),(.779,.303),(1.381,.301),(1.429,.29),(1.472,.316)],'Red',20)
 b.turned([(1.46,.344),(1.512,.337),(1.641,.197),(1.676,.066),(1.701,.038)],'Juniper',20)
 for z,r in [(.186,.251),(.766,.307),(1.439,.312)]:
  b.tube((0,0,z),r*.921,r,.038,'Brass',20)
 b.box((0,-.293,1.262),(.381,.061,.139),'Brass',.022)
 b.box((0,-.326,1.254),(.301,.038,.054),'Ink',.009)
 letter(b,(0,-.302,.981),.271,.179,'Milk','Chili')
 pin(b,(0,-.315,.842),.029,'Brass',.031)
 b.bar((.277,0,1.087),(.381,0,1.087),.056,'Iron',10)
 b.box((.356,0,1.341),(.038,.06,.546),'Marigold',.008)
 b.box((.457,0,1.593),(.235,.071,.153),'Ribbon',.014)
 if b.close:
  worn(b,(-.118,-.324,1.314),.098,.011,'Gold')
def pack(b,c=Z,w=.546,h=.641,d=.262,col='Juniper'):
 with b.at(c):
  taper(b,Z,[(0,w*.81,d*.784,0,0),(.067*h,w,d,0,0),(.693*h,w*.93,d*.96,.007,.004),(.837*h,w*.944,d*.9,.004,.006),(.88*h,w*.871,d*.829,.011,.004)],col,.043)
  b.box((0,-d*.493,h*.354),(w*.695,.082,h*.378),'Wood',.021)
  letter(b,(0,-d*.639,h*.534),w*.572,h*.257,'Milk','Chili')
  with b.at((0,-d*.133,.782*h),tilt=.346):
   b.box(Z,(w*.986,d*1.298,h*.167),'Bole',.042)
  b.rope([(-.121,0,h*.811),(-.094,.021,h*.977),(.016,.024,h),(.13,.018,h*.963),(.154,.013,h*.799)],.022,'Mocha',7)
  for s in SIDES:
   x=w*.29*s
   b.box((x,-d*.697,h*.464),(.061,.026,h*.465),'Teak',.009)
   b.box((x,-d*.74,h*.34),(.077,.024,.063),'Brass',.008)
   b.box((x,-d*.791,h*.337),(.05,.009,.032),'Bole',.004)
   ribbon(b,[(x,d*.33,.122*h),(x,d*.761,.209*h),(x,d*.976,h*.592),(x,d*.671,h*.789),(x,d*.341,h*.816)],.038,.016,'Rawhide',normal=A)
def fern(b):
 b.cyl((0,0,.031),.098,.062,'Earth',9,.076)
 b.rope([(0,0,.048),(.034,.021,.284),(.047,0,.457),(.006,0,.507),(-.034,0,.495),(-.045,0,.448),(-.019,0,.433),(-.001,0,.456)],.013,'Fresh',6,taper=.01)
 for i in range(8):
  u=ray(i*2.397);v=across(i*2.397);D=.41+.041*sin(i*4.5)
  pts=[(D*t*u[0],D*t*u[1],.036+.128*t+(.164+.037*i)*sin(t*2.748))for t in ramp(0,1,8)]
  b.rope(pts,.011,'Stem',6,taper=.004)
  for j in range(1,8):
   if not b.med and j in(2,4,6):continue
   for s in SIDES:
    stem=mix(pts[j],pts[j+1],.016 if s<0 else .317)
    vec=plus(scale(v,s*D*(.281-.022*j)),scale(sub(pts[j+1],pts[j]),1.18))
    blade(b,stem,vec,(.035 if b.med else .05)-.0018*j,('Leaf','Fern','Fresh','LeafLight')[(j+i)%4],twist=s*.16)
  blade(b,pts[-2],scale(sub(pts[-1],pts[-2]),2),.027,'Fern')
def mushroom(b):
 log(b,(0,0,.184),1.492,.184,pi/2)
 b.bar((.404,0,.238),(.593,.124,.542),.048,'Bark',8,.027)
 for i,(x,y,z,r) in enumerate([(-.548,-.153,.223,.169),(-.414,-.116,.315,.143),(-.147,-.18,.136,.098),(.197,-.086,.359,.113),(.344,-.17,.18,.144),(.443,-.11,.269,.098)]):
  with b.at((x,y,z),rot=.08*i,tilt=.125-.048*i):
   b.turned([(-r*.116,r*.41),(-r*.052,r*.854),(0,r),(.141*r,.96*r),(.238*r,.674*r),(.281*r,.218*r)],['Cream','Parchment','Milk','Rawhide'if i%2 else'Rust','Earth'],12)
def trail(b):
 footed(b,0,0,0,.131,.139,1.945,'Wood')
 b.box((0,0,1.92),(.179,.179,.097),'Juniper',.011)
 for i in range(2):
  with b.at((0,-.107,1.421+.287*i),rot=pi if i else 0):
   flat_front(b,Z,[(-.412,-.114),(.521,-.114),(.705,0),(.521,.114),(-.412,.114)],.106,'Green'if i else'Chili')
   for s in SIDES:
    flat_front(b,(.482,s*.053,0),[(-.073,-.084),(.014,-.084),(.119,0),(.014,.084),(-.073,.084)],.012,'Cream')
   face(b,(0,.053 if i else -.053,.0),.017,.018,'Brass',7)
   if b.med:
    with b.at((.197,.055 if i else -.055,0),rot=pi if i else 0):
     letter(b,Z,.198,.112,'Milk','Gum')
def tent(b):
 w=1.183;h=1.762;d=2.358
 b.box((0,0,.046),(w*2,d,.092),'Earth',.022)
 for s in SIDES:
  a=atan2(h-.108,w)
  along(b,(s*w/2,0,h/2+.053),hypot(w,h-.108)-.096,d+.147,.063,-s*a,'Canvas',.011)
  for t in SIDES:
   b.timber((s*w,t*(d*.5+.034),.084),(s*.036,t*(d*.5+.034),h-.029),.066,.092,'Wood')
   x=s*(w+.211);y=t*(d/2-.139)
   footed(b,x,y,0,.066,.074,.286,'Bark')
   b.rope([(s*w*.537,y,.889),(x,y,.226),(x,y,.094)],.013,'Rope',5)
 flat_front(b,(0,d*.5-.016,.062),[(-w,0),(w,0),(0,h-.083)],.058,'Sail')
 for s in SIDES:
  with b.at((s*.01,-d*.5-.021,.074)):
   poly=[(.578,0),(w,0),(0,h-.071)]
   if s<0:poly=[(-x,z)for x,z in poly[::-1]]
   flat_front(b,Z,poly,.049,'Parchment')
 b.bar((0,-1.357,h),(0,1.319,h),.052,'Bark',9)
 b.box((.126,0,.189),(.796,1.856,.213),'Juniper',.052)
 b.box((.136,.58,.344),(.625,.396,.144),'Milk',.061)
 with b.at((.12,-.638,.365),rot=pi*.5):
  face(b,Z,.122,.759,'Rust',17,b=.022)
  for t in SIDES:wheel(b,(0,t*.182,0),.132,.019,.049,'Bark',16)
def bridge(b,w=1.21,L=3,rail=True):
 b.info.update(length=L,approach='-X',deck=.247)
 for s in SIDES:b.box((0,s*(w*.5-.146),.101),(L,.153,.202),'Bark',.013)
 b.stave((0,0,.213),(L,w,.068),axis=0,boards=15 if rail else 17,b=.008)
 if rail:
  for j in range(4):
   x=-L*.451+j*L*.302
   footed(b,x,w*.5-.088,.136,.089,.105,.904,'Bole')
   b.stud((x,w*.5-.136,.933))
  b.box((0,w*.5-.089,.984),(L,.121,.092),'Teak',.014)
def line(b):
 for x in (-.74,.74):
  footed(b,x,0,0,.149,.159,1.197,'Bark',.012)
  b.box((x,0,1.183),(.172,.183,.081),'Red',.011)
 b.box((0,-.102,1.014),(1.733,.148,.146),'Teak',.014)
 for x in (-.74,.74):b.stud((x,-.176,1.028),.031)
 for i in range(3 if b.med else 1):
  b.rope([(.34+i*.038,-.106+.137*sin(t),.608+.495*cos(t))for t in ramp(0,TAU,21)[:-1]],.014,'Rope',6,closed=True)
def tube_case(b):
 with b.at((0,0,.114),rot=pi/2):
  face(b,Z,.097,.904,'Teak',16,b=.012)
  for s in SIDES:
   face(b,(0,s*.423,0),.109,.094,'Bole',16,b=.013)
   wheel(b,(0,s*.387,0),.114,.016,.021,'Brass',16)
  face(b,(0,-.472,0),.077,.017,'Paper',16,b=.004)
  wheel(b,(0,-.481,0),.046,.009,.011,'Wood',16)
  ribbon(b,[(0,-.38,.053),(.012,-.369,.275),(0,-.156,.42),(-.013,.107,.41),(0,.28,.244),(0,.386,.083)],.021,.017,'Rawhide',A)
def build(b):
 if b.n in(2,3):return tree(b)
 if b.n==9:return bucket(b,Z)
 if b.n==17:return lamp(b,Z,1.157,'Ink')
 if b.n==18:
  cone(b,Z,.095,.248);cone(b,(.109,.134,0),.069,.167,.461)
  b.cyl((-.262,-.093,.012),.018,.024,'Bole',7)
  b.rope([(-.263,-.094,.018),(-.144,.044,.022),(-.12,.21,.037),(-.047,.261,.113)],.018,'Bark',6,taper=.007)
  for j in range(7):
   blade(b,(-.144,.044,.022),(-.226+.026*j,.043+j*.022,.057+j*.016),.023,'Needle'if j%2 else 'Fern',bow=.125)
  return
 return {4:stump,5:logs,6:carrier,7:tools,8:filter_table,10:postbox,11:pack,12:fern,13:mushroom,14:trail,15:tent,16:bridge,19:line,20:tube_case}[b.n](b)
