from studies import *
from photograph import *
def mark_case(index,lib):
 name=studytitles[index];s=ctx.scene;s.name=name
 s.use_fake_user=True;s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
 s.frame_start=1;s.frame_end=2
 s['Diagram']='Frame 1 shows the fit. Frame 2 separates each module for inspection. The GLB contains only the assembled study.'
 first=make_study(index)
 live=scene_nodes(lib,first)
 ctx.preferences.edit.keyframe_new_interpolation_type='CONSTANT'
 for a,b in zip(first,make_study(index,separated=True)):
  ob=live[a['name']]
  for i,elem in enumerate([a,b]):
   ob.location=elem['at'];ob.keyframe_insert(data_path='location',frame=i+1,group='Diagram')
  ob.animation_data.action.name='Separate | '+ob.name
 targets=[(0,0,18),(1.164,0,3.132),(0,-1.55,1.35)]
 deltas=[(5,-15,2.97),(4.4,-10,12.41),(-9,-14,8.2)]
 wh=[(950,1710),(1560,1350),(1710,1368)]
 s.timeline_markers.new('Fitted',frame=1);s.timeline_markers.new('Separated diagram',frame=2)
 studio(targets[index],deltas[index],[34,11,10][index])
 objs=[]
 for f in [2,1]:
  s.frame_set(f);ctx.view_layer.update()
  objs.append(points())
 fit(deltas[index],(.062,.056,.062,.072),*wh[index],np.concatenate(objs))
 s.cycles.device='CPU';s.cycles.samples=32;s.render.filepath='//Render/'+studykeys[index]+'.png'
 setup_view()
 for ob in s.objects:
  if ob.type=='CAMERA':ob.hide_select=True
 print('Setup',name,len(s.objects))
def build_studies():
 clean();lib=models();names=[]
 for i in range(3):
  if i:ctx.window.scene=bpy.data.scenes.new(studytitles[i])
  mark_case(i,lib);names.append(ctx.scene)
 ctx.window.scene=names[1];setup_view()
 p=K/'Blender/Assembly-Studies.blend'
 assert bpy.ops.wm.save_as_mainfile(filepath=str(p),compress=True,copy=True,relative_remap=False)=={'FINISHED'}
 print('Study names',[s.name for s in bpy.data.scenes])
def shoots():
 load('Assembly-Studies',1)
 for i,key in enumerate(studykeys):
  ctx.window.scene=bpy.data.scenes[studytitles[i]]
  for f in [1,2]:
   ctx.scene.frame_set(f)
   # Crop to the camera frame shared with the other state.
   width=ctx.scene.render.resolution_x;height=ctx.scene.render.resolution_y
   fac=1150/max(width,height)
   render(key+'-'+str(f),10,PICS,round(width*fac),round(height*fac))
if __name__=='__main__':
 for op in sys.argv[sys.argv.index('--')+1:]:
  if op=='save':build_studies()
  if op=='shoot':shoots()
