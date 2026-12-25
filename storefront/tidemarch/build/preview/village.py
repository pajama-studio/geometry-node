from walker import *
def shops():
 out={}
 for j,(name,w,d,h,col,trim,roof,gable) in enumerate([
  ('Sunrise bakery',5.16,3.79,3.72,'Porcelain','Sea','Tile',0),
  ('Clock repair',4.45,4.1,5.95,'Straw','Bottle','Sea',1),
  ('Pilot office',5.8,3.88,3.65,'Aqua','Ink','Rust',0),
  ('Tea loft',4.05,4.4,6.1,'Tile','Milk','Sea',1),
  ('Lamp foundry',5.55,4.2,4.31,'Brick','Ink','Iron',0),
  ('Sailmaker',4.8,3.63,3.98,'Milk','Peacock','Poppy',1)]):
  b=part(41+j,name,'Place on the deck. The door faces local -Y. Exterior with recessed window displays.')
  x=w/2;y=d/2
  b.box((0,0,.178),(w+.24,d+.24,.356),'Stone')
  b.box((0,0,h/2+.123),(w,d,h-.246),col)
  for s in [-1,1]:
   for k in [-1,1]:
    b.box((s*(x-.04),k*(y-.04),h*.5),(.174,.164,h),trim)
   with b.at(rot=s*pi/2):
    for k in [-1,1]:
     if j==4:roundwin(b,(k*y*.46,-x-.049,2.24),.497,'Brass')
     else:panel(b,k*y*.46,-x-.04,1.914,.87,1.4,trim,k<0)
     if h>5:panel(b,k*y*.46,-x-.046,4.606,.836,1.227,trim,k>0)
  with b.at(rot=pi):
   panel(b,-x*.45,-y-.04,1.67,1.044,1.312,trim,True)
   b.box((x*.48,-y-.066,1.339),(1.187,.182,2.41),'Sea')
   b.box((x*.48,-y-.138,.131),(1.324,.42,.262),'Stone')
   roundwin(b,(x*.48,-y-.13,1.908),.258)
   bolt(b,(x*.48-.359,-y-.195,1.086),.076)
   if h>5:
    for s in [-1,1]:panel(b,s*x*.448,-y-.036,4.646,.864,1.207,trim)
  with b.at(layer='Shopfront'):
   b.box((0,-y-.062,.618),(w-.12,.158,.724),trim)
   dx=-x+.921
   b.box((dx,-y-.126,1.409),(1.374,.255,2.622),trim)
   b.box((dx,-y-.267,1.349),(1.108,.066,2.429),'Tile' if j in (2,5) else 'Bottle')
   panel(b,dx,-y-.282,1.97,.801,.887,'Brass',True)
   b.box((dx,-y-.33,.115),(1.49,.743,.23),'Stone')
   bolt(b,(dx+.418,-y-.367,1.102),.086)
   width=w-2.028
   panel(b,.751,-y-.117,1.708,width,1.94,trim,j%2==0,False)
   for k in [-1,1]:b.box((.751+k*width/6,-y-.247,1.714),(.068,.103,1.87),'Milk')
   b.box((.742,-y-.246,2.134),(width-.087,.139,.068),'Milk')
   b.box((0,-y-.095,2.946),(w-.17,.237,.429),trim)
   b.box((0,-y-.241,3.157),(w,.318,.091),'LightBrass')
   if h>5:
    b.box((0,0,3.327),(w+.195,d+.193,.15),'Stone')
    for k in [-1,1]:
     panel(b,k*x*.467,-y-.094,4.639,1.181,1.62,trim,k>0)
     for s in [-1,1]:b.box((k*x*.467+s*.747,-y-.118,4.642),(.209,.185,1.552),'Sea')
  with b.at(layer='Roof',rot=0 if gable else pi/2):
   u=y if not gable else x;v=x if not gable else y
   rise=u*(.83 if gable else .604)
   with b.at((0,0,h-.052),tilt=pi/2):b.poly([(-u,0),(u,0),(0,rise)],-v,v*2,col)
   for s in [-1,1]:
    a=(0,0,h+rise-.045);f=(s*(u+.31),0,h-.05-rise*.31/u)
    b.timber(a,f,.221,(v+.242)*2,roof,B)
    for k in [-1,1]:b.timber(plus(a,(0,k*(v+.25),-.058)),plus(f,(0,k*(v+.25),-.058)),.186,.142,'Milk' if j!=4 else 'Tarnish',B)
    for q in range(1,5):
     p=linear(a,f,q/5)
     b.bar(plus(p,(0,-v-.24,.124)),plus(p,(0,v+.24,.124)),.043,'Copper' if roof not in ['Sea','Iron'] else 'Verdigris',5)
   b.bar((0,-v-.36,h+rise),(0,v+.36,h+rise),.14,roof,8)
   if gable:roundwin(b,(0,-v-.012,h+rise*.331),.32,'Brass')
   if j in (0,1,3,4):
    ht=h+rise
    b.box((u*.536,.57,ht-.218),(.516,.572,rise*.883+.96),'Stone' if j!=4 else 'Tarnish')
    b.box((u*.536,.57,ht+rise*.4415+.26),(.68,.74,.24),roof)
    b.box((u*.536,.57,ht+rise*.4415+.391),(.393,.405,.053),'Dark')
  out[41+j]=b
 b=part(48,'Striped shop blind','Shade a three metre window. Origin at the wall bracket.','Rear lintel')
 for j in range(9):
  x=(j-4)*.364;m='Sail' if j%2 else 'Poppy'
  b.timber((x,0,0),(x,-1.206,-.506),.086,.364,m,A)
  b.box((x,-1.188,-.595),(.364,.098,.218),m)
 for x in [-1.479,1.479]:b.bar((x,0,-.805),(x,-1.163,-.551),.043,'Brass')
 out[48]=b
 return out
def groves():
 out={}
 for i,name in [(91,'Wind oak'),(92,'Pencil pine')]:
  b=part(i,name,'Add a potted tree to the deck or a small courtyard.')
  b.cyl((0,0,.412),.599,.824,'Brick' if i==91 else 'Sea',10,r2=.763)
  b.cyl((0,0,.833),.821,.179,'Clay' if i==91 else 'Bottle',10)
  b.cyl((0,0,.918),.651,.048,'Beam',10)
  b.cyl((0,0,1.817),.182,2.297,'Beam',7,r2=.113)
  if i==91:
   for a,x,y in circle(.895,4,.621):
    b.bar((0,0,1.94),(x,y,3.303),.111,'Cedar',6,.074)
    orb(b,(x,y,3.358+x*.292),1.013,'Fern' if x<0 else 'LeafLight',7,1.06)
   orb(b,(.156,-.208,4.276),1.276,'Grass',8,1.1)
  else:
   b.turned([(1.753,.437),(2.458,.781),(4.226,.656),(6.26,.352),(7.171,.068)],['Bottle','Pine','Bay','Cypress'],9)
  out[i]=b
 return out
