"""Recomposable miniature scenes. Stage level matches all four paw soles."""
from objects import *
def place(c,key,x=0,y=0,h=0,angle=0):
    return asset(key).item(c,(x,y,h),angle,rough=ASSETS[key][1])
def feature(ix,k):
    p=profile(ix)
    root,obs=openfile(K/'Blender'/(p.label+'.blend'))
    scene=ctx.scene
    action=switch(root,k,0)
    for other in list(bpy.data.actions):
      if other!=action:bpy.data.actions.remove(other)
    scene.name=p.name+' | '+action.name
    scene.render.film_transparent=False
    return p,root,obs,scene
def tint(color='efdcbc',strength=.74):
    s=ctx.scene
    w=s.world.node_tree;b=w.nodes.get('Background')
    b.inputs[1].default_value=strength
    light=w.nodes.new('ShaderNodeLightPath');mix=w.nodes.new('ShaderNodeMixRGB');mix.inputs[1].default_value=(.82,.86,1,1)
    mix.inputs[2].default_value=(*[c*1.37 for c in rgb(color)],1)
    mix.location=(-345,287);light.location=(-581,275)
    w.links.new(light.outputs['Is Camera Ray'],mix.inputs[0]);w.links.new(mix.outputs[0],b.inputs[0])
def keyed(ob,field,values,idx=None):
    for i,val in enumerate(values):
      if idx is None:setattr(ob,field,val)
      else:getattr(ob,field)[idx]=val
      ob.keyframe_insert(data_path=field,frame=i+1)
    ac=ob.animation_data.action
    for fc in ac.layers[0].strips[0].channelbags[0].fcurves:
     for q in fc.keyframe_points:q.interpolation='LINEAR'
    return ac
def fixcolors():
    # Solid mode in cat scenes uses a texture, the props also have a matching colour attribute.
    for o in ctx.scene.objects:
      if o.type=='MESH' and 'Pigment' in o.data.color_attributes:
       o.color=(*[float(c)for c in o.data.color_attributes['Pigment'].data[0].color[:3]],1)
def bakehouse():
    p,root,obs,s=feature(1,0)
    table=col('01 | Bakers counter')
    tray=col('02 | This morning')
    stage=col('03 | A small accident')
    setpieces=[
      place(table,'Bread-counter',0,5.3,-88),
      place(table,'Cafe-window',-.5,47.68),
      place(table,'Sprig',-61.5,-6.2,0,49),
      place(tray,'Serving-board',-33.8,-22.4,0,11),
      place(tray,'Country-loaf',-33.6,-22.1,2.1,21),
      place(tray,'Cake-stand',44.8,7.2,0,-17),
      place(tray,'Croissant',38.7,2.9,10,78),
      place(tray,'Croissant',50.87,4.64,10,-72),
      place(tray,'Croissant',43.93,14.8,10,6),
      place(tray,'Flour-tin',23.4,27.6,0,37),
      place(tray,'Pastry-bag',-61,26.9,0,22),
      place(tray,'Counter-bell',33.64,-27.8,0,4)
    ]
    trace=cup_path(p,root,obs)
    cup=place(stage,'Tea-mug',trace['x']*100,trace['y'][0]*100,0,2)
    keyed(cup,'location',trace['y'],1)
    s.frame_set(1)
    for frame,title in [(1,'The coast is clear'),(20,'First touch'),(38,'Did you see that?'),(79,'One more'),(95,'Stop!'),(118,'No witnesses')]:
       s.timeline_markers.new(title,frame=frame)
    tint('e3d0af',.61)
    cam((0,-.078,.207),(.962,-1,.437),1.058,1536,1168)
    fixcolors()
    return root,obs,setpieces+[cup]
def lit_sample(root,obs,props,stem,marks,views):
    for mark in marks:
     ctx.scene.frame_set(mark+1)
     for idx,(center,rot,scale) in enumerate(views):
      cam(center,rot,scale,804,630)
      photo(W/'study'/f'{stem}-{mark:03d}-{idx}.png',9)
def exportstory(label,root,obs,items):
    s=ctx.scene;s.frame_set(1)
    base=K/'Scenes'
    c=s.camera;rot=c.rotation_euler.to_matrix();v=rot@V3((0,0,1))
    save(base/(label+'.blend'),root,center=c.location-v*3.15,view=v,distance=c.data.ortho_scale*1.374)
    export_glb(base/(label+'.glb'),[root]+obs+items,'SCENE')
    h=glb_header(base/(label+'.glb'));print('SCENE',label,len(h['nodes']),[(a['name'],len(a['channels']))for a in h.get('animations',[])],flush=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 r,obs,ps=bakehouse()
 if 'test' in args:
    lit_sample(r,obs,ps,'bake3',[36,57,94],[
      ((0,-.078,.207),(1.08,-1,.627),1.106),((.024,-.072,.222),(1.72,-1,.611),1.029)])
 if 'save' in args:exportstory('Double-Take',r,obs,ps)
