extends SceneTree
func _initialize():
    scan.call_deferred()
func scan():
    for name in ["Pip-Motion.fbx"]:
        var obj=load("res://"+name).instantiate()
        root.add_child(obj)
        var sk=obj.find_children("*","Skeleton3D",true,false)
        var pl=obj.find_children("*","AnimationPlayer",true,false)
        print(name," ",sk.size()," ",pl.size())
        if not sk.is_empty():
            var bone=sk[0]
            print(obj.get_path_to(bone)," bones ",bone.get_bone_count()," first ",bone.get_bone_name(0)," last ",bone.get_bone_name(bone.get_bone_count()-1)," Hips idx ",bone.find_bone("mixamorig_Hips")," length ",bone.motion_scale)
        if not pl.is_empty():
            var player=pl[0]
            var keys=player.get_animation_list()
            var clip=player.get_animation(keys[0])
            print("Base ",player.get_node(player.root_node).name," tracks ",clip.get_track_count()," example ",clip.track_get_path(0)," duration ",clip.length)
            for t in range(clip.get_track_count()):
                if clip.track_get_path(t).get_subname_count()==0:print("Transform ",clip.track_get_path(t)," ",clip.track_get_type(t)," ",clip.track_get_key_count(t)," ",clip.track_get_key_value(t,0)," ",clip.track_get_key_value(t,clip.track_get_key_count(t)-1))
        obj.free()
    quit()
