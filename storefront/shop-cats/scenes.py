"""Five short performances. Individual native cameras; prop movement is baked in GLB."""
from stage import *
from itertools import combinations
def follow(root,k,l):
 ac=root.animation_data.action;second=bpy.data.actions[CLIPS[l][0]];base=CLIPS[k][1]
 def bag(action):return action.layers[0].strips[0].channelbags[0]
 source={(c.data_path,c.array_index):c for c in bag(second).fcurves}
 for c in bag(ac).fcurves:
   nxt=source[c.data_path,c.array_index];n=len(c.keyframe_points)
   frames=[(pt.co.x+base,pt.co.y)for pt in list(nxt.keyframe_points)[1:]]
   c.keyframe_points.add(len(frames))
   for j,xy in enumerate(frames):
      pt=c.keyframe_points[n+j];pt.co=xy;pt.interpolation='LINEAR'
   c.update()
 ac.name='If it fits';ctx.scene.frame_end=CLIPS[l][1]+base+1
def box():
    p,root,obs,s=feature(24,10)
    kit=col('01 | Before the shop opens')
    carton=col('02 | Special delivery')
    items=[place(kit,'Studio-floor',0,0,-6),place(kit,'Reading-lamp',-39,5.8,angle=13),
     place(kit,'Open-book',-37.13,-23.4,0,12),place(kit,'Book-crate',-37.7,35.47,0,-8),
     place(kit,'Library-book',34.87,-14.37,0,-14),place(kit,'Library-book',35.74,-13.9,3.809,4),
     place(kit,'Sprig',42.41,21.96,angle=-52),
     place(carton,'Shipping-box',1.83,-34.78),
     place(carton,'Felt-mouse',3.08,-36.48,.572,90)]
    for f,n in [(1,'A parcel'),(32,'Sniff'),(48,'Squeak?'),(74,'An empty room')]:s.timeline_markers.new(n,frame=f)
    tint('e1d7c5',.665)
    cam((0,-.104,.178),(-.84,-1,.68),1.124,1536,1168)
    return root,obs,items
def record():
    p,root,obs,s=feature(12,8)
    deck=col('01 | Listener')
    music=col('02 | Side A')
    items=[place(deck,'Studio-floor',0,0,-6),place(deck,'Record-bin',37.2,32.01,angle=13),
     place(deck,'Monitor',-30,6.4,angle=16),
     place(deck,'Album-jacket',-28.13,-23.11,angle=6),
     place(music,'Stereo-amp',39.3,-8.86),place(music,'Turntable',39.3,-8.86,10.324)]
    disc=place(music,'Long-play',36.3,-8.86,17.324)
    keyed(disc,'rotation_euler',[-tau*t/43.2 for t in range(73)],2)
    s.frame_set(1)
    for f,n in [(1,'Needle down'),(10,'A little crackle'),(29,'Did you hear that?'),(58,'As you were')]:s.timeline_markers.new(n,frame=f)
    tint('ecd7c2',.665);cam((.042,-.027,.185),(.962,-1,.72),1.231,1536,1168)
    return root,obs,items+[disc]
def bedscene():
    p,root,obs,s=feature(43,7)
    soft=col('01 | Soft furnishings')
    toys=col('02 | Play corner')
    items=[place(soft,'Studio-floor',0,0,-12.44),place(soft,'Reading-mat',0,0,-6.44),
     place(soft,'Round-bed',0,0,-5.6),place(toys,'Ball-of-yarn',-42,-13.57,-5.6,-52),
     place(toys,'Kibble-bowl',41.11,-6.12,-5.6,3),place(toys,'Catnip-trout',30.4,-28.27,-5.6,52)]
    for f,n in [(1,'Found it'),(16,'Left'),(29,'Right'),(43,'Nearly asleep'),(68,'That will do')]:s.timeline_markers.new(n,frame=f)
    tint('e4d3ba',.613);cam((0,-.058,.151),(.56,-1,.679),1.047,1536,1168)
    return root,obs,items
def fits():
    p=profile(7)
    root,obs=openfile(K/'Blender'/(p.label+'.blend'));s=ctx.scene
    action=switch(root,4,0);follow(root,4,5)
    for a in list(bpy.data.actions):
      if a!=action:bpy.data.actions.remove(a)
    s.name='Biscuit | If it fits';s.render.film_transparent=False
    room=col('01 | The wrong bed')
    items=[place(room,'Studio-floor',0,0,-6.496),place(room,'Produce-carton',0,2.74,-.496),
      place(room,'Round-bed',-42.81,1.38,-.496,8),place(room,'Felt-mouse',35.47,-20.86,-.496,-18),
      place(room,'Scratching-post',37.71,15.91,-.496,-60)]
    items[2].scale=(.858,.858,.858)
    for f,n in [(1,'Try the box'),(22,'Plenty of space'),(43,'Claimed'),(82,'I live here now')]:s.timeline_markers.new(n,frame=f)
    tint('e9d6c3',.63);cam((-.018,.015,.159),(.715,-1,.65),1.21,1536,1168)
    return root,obs,items
STAGES={'Double-Take':bakehouse,'Special-Delivery':box,'Side-A':record,'Make-Biscuits':bedscene,'If-It-Fits':fits}
MARKS={'Double-Take':(36,56,94),'Special-Delivery':(0,39,56),'Side-A':(0,25,40),'Make-Biscuits':(0,29,43),'If-It-Fits':(0,32,76)}
def run(key,options):
    r,obs,pieces=STAGES[key]();s=ctx.scene
    if 'save' in options:exportstory(key,r,obs,pieces)
    if 'test' in options or 'proof' in options:
     s.render.resolution_x=732;s.render.resolution_y=556
     for j in MARKS[key] if 'proof' in options else MARKS[key][-1:]:
      s.frame_set(j+1)
      photo(W/'art'/f'play-{key}-{j:03d}.png',8)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for key in args[1:] or STAGES:run(key,args[0].split('+'))
