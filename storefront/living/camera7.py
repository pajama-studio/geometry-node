pale=(.707,.596,.417)
sea=(.261,.454,.451)
brick=(.71,.474,.323)
def card(i):
 angle=(4.81,-9.96,6.021)
 if i<=5:angle=(6.624,-10.,7.561)
 if i==1:angle=(3.894,-6.33,4.744)
 if i in(6,7,8,9,10,13,14,15):angle=(3.843,-10.,4.052)
 return dict(w=449,h=449,samples=6,view=angle,frame=53 if i!=1 else 77,paper=pale if i<=5 or i>=16 else sea,margin=1.023,ambient=.35,bias=-.742)
def plates(one):
 one(1,'Gate',w=1430,h=1172,samples=9,view=(5.897,-9.407,6.747),frame=76,paper=pale,margin=.986,ambient=.397,bias=-.676)
 one(20,'Watch',w=830,h=708,view=(1.554,-9.,.718),frame=67,aim=(0,-.869,3.821),span=1.558,paper=pale,samples=10,ambient=.416,bias=-.791)
 one(20,'Signal',w=790,h=668,view=(-3.761,-10.,.718),frame=23,aim=(0,-.869,3.821),span=1.597,paper=pale,samples=9,ambient=.416,bias=-.791)
 for src,key,view,h,f in [('Bread-at-the-lock','Bread',(6.431,-10.,7.209),1209,46),('The-mill-crossing','Mills',(-3.348,-10.,7.559),953,21),('Through-the-basin','Flood',(4.21,-9.884,6.846),892,101),('The-long-way-home','Home',(.199,-10.,9.849),734,52)]:
  one(src,key,w=1890,h=h,samples=10,view=view,frame=f,paper=sea if key!='Flood' else pale,ambient=.34,bias=-.763,margin=1.038)
 for i,key,view,h,f in [(2,'Dutch',(5.309,-8.,4.351),1194,53),(1,'Walls',(-3.61,-9.,5.595),981,6),(7,'Orchids',(-4.056,-9.,3.56),779,70),(12,'Tug',(4.438,-10.,3.618),822,54),(17,'Flour',(5.125,-10.,4.037),1120,14),(22,'Dip',(-3.123,-10.,3.003),844,3),(16,'Bell',(-3.64,8.,2.912),1326,43),(11,'Ferry',(3.44,-8.,5.717),919,36),(18,'Nets',(-2.24,-10.,2.258),842,72),(20,'Evening',(2.546,-10.,3.152),1249,64)]:
  one(i,key,w=1200,h=h,samples=9,view=view,frame=f,paper=pale if i>=16 or i<=5 else sea,ambient=.368,bias=-.704,margin=1.041)
 for i,key,frames,view in [(1,'Steps',[0,56,75],(3.784,-8.,4.17)),(22,'Diving',[0,52,99],(1.46,-8.,2.28)),(4,'Raising',[0,36,62],(6.472,-9.,5.448))]:
  for j,f in enumerate(frames):
   one(i,key+str(j),w=663,h=533 if i!=4 else 647,view=view,samples=8,frame=f,paper=pale if i!=22 else brick,margin=1.015,ambient=.357,bias=-.696,focusframes=frames)
 for l in[0,1]:
  one(6,'Bakery'+str(l),l=l,w=887,h=720,samples=9,view=(4.233,-10.,4.084),paper=sea,ambient=.354,margin=1.055,bias=-.683,frame=62)
chapter_ratio=.482
def loop(one):
 for i,key,v,w,h in [(1,'Inside',(3.729,-9.567,5.371),548,452),(2,'Double',(6.21,-10.,4.428),439,417),(22,'Fishing',(.785,-9.,2.322),494,353),(12,'Piston',(2.66,-10.,3.032),514,324),(11,'Cycle',(-4.671,-9.,5.09),437,404),(4,'Tower',(6.209,-9.,5.793),461,395)]:
  one(i,key,w=w,h=h,samples=5,view=v,paper=sea if i in (11,12)else pale,motion=True,ambient=.354,bias=-.729,margin=1.021)
 one(20,'Gaze',w=409,h=377,view=(1.539,-9.,.785),aim=(0,-.86,3.831),span=1.599,samples=5,paper=pale,motion=True,ambient=.405,bias=-.791)

