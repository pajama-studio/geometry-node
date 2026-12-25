blue=(.194,.316,.333)
tan=(.71,.487,.319)
cream=(.762,.682,.56)
def card(i):
 angle=(3.72,-10.,5.282)
 if i in(1,3,4,16,17,18,20):angle=((-4 if i in(3,4)else 4.013),-10.,4.21)
 if i in(5,6,8,9,10,11,12,13,14):angle=(3.031,-7.445,6.378)
 if i==15:angle=(.81,-10.,3.41)
 if i==21:angle=(-2.79,-10.,3.77)
 if i in(23,25):angle=(2.81,-10.,2.04)
 f={1:69,2:49,3:102,4:72,5:32,6:45,7:9,8:70,9:34,10:45,11:65,12:72,13:51,14:58,15:69,16:65,17:37,18:91,19:114,20:81,21:74,22:42,23:33,24:67,25:77}[i]
 return dict(w=430,h=430,samples=5,view=angle,frame=f,paper=cream if i%5 in (4,0)else tan if i%5 in (1,2)else blue,temperature=(1.,.825,.641),ambient=.421,bias=-.707,margin=1.056)
chapter_ratio=.43


def loop(one):
 for src,key,view,h,p in [(1,'Pull',(4.03,-10.,4.316),483,tan),(8,'Iron',(3.,-8.,6.76),428,blue),(11,'Steam',(2.18,-8.,6.38),451,cream),(22,'Sushi',(2.67,-10.,7.11),288,cream),(24,'Lift',(4.553,-10.,3.05),572,blue)]:
  one(src,key,w=554,h=h,samples=5,view=view,paper=p,motion=True,ambient=.397,bias=-.732,margin=1.036)
def plates(one):
 one(1,'Noodles',w=1336,h=1320,view=(3.891,-10.,4.183),frame=65,margin=1.069,paper=tan,samples=10,ambient=.373,bias=-.713)
 for src,name,h,v,f in [
  ('Last-train-ramen','Ramen',1218,(4.02,-10.,4.589),52),
  ('Over-the-coals','Grill',1169,(-3.73,-10.,5.528),24),
  ('Supper-express','Express',1117,(2.785,-10.,3.049),58),
  ('Tea-counter','Cafe',1140,(4.337,-10.,6.713),30)]:
  one(src,name,w=1792,h=h,view=v,frame=f,margin=1.038,samples=12,paper=(.39,.499,.509) if name!='Cafe'else(.736,.61,.458),ambient=.36,temperature=(1.,.815,.631),bias=-.76)
 for i,key,w,h,v,f,p in [
  (8,'Fish',1032,988,(3.42,-9.32,6.067),68,blue),
  (11,'Bun',1032,992,(3.53,-9.021,7.2),71,cream),
  (12,'Fryer',1001,963,(3.18,-8.63,5.986),62,blue),
  (15,'Tea',1098,976,(.734,-10.,4.191),68,cream),
  (18,'Ice',981,1052,(3.381,-10.,4.271),81,blue),
  (19,'Cake',1023,966,(3.6,-10.,2.053),23,tan),
  (23,'Curtain',1207,898,(2.69,-10.,2.672),57,blue),
  (6,'Skewers',1040,968,(3.37,-8.,5.731),91,cream)]:
  one(i,key,w=w,h=h,view=v,frame=f,margin=1.069,paper=p,samples=10,ambient=.373,bias=-.713)
 for i,key,v,frames in [(1,'Pinch',(4.,-10.,3.167),[0,32,67]),(25,'Delivery',(1.75,-10.,3.371),[0,43,75])]:
  for j,f in enumerate(frames):
   one(i,key+str(j),w=668,h=607 if i==1 else 485,view=v,frame=f,focusframes=frames,paper=tan if i==1 else blue,ambient=.371,bias=-.725,margin=1.038,samples=7)
 for j in range(2):
  one(10,'Fritters'+str(j),l=j,w=848,h=700,view=(3.715,-8.319,6.931),frame=37,margin=1.052,paper=cream,ambient=.391,bias=-.743,samples=7)

