extends SceneTree
func _initialize():
    var avatar = load("res://Assets/Runners/Pace.glb").instantiate()
    root.add_child(avatar)
    avatar.print_tree_pretty()
    var ap=avatar.find_children("*","AnimationPlayer")[0]
    print(ap.get_animation_list())
    var sk=avatar.find_children("*","Skeleton3D")[0]
    print(sk.get_bone_count()," bones ",sk.get_bone_name(0)," ", sk.get_bone_name(2)," ",sk.get_bone_name(9))
    for n in ap.get_animation_list():
        print(n," ", ap.get_animation(n).length,"s ",ap.get_animation(n).get_track_count())
    quit()
