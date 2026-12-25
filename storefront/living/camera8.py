pale=(.653,.535,.396)
blue=(.268,.435,.468)
rust=(.775,.421,.238)
def card(i):
 v=(4.938,-10.,4.839)
 if i in (25,23):v=(-4.88,-10.,5.107)
 if i in(1,2,3,4):v=(2.79,-10.,3.364)
 return dict(w=449,h=449,samples=6,view=v,paper=pale if i%5 not in (2,4) else blue,frame=71 if i==5 else 61,margin=1.037,ambient=.388,bias=-.742)
def plates(one):
 for src,key,v,h,f in [('Bluebird','Floor',(-4.95,-10.,4.987),1075,72),('Side-Trip','Testing',(5.45,-10.,6.113),1111,60),('Weigh-House','Floor2',(3.542,-10.,5.083),890,79),('Last-Shift','Floor3',(-2.356,-10.,6.087),729,57)]:
  one(src,key,w=1860,h=h,samples=10,view=v,paper=blue if key not in ('Floor','Floor2') else pale,frame=f,margin=1.018,ambient=.396,bias=-.742)
 for i,key,v,h,f in [(1,'Drivers',(3.146,-10.,4.592),1169,27),(4,'Geneva',(-2.879,-10.,3.59),1128,54),(5,'Arms',(4.327,-10.,4.48),1168,71),(6,'Rollers',(3.651,-10.,5.227),833,108),(12,'Wax',(-4.282,-10.,3.655),1192,53),(17,'Scales',(3.047,-10.,3.761),1044,81),(22,'Clear',(-2.484,-10.,3.748),1248,59),(23,'Bell',(4.527,-10.,3.378),1162,44)]:
  one(i,key,w=1230,h=h,view=v,frame=f,paper=blue if i in (6,1,12,23) else pale,margin=1.012,ambient=.361,samples=9,bias=-.743)
 one(1,'Square',w=1200,h=970,samples=9,view=(3.146,-10.,4.592),frame=27,paper=blue,margin=1.018,ambient=.361,bias=-.743)
 one('Bluebird','Beak',w=1060,h=892,aim=(2.589,0,1.154),span=2.155,view=(-4.267,-10.,4.161),frame=129,samples=11,paper=pale,ambient=.375,bias=-.672)
 one('Bluebird','Stamp',w=969,h=888,aim=(0,-.047,1.263),span=2.542,view=(-7.151,-10.,3.557),frame=72,samples=11,paper=pale,ambient=.399,bias=-.645)
 for src,key,view,frames in [('Side-Trip','Slide',(3.959,-10.,6.771),[11,36,57]),('Bluebird','Visit',(-3.825,-10.,4.698),[11,72,134]),(9,'Steps',(4.551,-10.,4.778),[29,53,72])]:
  for j,f in enumerate(frames):
   one(src,key+str(j),w=1105,h=558 if src=='Bluebird' else 773,view=view,frame=f,focusframes=frames,margin=1.015,ambient=.362,bias=-.707,paper=blue if src==9 else pale,samples=8)
 for l in [0,1]:
  one(1,'LOD'+str(l),l=l,w=820,h=720,view=(3.985,-10.,4.763),frame=57,paper=pale,margin=1.028,samples=10,ambient=.382,bias=-.724)
chapter_ratio=.452
def loop(one):
 for i,key,v,w,h in [('Side-Trip','Sort',(4.35,-10.,6.621),636,396),(1,'Wheels',(2.917,-10.,3.605),457,424),(4,'Index',(-2.591,-10.,3.817),441,381),(9,'Lift',(3.878,-10.,4.686),432,331),(22,'Flag',(-2.183,-10.,2.901),377,393),(25,'Bird',(-5.6,-10.,3.684),436,354)]:
  one(i,key,w=w,h=h,samples=5,view=v,motion=True,paper=pale if key not in ('Wheels','Index','Lift') else blue,ambient=.36,bias=-.726,margin=1.029)

