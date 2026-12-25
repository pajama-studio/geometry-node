def card(i):
 view=(3.8,-9.6,3.97)if i<6 or 16<=i<=20 else(3.,-9.,5.7)
 if i in (11,12):view=(1.2,-5.,8.)
 if i==19:view=(3.,-7.,9.)
 if i in (21,25):view=(3.,-10.,2.15)
 if i in (22,23,24):view=(4.,-10.,3.3)
 if i==13:view=(2.7,-9.,4.05)
 return dict(w=444,h=444,samples=5,view=view,frame={1:67,2:67,3:67,4:56,5:68,6:49,7:66,8:47,9:84,10:55,11:53,12:47,13:58,14:31,15:38,16:31,17:12,18:46,19:75,20:58,21:46,22:52,23:49,24:36,25:54}[i],paper=(.532,.618,.661),margin=1.115)


chapter_ratio=.35
def plates(one):
 paper=(.335,.524,.566)
 for src,target,w,h,v,frame in [
 ('Tram-walk','Tram',1630,926,(3.36,-10.,5.66),54),('Dry-yard','Yard',1500,843,(-3.,-10.,5.92),49),('Stone-path','Garden',1500,870,(2.,-9.,4.96),44),('Rain-cafe','Cafe',1256,834,(-3.,-9.,6.36),58),
 (21,'Paw',1280,1020,(4.08,-9.,2.63),48),(1,'News',1120,1060,(3.3,-9.,4.41),68),(25,'Shake',932,916,(2,-9,2.8),57),(23,'Dip',1020,806,(4,-9,3.14),38),(13,'Boat',1020,806,(4,-9,3.91),83),
 (6,'Diverter',860,946,(3,-10,3.48),28)]:
  one(src,target,w=w,h=h,samples=9,view=v,frame=frame,paper=paper,margin=1.06)
 for idx,tag,frames in [(1,'Flap',[0,31,62]),(17,'Welly',[0,29,72]),(21,'Reach',[14,49,64])]:
  for j,f in enumerate(frames):
   one(idx,tag+str(j),w=650,h=580,samples=6,view=(4.7,-9,3.49) if idx!=21 else(7,-9,2.56),frame=f,paper=(.454,.562,.61),margin=1.076,focusframes=frames)
def loop(one):
 for src,name,view,span,aim in [(21,'Sequence',(5,-9,2.),1.206,(.022,-.223,.41)),(6,'SpoutLoop',(3.3,-10,3.74),None,None),(25,'ShakeLoop',(2.1,-9.,3.05),None,None)]:
  one(src,name,w=518,h=422,samples=5,view=view,span=span,aim=aim,paper=(.416,.586,.674),motion=True,margin=1.066)

