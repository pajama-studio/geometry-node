"""Native metre-scale catalogue. Each appendable collection has its own local datum.
The catalogue floor uses collection instances for a real-scale contact sheet.
"""
from workshop import *
import uuid
NATIVE=K/'Blender/Longwind-Library.blend'
def ids():
 ids={}
 lines=['# Longwind. One collection asset per model.','VERSION 1','']
 for name in ['Longwind']+ROUTE:
  label='Longwind' if name=='Longwind'else'Longwind/'+name
  ident=str(uuid.uuid5(uuid.NAMESPACE_URL,'urn:pajama:miniatures:longwind:'+label))
  ids[name]=ident
  lines.append(ident+':'+label+':'+name)
 (K/'Blender/blender_assets.cats.txt').write_text('\n'.join(lines)+'\n')
 return ids
def build():
 clean();sc=ctx.scene;sc.name='Longwind | 100 models'
 cat=ids();models={}
 for n in range(1,101):
  b=item(n,0);group=ROUTE[(n-1)//20]
  native=bpy.data.collections.new(b.name)
  native.use_fake_user=True
  root=install(b,native)
  native.asset_mark()
  native.asset_data.author='Pajama Miniatures';native.asset_data.catalog_id=cat[group]
  native.asset_data.description=entries[n-1][2]+' Native metres. '+b.info['base'].capitalize()+' datum.'
  for tag in ('Longwind',group,NAMES[n-1],str(n).zfill(3)):native.asset_data.tags.new(tag)
  plate=W/'plates'/('%03d.png'%n)
  if not plate.is_file():raise RuntimeError('Missing plate '+plate.name)
  with ctx.temp_override(id=native):
   assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(plate))=={'FINISHED'}
  models[n]=native
 assert len([q for q in bpy.data.collections if q.asset_data])==100
 # Cards are arranged in five trays. Offset the display instances exclusively.
 row_width=[];trays=[];h0=0
 for j in range(5):
  band=[];xx=.62;yy=.531;line_h=0
  entries0=[]
  for n in range(1+j*20,21+j*20):
   g=item(n,0)
   pos=np.vstack([np.array(d.v)for d in g.layers.values()])
   theta=-pi/4 if n==84 else 0.
   pos=pos@np.array(frame(theta))
   lo,hi=pos.min(axis=0),pos.max(axis=0)
   w,d,h=hi-lo
   entries0.append((n,pos,theta,lo,w,d,h))
  entries0.sort(key=lambda t:(-t[5],-t[4],t[0]))
  for n,pos,theta,lo,w,d,h in entries0:
   if xx+w>31.7:
    yy+=line_h+.716;xx=.62;line_h=0
   line_h=max(line_h,d)
   anchor=np.array([xx,yy,.015])-lo
   band.append([n,pos,theta,anchor])
   xx+=w+.609
  trays.append((yy+line_h+.496,band))
 y=sum(t[0]+.777 for t in trays)*.5;pts=[]
 for j,(depth,band) in enumerate(trays):
  gallery=col('0%d | '%(j+1)+ROUTE[j])
  y-=depth
  for n,pos,theta,anchor in band:
   u=anchor+np.array([-16,y,0.])
   show=put(gallery,'Display | '+slug(n),None,u.tolist())
   show.instance_type='COLLECTION';show.instance_collection=models[n]
   show.rotation_euler.z=theta;show.empty_display_size=.171
   pts.append(pos+u)
  tray=Mini(1,label='Tray '+str(j+1));tray.info={}
  tray.box((0,y+depth/2,-.051),(32,depth,.132),['Cream','CoolPaper','Sail','Parchment','Pale'][j],.042)
  install(tray,gallery)
  y-=.777
 native_clock()
 w,h=1680,1620
 delta=(.035,-.492,1.);target,span=range_view(pts,delta,w,h,1.107)
 studio(target,scale(delta,41),span,base=-.244,paper='WarmPaper',w=w,h=h)
 read=bpy.data.texts.new('Longwind | Read this first')
 read.write('Longwind, The Fourth Harbour Post Road\nPajama Miniatures\n\nEach of the 100 Collection assets has a native metre-scale origin.\nUse the Asset Browser or append a collection by number.\nThe five trays show collection instances at real scale. The curve is turned on its tray.\nFor editable placements open one of the five adjacent .blend examples.\nFor matched lighter versions use GLB/Mid or GLB/Far.\nSee START.html for the illustrated guide, actual anchors and licence.\n')
 setup_view()
 write(NATIVE)
if __name__=='__main__':build()
