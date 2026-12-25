bark=(.41,.259,.19)
fern=(.173,.312,.236)
moss=(.458,.548,.261)
milk=(.777,.693,.507)
def card(i):
 angle=(5.864,-8.941,7.72)
 frame=4
 if i in range(11,21):
  angle=(1.56,-4.987,9.99);frame={11:65,12:3,13:0,14:4,15:4,16:67,17:4,18:0,19:8,20:11}.get(i,6)
 if i in range(21,31):
  angle=(1.929,-4.117,10.87);frame={21:3,22:50,23:4,24:67,25:7,26:14,27:2,28:2,29:50,30:0}.get(i,0)
 if i in range(31,41):
  angle=(7.558,-6.873,5.711);frame=28 if i==31 else 66 if i in (32,35) else 4
 if i in range(41,51):
  angle=(8.035,-5.144,5.11);frame={41:4,42:33,43:28,44:35,45:56,47:5,49:19}.get(i,6)
 if i in range(51,61):
  angle=(6.071,-7.538,5.161);frame=56 if i in (51,53,54,56)else 4
 if i in range(61,71):
  angle=(4.714,-6.232,10.721);frame=5 if i!=65 else 69
 if i in range(71,81):
  angle=(8.715,-6.232,5.381);frame=5 if i!=77 else 62
 if i in range(81,91):
  angle=(7.86,-7.202,4.52)if i in(81,84,89,90)else (7.506,-7.2,8.641)
  frame=62 if i in (81,89) else 37 if i in (86,87,90) else 5
 if i in (71,72,73,75,76,78,79,80,82,83,85):angle=(9.613,-3.519,6.684)
 if i==87:angle=(5.014,7.381,5.915);frame=36
 if i in range(91,101):
  angle=(5.562,-7.143,7.92)
  frame=60 if i in (92,93,94) else 4
 if i in (4,8):angle=(8.615,-5.424,5.713);frame=100
 base=milk
 if i in (6,15,17,21,22,24,26,27,28,29,30,31,36,42,64,65,71,75,81,83,89,90,91,94,95,100):base=(.094,.169,.156)
 return dict(w=406,h=406,samples=6,view=angle,frame=frame,paper=base,ambient=.292,bias=-.903 if base!=milk else -.687,margin=1.058)
def plates(one):
 for j,f in enumerate([3,49,67,81]):
  one(81,'Reach'+str(j),w=670,h=530,samples=8,view=(10.07,-3.296,3.357),frame=f,paper=(.082,.141,.13),ambient=.337,bias=-.798,margin=1.039,focusframes=[0,40,53,65,80,100])
 for j,f in enumerate([2,52,77]):
  one(1,'TrialLady'+str(j),w=644,h=602,samples=6,view=(5.313,-7.19,6.614),frame=f,paper=milk,ambient=.341,bias=-.62,margin=1.051)


chapter_ratio=.471
testShots=plates
def plates(one):
 testShots(one)
 for src,name,h,v,f,s in [
  ('Apple-orchard','Orchard',1334,(3.032,-10.04,8.145),3,1.01),
  ('Among-the-rushes','Pond',1207,(-3.411,-10.73,9.049),44,.996),
  ('Leaf-for-the-nest','Nest',1158,(2.839,-10.282,5.91),58,1.011),
  ('First-light','Field',1267,(2.731,-10.243,8.963),5,1.017)]:
  one(src,name,w=1778,h=h,view=v,frame=f,margin=s,samples=11,paper=milk,ambient=.351,temperature=(1.,.826,.703),bias=-.726)
 for src,name,w,h,v,f,p,s in [
  (1,'Takeoff',1518,1380,(4.197,-7.519,6.13),71,(.368,.46,.297),.976),
  (2,'Antlers',1275,1070,(7.29,-8.615,6.34),56,milk,.994),
  (13,'Azure',1266,1252,(2.241,-4.662,10.37),1,(.872,.733,.548),1.007),
  (14,'Paint',1308,1136,(1.223,-3.819,12.71),7,(.515,.599,.436),1.013),
  (21,'Silk',1336,1359,(1.296,-3.657,13.112),0,fern,1.014),
  (25,'Atlas',1263,997,(2.208,-3.857,14.71),8,(.184,.297,.26),.997),
  (31,'Worker',1345,1055,(6.513,-8.268,4.859),43,(.702,.538,.322),1.028),
  (32,'Velvet',1262,1036,(7.053,-9.227,5.139),79,(.372,.514,.439),1.001),
  (41,'Carry',1308,1108,(9.052,-3.356,4.472),16,(.734,.633,.44),.993),
  (61,'Sapphire',1284,1189,(5.043,-7.33,10.811),56,(.694,.792,.758),1.043),
  (81,'Orchid',1318,1212,(9.522,-4.119,3.724),59,fern,1.072),
  (83,'Leaf',1185,1123,(6.531,-5.727,10.761),38,(.321,.442,.353),.99),
  (100,'Lace',1071,986,(4.815,-8.723,8.62),21,(.146,.212,.186),.982)]:
  one(src,name,w=w,h=h,view=v,frame=f,margin=s,paper=p,samples=10,ambient=.36,bias=-.756)
 for src,name,frames,v,p in [(1,'Opening',[0,47,72],(3.75,-7.816,6.373),(.444,.53,.336)),(11,'Tails',[1,36,72],(2.34,-5.14,8.39),milk)]:
  for j,f in enumerate(frames):
   one(src,name+str(j),w=787,h=718,view=v,frame=f,focusframes=frames,paper=p,ambient=.357,bias=-.735,samples=8,margin=.948)
 for j in (0,1):
  one(21,'Detail'+str(j),l=j,w=911,h=858,view=(1.763,-5.23,13.788),frame=0,margin=1.013,paper=fern,ambient=.373,bias=-.721,samples=9)
def loop(one):
 for i,key,v,w,h,p,s in [
  (1,'Cases',(5.836,-8.662,5.715),484,416,(.375,.478,.333),.964),
  (81,'Claws',(8.343,-4.35,4.259),475,351,fern,.98),
  (13,'Butterfly',(1.131,-6.661,8.531),467,390,milk,1.006),
  (41,'March',(8.39,-4.391,4.417),457,358,milk,.987),
  (31,'Pollen',(7.442,-8.91,5.674),458,379,(.443,.564,.401),.985),
  (71,'Highjump',(10.671,-2.961,4.295),447,422,(.186,.29,.274),.989)]:
  one(i,key,w=w,h=h,view=v,paper=p,motion=True,samples=5,ambient=.371,bias=-.734,margin=s)
