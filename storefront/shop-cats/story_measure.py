from stories import *
for key in sys.argv[sys.argv.index('--')+1:]:
 s=loadshoot(key)
 for t in [0,16,32,44,56,68,78,93]:
    s.frame_set(t+1)
    if key=='Parcel':
        for i in ['Tail.001','Torso.001','Head','Head.001']:
            o=bpy.data.objects[i]
            v=data_world(o)
            print(t,i,np.round(v.min(0),2),np.round(v.max(0),2))

