def card(i):
 view=(3.79,-10.,5.38)
 if i in (1,4,5,7,9,10):view=(3.05,-11.,4.147)
 if 11<=i<=20:view=(.46,-10.,5.05)
 if i in (13,14,15):view=(-1.014,-9.88,5.48)
 if 21<=i<=25:view=(3.56,-10.,4.04)
 if 26<=i<=30:view=(.842,-9.81,5.222)
 if 31<=i<=40:view=(2.7,-10.,5.89)
 if i in (33,37,40):view=(4.,-10.,3.95)
 if i in (51,52,53,54,55):view=(3.18,-10.,4.633)
 if 56<=i<=60:view=(-.77,-9.72,4.88)
 if 61<=i<=70:view=(.672,-6.1,7.5)
 if i==63:view=(.672,-4.,9.1)
 if 71<=i<=90:view=(-.58,-10.,4.66)
 if i in(74,87):view=(-2.3,-5.48,7.9)
 if i in(90,92,93,95,97,98):view=(2.36,-6.21,6.729)
 if i in(91,94,96,99,100):view=(3.06,-10.54,3.871)
 return dict(w=436,h=436,samples=5,view=view,frame={1:34,2:24,4:87,7:33,8:34,9:56,10:50,75:19,80:37,82:23,85:25,86:23,88:31,90:6,91:10,92:14,93:8,94:104,95:132,96:48,97:42,98:17,99:25}.get(i,53),paper=(.256,.465,.505),ambient=.39,bias=-.702,margin=1.1)


chapter_ratio=.393
blue=(.248,.449,.482)
def loop(one):
 for src,key,view in [(53,'Sequence',(3.3,-10.,4.27)),(23,'China',(3.7,-10.,3.844)),(84,'Puff',(-.8,-10.,2.8)),(1,'Fiddle',(2.38,-10.,3.45))]:
  one(src,key,w=518,h=422,samples=5,view=view,paper=blue,motion=True,ambient=.386,bias=-.726,margin=1.047)


def plates(one):
 for src,name,h,view,f in [
  ('Finders-keepers','Finders',1032,(2.46,-9.45,5.78),57),
  ('Under-the-arch','Arch',994,(-2.,-9.74,5.54),9),
  ('Into-the-blue','Blue',997,(-1.35,-10.,7.199),41),
  ('Little-nursery','Nursery',1002,(2.65,-9.87,7.524),74)]:
  one(src,name,w=1690,h=h,view=view,frame=f,margin=1.023,samples=8,paper=(.603,.592,.52) if name!='Blue'else(.398,.45,.52),ambient=.391,bias=-.7)
 for i,name,w,h,view,f in [
  (23,'Cup',1240,1186,(3.4,-10.,4.395),55),
  (51,'Jar',994,921,(2.992,-10.,4.03),63),
  (53,'Lid',965,904,(3.204,-10.,4.327),72),
  (1,'Claw',1024,891,(2.877,-10.,3.673),38),
  (44,'Leaf',880,802,(1.48,-10.,4.12),62),
  (84,'Globe',960,878,(.16,-10.,3.24),77),
  (7,'Pom',979,824,(3.7,-10.,3.855),45),
  (87,'Wing',1034,885,(-.267,-6.433,8.448),49)]:
  one(i,name,w=w,h=h,view=view,frame=f,margin=1.048 if name!='Cup' else 1.168,paper=blue,ambient=.375,bias=-.74,samples=9)
 for i,key,v,frames in [(53,'Shell',(4.,-11.,4.164),[0,29,68]),(84,'Inflate',(1.,-10.,3.8),[21,42,72])]:
  for j,f in enumerate(frames):
   one(i,key+str(j),w=620,h=548,view=v,frame=f,focusframes=frames,paper=blue,ambient=.36,bias=-.756,margin=1.043,samples=6)
 for j in range(2):
  one(15,'Blue'+str(j),l=j,w=829,h=682,view=(1.,-9.4,5.463),frame=56,margin=1.04,paper=blue,ambient=.37,bias=-.777,samples=7)

