from photograph import *
def load(name='ScratchTree',source=False):
 if source:bpy.ops.wm.open_mainfile(filepath=str(HOME/(name+'.blend')),load_ui=False,use_scripts=False)
 else:
  bpy.ops.wm.read_factory_settings(use_empty=True)
  assert bpy.ops.import_scene.gltf(filepath=str(HOME/(name+'.glb')))=={'FINISHED'}
 ctx.view_layer.update()
def stage():
 lights();s=ctx.scene
 s.view_settings.exposure=.22
 for o in s.objects:
  if o.type!='LIGHT':continue
  if o.name=='Soft sun':o.data.energy=2.67;o.data.angle=.31
  if o.name=='Sky':o.data.energy=285.
  if o.name=='Rim':o.data.energy=328.
  if o.name=='Bounce':o.data.energy=110.
def snap(name,target,eye,width,w,h,n=8):
 camera(target,eye,width,w,h);s=ctx.scene
 s.cycles.samples=n
 s.render.filepath=str(W/'proof'/(name+'.png'));bpy.ops.render.render(write_still=True)
def move(lift,pull=0):
 a=bpy.data.objects
 a['Shuttle'].location.z=1.14+lift
 a['ScratchPad'].location.z=.46-pull
 a['Counterweight'].location.z=1.795-lift
 a['LoadLine'].scale.z=1-lift/1.024
 a['ReturnLine'].scale.z=1+lift/.356
 for obj,ang in [('Sheave',-lift/.15),('Pawl',-.61 if lift else 0)]:
  a[obj].rotation_mode='XYZ';a[obj].rotation_euler.x=ang
 ctx.view_layer.update()
if __name__=='__main__':
 for option in sys.argv[sys.argv.index('--')+1:]:
  load('ScratchTree-Lite'if option=='Lite'else'ScratchTree')
  stage()
  if option=='Test':snap(option,(0,1.48,.984),(6.55,-9.56,5.75),4.775,986,950,5)
  if option=='Rear':snap(option,(0,1.48,.984),(-5.7,9.84,4.75),4.6,924,860,5)
  if option=='Head':snap(option,(.55,.06,.53),(-2.3,-9.45,3.04),1.25,850,836,6)
  if option=='Wheel':snap(option,(-1.07,1.747,1.644),(8.46,-3.76,2.38),1.893,891,875,6)
  if option=='Raised':
   move(.78,.08)
   snap(option,(0,1.48,1.064),(6.55,-9.56,5.75),4.775,986,950,5)
  if option=='Lite':snap(option,(0,1.48,.984),(6.55,-9.56,5.75),4.775,986,950,5)
