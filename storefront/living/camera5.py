navy=(.184,.348,.417)
peach=(.72,.517,.363)
cream=(.704,.717,.681)
def card(i):
 angle=(3.57,-10.,4.506)
 if i in(1,4,5,8,10,16,17,18,21,22,25):angle=(2.899,-10.,2.074)
 if i in(2,6,15,23,24):angle=(-4.07,-10.,3.41)
 if i in(7,9,11,12,13,14,19,20):angle=(3.243,-8.391,6.741)
 f={1:58,2:42,3:41,4:51,5:56,6:68,7:43,8:116,9:44,10:68,11:100,12:114,13:45,14:76,15:71,16:38,17:55,18:41,19:80,20:67,21:49,22:63,23:61,24:38,25:62}[i]
 return dict(w=425,h=425,samples=5,view=angle,frame=f,paper=cream if i%5 in(2,3)else peach if i%5 in(0,4)else navy,ambient=.396,bias=-.727,margin=1.043)
chapter_ratio=.422


def plates(one):
 one(1,'Sunset',w=1440,h=1326,view=(3.608,-10.,2.874),frame=36,margin=1.055,paper=navy,samples=12,ambient=.363,bias=-.703)
 for src,name,h,v,f in [
  ('Last-ferry','Ferry',1235,(3.023,-10.,4.03),27),
  ('Pocket-change','Arcade',1238,(-3.497,-10.,5.667),56),
  ('Round-the-cape','Cape',1150,(2.795,-10.,6.52),66),
  ('Tickets-and-treats','Fair',1206,(-4.602,-10.,6.423),27)]:
  one(src,name,w=1776,h=h,view=v,frame=f,margin=1.012,samples=10,paper=(.201,.412,.446) if name!='Arcade'else(.64,.497,.342),ambient=.39,temperature=(1.,.809,.644),bias=-.739)
 for i,key,w,h,v,f,p in [
  (6,'Claw',998,1174,(3.643,-10.,3.33),75,peach),
  (2,'Fish',1088,978,(4.62,-10.,3.231),44,cream),
  (12,'Rail',1152,941,(-3.,-8.,6.049),54,navy),
  (14,'Pond',949,907,(4.425,-8.,4.187),35,peach),
  (20,'Shilling',1034,1034,(-3.306,-10.,7.797),63,cream),
  (7,'Beacon',976,1130,(2.55,-6.,6.493),32,navy),
  (17,'Seal',965,1072,(4.591,-10.,2.754),47,peach),
  (21,'Ticket',1121,963,(-3.642,-8.904,3.923),58,cream),
  (4,'Ship',1135,927,(2.038,-10.,3.039),17,navy)]:
  one(i,key,w=w,h=h,view=v,frame=f,margin=1.052,paper=p,samples=10,ambient=.365,bias=-.721)
 for i,key,v,frames in [(6,'Prize',(2.73,-10.,2.123),[0,51,76]),(5,'Drop',(3.092,-9.45,1.671),[2,63,102])]:
  for j,f in enumerate(frames):
   one(i,key+str(j),w=552,h=683 if i==6 else 808,view=v,frame=f,focusframes=frames,paper=peach if i==6 else navy,ambient=.371,bias=-.706,margin=1.025,samples=7)
 for j in range(2):
  one(3,'Teacups'+str(j),l=j,w=867,h=638,view=(3.834,-9.869,5.862),frame=47,margin=1.036,paper=cream,ambient=.389,bias=-.714,samples=8)
def loop(one):
 for src,key,view,w,h,p in [(1,'Wheel',(3.51,-10.,2.871),508,465,navy),(6,'Moon',(3.59,-10.,2.64),382,477,peach),(14,'Fishing',(-3.51,-8.,4.971),447,371,cream),(4,'Corsair',(3.02,-10.,2.532),468,331,navy),(12,'Rattle',(3.25,-8.,5.818),485,379,peach)]:
  one(src,key,w=w,h=h,samples=5,view=view,paper=p,motion=True,ambient=.397,bias=-.716,margin=1.007)

