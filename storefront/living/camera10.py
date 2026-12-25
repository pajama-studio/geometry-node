linen=(.67,.604,.497)
sky=(.273,.465,.528)
bay=(.287,.371,.367)
def card(i):
 view=(4.013,-10.,3.486)
 if i in (1,2,6,8,10,16,17,19,20,24):view=(4.291,-10.,2.854)
 if i in (13,15,21,22,23):view=(-4.66,-10.,5.183)
 if i in (11,18):view=(-4.98,-10.,3.48)
 if i==23:view=(-4.75,-10.,7.2)
 if i==25:view=(-2.61,-10.,1.83)
 return dict(w=492,h=492,frame=57,samples=7,ambient=.362,view=view,paper=sky if i%5 in (1,4)else linen,margin=1.053,bias=-.651)


chapter_ratio=.56
def loop(one):
 for i,tag,angle,bg in [
  (1,'Windmill',(3.014,-12,3.113),sky),
  (5,'TinBird',(-2.19,-10,2.181),linen),
  (8,'CarpDay',(4.742,-11,2.712),sky),
  (11,'Washday',(-5.116,-10,3.141),linen),
  (17,'Furin',(-4.16,-10,2.831),bay),
  (23,'Fold',(-5.141,-10,6.13),linen),
  (24,'Gull',(3.218,-11,2.915),sky)]:
  one(i,tag,w=490,h=490,samples=4,view=angle,paper=bg,margin=1.049,bias=-.688,ambient=.372,motion=True,focusframes=list(range(0,144,6)))


def plates(one):
 for tag,piece,view,t,paper,h in [
  ('Mill-garden','Meadow',(4.31,-13.,6.681),45,sky,1422),
  ('Last-ferry','Slip',(-1.447,-11.,6.438),36,linen,1136),
  ('Sewing-court','Yard',(.756,-11.,6.924),69,bay,1166),
  ('Morning-post','News',(-2.123,-10.,6.274),54,linen,1215)]:
  one(tag,piece,frame=t,w=1832,h=h,view=view,samples=10,paper=paper,margin=1.014,bias=-.692,ambient=.368)
 for i,key,v,p,t,w,h in [
  (1,'Mill',(3.413,-10.,3.053),sky,59,1282,1481),
  (8,'Carps',(3.718,-10.,2.531),sky,64,1200,1400),
  (20,'Ferry',(-3.198,-10.,2.361),linen,79,1016,1180),
  (5,'Bird',(-2.312,-10.,2.556),linen,77,1224,971),
  (13,'Sash',(3.198,-10.,2.281),linen,65,902,1070),
  (11,'Line',(-3.899,-10.,4.195),sky,48,1358,948),
  (21,'Daily',(4.301,-10.,3.137),bay,70,956,1108),
  (19,'Shell',(3.541,-10.,2.711),linen,67,971,1140),
  (18,'Boats',(-4.312,-10.,3.191),sky,47,1014,1100),
  (15,'Form',(-2.137,-10.,2.643),linen,67,941,1201),
  (10,'Diamond',(3.838,-10.,3.143),sky,77,970,1247),
  (16,'Pipe',(-5.276,-10.,5.451),linen,55,965,1130),
  (17,'Poppy',(4.116,-10.,3.861),bay,49,972,1172),
  (14,'Berries',(-5.51,-10.,5.35),linen,57,1201,937),
  (24,'Mail',(4.811,-10.,3.735),sky,43,1138,1211),
  (2,'Pump',(4.681,10.,3.416),linen,76,933,1136)]:
  one(i,key,w=w,h=h,frame=t,view=v,samples=9,paper=p,margin=1.036,bias=-.672,ambient=.373)
 for j in [0,1]:
  one(8,'lod'+str(j),l=j,w=884,h=886,frame=67,view=(4.18,-10.,3.337),samples=9,paper=linen,margin=1.024,bias=-.673,ambient=.376)
 for j,f in enumerate([0,57,111]):
  one(23,'Map'+str(j),w=1028,h=829,view=(-4.358,-10.,6.35),frame=f,samples=9,paper=linen,margin=1.023,bias=-.674,ambient=.383,focusframes=[0,57,111])
 one(2,'Crank',w=1230,h=1077,view=(4.59,11.,4.971),frame=49,samples=12,paper=bay,aim=(0,.253,2.938),span=2.173,bias=-.746,ambient=.411)
 one(8,'Goldfish',w=1392,h=861,view=(3.731,-11,2.153),frame=85,samples=12,paper=sky,aim=(.114,0,2.165),span=2.441,bias=-.696,ambient=.373)
 one(24,'Wings',w=1198,h=829,view=(5.612,-10.,4.828),frame=74,samples=11,paper=linen,aim=(0,0,2.131),span=2.232,bias=-.691,ambient=.398)

