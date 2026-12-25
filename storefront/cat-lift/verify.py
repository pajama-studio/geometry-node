"""Reopen editable .blend with Python auto-execution disabled, then independently import the two GLBs."""
from native import *
from mathutils import Matrix
def ladder_state(opened):
 for name,hide in [('LadderRolled',opened),('LadderPull',opened),('LadderDown',not opened),('FootStep',not opened)]:
  o=bpy.data.objects[name];o.hide_render=hide;o.hide_viewport=hide
def import_lift():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 s=ctx.scene;s.render.fps=24;s.render.fps_base=1
 for name in ['Bellwater-Cat-Lift','Ladder-Down']:
  assert bpy.ops.import_scene.gltf(filepath=str(M/(name+'.glb')))=={'FINISHED'}
 obj=bpy.data.objects
 assert obj['LadderDown'].parent is None and obj['LadderDown'].location.length<1e-6
 obj['LadderDown'].parent=obj['LadderSocket']
 ladder_state(False)
 s.frame_set(0);ctx.view_layer.update()
 assert list(bpy.data.actions.get('LiftOnce').frame_range)==[0.,108.]
def test():
 a,b=create()
 maximum=0.;cases=0;poses=0;errs=[]
 def observed(d,s,unrolled,tag):
  nonlocal cases,poses,maximum
  all_nodes=a.table(d,s)
  for k,t in b.table().items():
   all_nodes[k]=dict(t,at=plus(LADDER,t['at']))
  for k,v in all_nodes.items():
   mode=bpy.data.objects[k]
   hidden=(unrolled and k in ['LadderRolled','LadderPull']) or(not unrolled and k in ['LadderDown','FootStep'])
   assert mode.hide_viewport==mode.hide_render==hidden,(k,tag,mode.hide_viewport,mode.hide_render,hidden)
   if hidden:continue
   expected=Matrix.Translation(v['at'])@Matrix.Rotation(v['a'],4,'Y')@Matrix.Diagonal(Vector((1.,1.,v['z'],1.)))
   err=max(abs(x-y)for r1,r2 in zip(expected,mode.matrix_world)for x,y in zip(r1,r2))
   if err>.000012:errs.append((k,tag,err))
   maximum=max(maximum,err)
   cases+=1
  poses+=1
 def anatomy():
  objects=bpy.data.objects
  assert set(objects.keys())==set(a.nodes)|set(b.nodes)
  assert not bpy.data.texts and not bpy.data.libraries and not bpy.data.cameras
  assert not [x for x in bpy.data.images if x.filepath]
  tri=0
  for kit in [a,b]:
   for k,node in kit.nodes.items():
    obj=objects[k]
    assert (obj.parent.name if obj.parent else None)==('LadderSocket'if k=='LadderDown'else node['par']),k
    if k in kit.layers:
     assert obj.type=='MESH'
     mesh=obj.data;mesh.calc_loop_triangles()
     assert len(mesh.loop_triangles)==sum(len(f)-2 for f in kit.layers[k].f)
     assert not mesh.validate()
     tri+=len(mesh.loop_triangles)
     actual=np.empty(len(mesh.vertices)*3,dtype='float32')
     mesh.vertices.foreach_get('co',actual)
     expected=np.asarray(kit.layers[k].v,dtype='float32')
     # Reimport may split vertices at smoothing or colour boundaries.
     for reducer in [np.min,np.max]:
      assert np.max(abs(reducer(actual.reshape(-1,3),axis=0)-reducer(expected,axis=0)))<.000004,k
  assert tri==a.ntri()+b.ntri()
  print('Mesh and node inventory',len(objects),tri,flush=True)
 bpy.ops.wm.open_mainfile(filepath=str(M/'Bellwater-Cat-Lift.blend'),load_ui=False,use_scripts=False)
 root=bpy.data.objects['BellwaterLift'];sc=ctx.scene
 assert root.animation_data.action.name=='LiftOnce' and sc.frame_start==1 and sc.frame_end==109
 assert sc.unit_settings.system=='METRIC' and sc.unit_settings.scale_length==1
 anatomy()
 travel=[2.4,0.,1.8,2.47]
 for length in travel:
  for folded in [True,False]:
   root['Travel']=length;root['Unroll']=not folded;root.update_tag()
   for i in range(FRAMES+1):
    sc.frame_set(i+1);ctx.view_layer.update()
    d,s=sample(i);observed(d*length/RISE,s,not folded,('native',i,length,folded))
 drivers=[fc.driver for obj in bpy.data.objects if obj.animation_data for fc in obj.animation_data.drivers]
 assert len(drivers)==17 and all(t.is_valid and t.is_simple_expression for t in drivers)
 root.animation_data.action=None
 root['Travel']=2.23;root['Progress']=.5;root['Release']=.61;root['Unroll']=True
 root.update_tag();sc.frame_set(9);ctx.view_layer.update()
 observed(2.23*.5,STROKE*.61,True,'manual')
 if errs:raise RuntimeError(str(errs[:6]))
 nativePoses=poses;nativePeak=maximum;maximum=0.
 import_lift()
 anatomy()
 for up in (False,True):
  ladder_state(up)
  for i in range(FRAMES+1):
   ctx.scene.frame_set(i);ctx.view_layer.update()
   d,s=sample(i)
   observed(d,s,up,('imported',i))
 if errs:raise RuntimeError(str(errs[:6]))
 print('Checked',cases,'transforms',nativePeak,maximum)
 out=dict(blender=bpy.app.version_string,autoexec=False,driverCount=17,editableRisesMetres=travel,manualPoseWithActionDetached=True,nativePoses=nativePoses,
   reimportedPoses=poses-nativePoses,nodeMatricesChecked=cases,peakMatrixEntryError=dict(native=nativePeak,glbImport=maximum),
   verified='Names, parentage, local bounds, triangle counts, visibility, world-space node matrices, no linked files. Both ladder states. Source frames 1 to 109, reimport frames 0 to 108.')
 (W/'native-test.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':test()
