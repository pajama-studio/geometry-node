"""Rebuild inspection views directly from the extracted GLBs, including rear and side faces."""
from reopen import *
from photograph import fit
proof=checkdir/'renders';proof.mkdir(exist_ok=True)
scenarios=[
 ('Tidemarch',(0,0,19),84,[(51,-69,33),(-42,58,24)]),
 ('Tidemarch-Travel',(0,0,19),84,[(51,-69,33),(-42,58,24)]),
 ('Tidemarch-Parked',(0,0,19),84,[(0,-70,17)]),
 ('Low-Water-Wharf',(0,1.09,3.47),22.8,[(12,-23,12),(-18,21,9),(23,3,6)]),
 ('Walker',(4.5,0,6.565),23.412,[(8,-26,7),(-3,24,8),(8,3,6)]),
 ('Tide-Drive',(1.164,0,3.132),11,[(4.4,-10,12.41)]),
 ('Great-Light',(0,0,13),24,[(5,-15,2.97)]),
 ('Short-Pier',(0,-1.55,1.35),10,[(-9,-14,8.2)])]
for name,centre,span,deltas in scenarios:
 clean()
 ctx.scene.render.fps=24
 assert bpy.ops.import_scene.gltf(filepath=str(SOURCE/'GLB'/(name+'.glb')))=={'FINISHED'}
 studio(centre,deltas[0],span)
 ctx.scene.frame_set(13)
 ctx.view_layer.update()
 for j,d in enumerate(deltas):
  w,h=(500,760) if name=='Great-Light' else (780,578)
  fit(d,(.045,.046,.045,.056),w,h)
  render(name+'-'+str(j+1),5,proof,w,h)
