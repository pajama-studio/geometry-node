from pathlib import Path
def patch(f,*ops):
 p=Path(f+'.py');s=p.read_text()
 for a,b in ops:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
patch('lights',("'Cherry' if d.roof in ('Iron','Poppy') else d.roof","'Cherry' if d.roof in ('Iron','Poppy') or d.ref=='CA24' else d.roof"),("('Rust' if s in (3,5,8,9) else 'Coal')","('Rust' if s in (3,5,8,9) and d.ref!='ME24' else 'Coal')"),("'Rust' if s in (3,5,8,9) else 'Iron'","'Rust' if s in (3,5,8,9) and d.ref!='ME24' else 'Iron'"))
patch('variants',("  if k=='MD10'",'''  if k in ('ME55','ME20','MI28'):
   hh=5.967;w=r*1.89;dd=w+.947
   if k=='ME55':
    # Two hipped dormers frame the central lantern. The front roof pitch
    # on this house runs down to the long wall at -Y.
    for i in (-1,1):
     with b.at((dd*.295*i,-w*.404,hh+.055)):
      b.box((0,.762,.647),(1.298,1.726,1.611),'Ivory')
      roof(b,0,.756,1.451,1.458,1.822,.458,'Coal','Milk',1)
      lite(b,0,.803,.702,.851,'Navy',depth=-.106,bar=2)
    with b.at(rot=pi/2):porch(b,0,-dd/2,.003,3.43,2.752,'Milk','Coal')
   if k=='ME20':
    with b.at(rot=pi/2):
     porch(b,0,-dd/2,.001,w-.192,2.726,'Milk','Slate')
     for j in (-1,1):
      b.box((j*1.034,-dd/2-1.086,1.43),(.133,.126,2.684),'Ivory')
      b.box((j*(w*.25+.44),-dd/2-1.087,.681),(w*.5-1.184,.083,.075),'Iron')
      for i in range(9):
       b.box((j*(1.06+(w*.5-1.33)*i/8),-dd/2-1.083,.411),(.049,.049,.548),'Milk')
   if k=='MI28':
    # A lean-to wood rack is built against the back gable.
    with b.at((-dd/2,0,0),-pi/2):
     b.box((0,-.555,.124),(3.405,1.19,.248),'Ash')
     for x in (-1.539,0,1.539):
      b.box((x,-.998,1.326),(.139,.144,2.334),'Teak')
     with b.at((0,-.62,2.623),tilt=.224):b.box((0,0,0),(3.778,1.597,.196),'Cherry')
     for k1 in (-1,1):
      for row in range(4 if k1<0 else 7):
       for x in range(5-row%2):
        p=k1*.76-.494+row%2*.123+.247*x
        b.bar((p,-.095,.374+row*.216),(p,-1.02-.08*((row+2*x)%3),.374+row*.216),.119,'Teak' if row%3 else 'Cedar',7)
    with b.at(rot=pi/2):porch(b,0,-dd/2,.001,2.154,2.68,'Cherry','Cherry')
  if k=='MD10' '''))
patch('plan',("link('Long Stair',6,9,1,.83,2.242)","link('Saddle Path',6,9,1,.83,2.242,((-35,72,40.521),(-26.5,74,40.594)))"),("link('Bowl Steps',2,4,1,1,3.0,((-22,4,5.78),))","link('Bowl Steps',2,4,1,1,3.0,((-27,3,5.78),))"))
patch('shore',("boardposts(b,q,-1.18","boardposts(b,q,-3.07"),(")),-.91,.155",")),-3.07,.155"),("-site['loc'][2]-1.65","-site['loc'][2]-3.07"),("(-xylen(p,q)/2+.05,0,.424)","((-.5*xylen(p,q)+.05)*(1 if q[2]>=p[2] else -1),0,.424)"),("ribbon(b,ps,width,.547","ribbon(b,ps,width,.893"))
patch('terrain',('cloud=cloud[ix];ds=Delaunay(cloud[:,:2]);tri=ds.simplices.copy()', '''cloud=cloud[ix]
 # Fit all nearby underlay anchors below a continuous ribbon using a
 # closest-point projection. This matters at splayed junctions.
 neighbour=cKDTree(cloud[:,:2])
 for t in a['roads']+a['links']+a['aprons']:
  if t.get('ocean'):continue
  r=t['width']/2;ns=np.asarray(t['ps'])
  samples=neighbour.query_ball_point(ns[:,:2],r+1.751)
  for j,gg in enumerate(samples[:-1]):
   u,v=ns[j],ns[j+1];d=v[:2]-u[:2];gg=np.asarray(gg)
   k=np.clip((cloud[gg,:2]-u[:2])@d/d.dot(d),0,1)
   part=u+k[:,None]*(v-u)
   err=np.sum((cloud[gg,:2]-part[:,:2])**2,axis=1)
   cloud[gg,2]=np.minimum(cloud[gg,2],np.where(err<(r+.132)**2,part[:,2]-.148,np.inf))
 ds=Delaunay(cloud[:,:2]);tri=ds.simplices.copy()'''))
patch('groundcheck',("(.814 if m.get('stair') else .54)","(.814 if m.get('stair') else .871)"))
patch('studio',("o.location=Vector(target)+Vector(delta)","o.location=Vector(target)+Vector(delta)\n    o['aim']=[float(v) for v in target]"),("v.region_3d.view_location=scene.camera.location+scene.camera.rotation_euler.to_matrix()@Vector((0,0,-scene.camera.data.ortho_scale))","v.region_3d.view_location=Vector(scene.camera['aim'])"))

