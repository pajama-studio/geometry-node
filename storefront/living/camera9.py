pale=(.678,.607,.497)
night=(.218,.367,.377)
copper=(.563,.307,.186)
def card(i):
 view=(4.66,-10.,4.291)
 if i in (1,2,3,4,5,6,7,8,9,10):view=(3.814,-10.,3.719)
 return dict(w=462,h=462,samples=7,view=view,paper=night if i%5 in (1,4) else pale,frame=72,ambient=.361,margin=1.085,bias=-.69)

def trays(one,ids):
 for i in ids:
  cam=card(i)
  for phase,n in [(0,'Fault'),(36,'Parts')]:
   z={**cam,'frame':phase,'w':389,'h':389,'samples':5}
   if phase==36:
    z['view']=(-7.923,-9.31,6.524)if i%5!=3 else(7.423,-10.221,6.241)
    if i in (1,4,5,7,8,35,49,51,53,55,58,60,67,74,83,90):z['view']=(-9.522,-6.23,7.356)
    if i==81:z['view']=(8.86,-8.43,3.61)
   one(i,n+str(i).zfill(3),**z)


chapter_ratio=.472
def plates(one):
 for i,label,v,f in [('Behind-the-counter','Counter',(3.79,-10.,5.35),56),('Toy-hospital','Hospital',(-3.09,-10.,5.59),53),('Slipway','Harbour',(3.91,-10.,5.7),55),('Tailor','Cloth',(-3.018,-10.,5.08),50)]:
  one(i,label,frame=f,w=1812,h=1238,samples=10,view=v,margin=1.021,ambient=.363,bias=-.751,paper=night if i in ['Toy-hospital','Slipway']else pale)
 for i,name,v,p in [(1,'Clock',(-9.143,-8.379,5.827),pale),(67,'Diver',(3.681,-10.,3.191),night),(49,'Robot',(-5.973,-10.,4.127),pale),(4,'Camera',(-9.43,-7.912,4.327),night)]:
  for j,f in enumerate([0,36,72]):
   one(i,name+str(j),frame=f,w=897,h=897,samples=9,paper=p,view=v,margin=1.025,ambient=.388,bias=-.701,focusframes=[0,36,72])
 for i,label,v,f,h in [(81,'MorningGlory',(3.912,-10.,4.38),72,1274),(67,'Window',(5.418,-10.,3.365),72,1110),(1,'Face',(3.721,-10.,3.124),72,1241),(5,'Basket',(-10.641,-4.753,3.411),36,919),(52,'Map',(3.451,-10.,2.911),72,1164),(100,'Best',(3.68,-10.,3.332),72,1441),(71,'Needle',(-4.136,-10.,4.298),72,1041),(46,'Hood',(4.37,-10.,4.235),36,944)]:
  one(i,label,frame=f,w=1177,h=h,samples=10,view=v,margin=1.021,ambient=.342,bias=-.644,paper=night if i in (81,1,52,46) else pale)
 one('Toy-hospital','Recovery',w=1646,h=949,aim=(-.207,-.012,1.108),span=1.89,view=(4.131,-10.,5.91),frame=45,samples=11,paper=pale,ambient=.371,bias=-.676)
 for level in [0,1]:
  one(81,'LOD'+str(level),l=level,w=816,h=776,view=(3.912,-10.,4.38),frame=72,paper=pale,margin=1.03,samples=10,ambient=.381,bias=-.73)
def loop(one):
 for i,key,v,w,h in [(1,'Time',(-7.557,-8.58,5.345),481,423),(67,'Bell',(5.63,-10.,4.173),442,477),(49,'Tin',(3.91,-10.,3.26),451,459),(4,'Lens',(-9.65,-7.828,3.702),510,371),(81,'NeedleDrop',(6.138,-10.,4.975),455,469),(5,'Spinner',(-10.57,-4.933,3.33),498,422),('Toy-hospital','Ward',(2.465,-10.,6.341),533,391)]:
  one(i,key,w=w,h=h,view=v,motion=True,paper=night if i in (1,4,81,'Toy-hospital')else pale,ambient=.353,bias=-.706,margin=1.022,samples=5)

