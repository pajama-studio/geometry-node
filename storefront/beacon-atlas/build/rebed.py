from pathlib import Path
def edit(f,**kwargs):
 p=Path(f+'.py');s=p.read_text()
 for a,b in kwargs.items():
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit("plan",**{"link('Ropewalk',3,5,.174,0,2.53,((8,10,7.453),))":"link('Ropewalk',3,5,.174,0,2.53,((14.9,9.6,7.453),(15.92,16.5,8.465)))"})
edit("terrain",**{
"  cuts.append(dict(name='Apron '+str(site['id']),width=1.736,ps=Route([p,end],False).intervals(.812)))":"""  track=Route(road['ps'],False);s=site['station']
  az=atan2(end[1]-p[1],end[0]-p[0])
  t=track.tangent(s,.83)
  slope=(track.locate(s+.672)[2]-track.locate(s-.672)[2])/1.344
  grad=slope*sin(az-t)
  ps=Route([p,end],False).intervals(.672)
  dx=end[0]-u;dy=end[1]-v
  dz=slope*(dx*cos(t)+dy*sin(t))
  ps=[(x0,y0,z0+dz*k/(len(ps)-1)) for k,(x0,y0,z0) in enumerate(ps)]
  cuts.append(dict(name='Apron '+str(site['id']),width=1.736,ps=ps,slope=grad))""",
"pos=(x-sin(o)*k,y+cos(o)*k,z-gap)":"pos=(x-sin(o)*k,y+cos(o)*k,z-gap-k*t.get('slope',0)*j/(len(t['ps'])-1))",
"   err=np.sum((cloud[gg,:2]-part[:,:2])**2,axis=1)":"""   err=np.sum((cloud[gg,:2]-part[:,:2])**2,axis=1)
   if t.get('slope'):
    q=np.array([d[1],-d[0]])/np.linalg.norm(d)
    part[:,2]+=((cloud[gg,:2]-part[:,:2])@q)*t['slope']*(k+j)/(len(ns)-1)"""})
edit("shore",**{
"def ribbon(b,plist,width,h,m,lip=0):":"def ribbon(b,plist,width,h,m,lip=0,slope=0):",
"  rows.append([(x-u,y-v,z-h+lip),(x+u,y+v,z-h+lip),(x+u,y+v,z+lip),(x-u,y-v,z+lip)])":"""  dz=w*slope*j/(len(plist)-1)
  rows.append([(x-u,y-v,z-h+lip-dz),(x+u,y+v,z-h+lip+dz),(x+u,y+v,z+lip+dz),(x-u,y-v,z+lip-dz)])""",
"if width==4.28 else 0)":"if width==4.28 else 0,t.get('slope',0))"})
edit("groundcheck",**{"gap.append(v-terrain.height(x,y))":"gap.append(v+z*m['width']*m.get('slope',0)*j/(len(ps)-1)-terrain.height(x,y))"})

