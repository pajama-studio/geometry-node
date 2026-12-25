"""Proof images from the saved scenes. All camera placements in world metres."""
from plates import *
HERO=[
 ('01-Whole-island',(0,17,16),(103,-566,417),548,3000,2080,19),
 ('02-Blue-hour',(0,3,19),(-63,-555,311),446,2800,1560,24),
 ('03-The-steps',(13,21,15),(238,-571,307),66,2304,1576,19),
 ('04-The-west-jetty',(-86,-103,7),(197,-536,220),119,2640,1424,16),
 ('05-Clock-square',site(86,6,0),relative(86,18,29),40,2000,1560,21),
 ('06-Cranberry-at-dusk',site(2,6.9,-1),relative(2,17,22),33,2050,1620,27),
 ('07-Beacon-Hill-map',(0,19,7),(0,0,590),473,2740,2410,13),
 ('08-North-face',(0,42,21),(-77,521,343),530,2472,1626,14),
 ('09-On-the-ridge',(78,107,71),(73,-572,181),72,2210,1650,18),
 ('10-Across-the-bay',(4,-15,8),(115,-516,244),90,2260,1540,21),
 ('11-Afternoon',(0,6,21),(-173,-530,283),389,2610,1500,16),
 ('12-Pilot-light',site(12,6,0),relative(12,22,21),28,1750,1570,22),
 ('13-Itch-cover',(-2,-1,19),(-48,-543,324),386,1260,1000,28),
 ('14-Gumroad-cover',(-2,2,17),(-78,-507,279),424,2560,1440,21),
 ('15-Moonrise',(1,-17,6),(-38,-516,244),83,1990,1360,24),
 ('16-Thumbnail',site(2,6,-1),relative(2,17,24),23.5,1440,1440,24),
 ('17-The-pass',(-55,41,24),(79,-510,308),97,2180,1540,17),
 ('18-Last-ferry',(1,-28,4),(205,-552,264),61,1970,1370,24),
 ('19-First-lights',(0,17,16),(103,-566,417),548,3000,2080,27),
 ('20-Harbour',(1,-28,4),(205,-552,264),61,1970,1370,18),
]
def plates():
 reopen()
 dst=W/'plates';dst.mkdir(exist_ok=True)
 args=sys.argv[sys.argv.index('--')+1:]
 for nm,t,vec,span,w,h,samples in HERO:
  if args and nm[:2] not in args:continue
  dusk=nm[:2] in ('02','06','15','18','19')
  ctx.scene.frame_set(2 if dusk else 1)
  ctx.view_layer.update()
  assert (bpy.data.objects['Early sun'].data.energy<1)==dusk
  if 'TEST' in args:
   h=round(h*896/w);w=896;samples=6;nm='Frame-'+nm
  shot(nm,t,vec,span,w,h,samples)
if __name__=='__main__':plates()
