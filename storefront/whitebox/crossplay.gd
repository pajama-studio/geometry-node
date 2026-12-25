extends SceneTree
## Validate remapped FBX actions through the optional scene. Source data stays local.
var good:=true
var report=[]
func _initialize():
    run.call_deferred()
func key(node,code):
    var press:=InputEventKey.new()
    press.pressed=true
    press.physical_keycode=code
    node._unhandled_input(press)

func check_clip(view,target,source):
    var clip=view.collection.get_animation(view.takes[view.selected])
    var skeleton=view.skeleton
    var owner_node=view.player.get_node(view.player.root_node)
    var joints=[]
    var invalid=0
    for t in range(clip.get_track_count()):
        var p:NodePath=clip.track_get_path(t)
        var b=p.get_subname(0)
        if owner_node.get_node_or_null(NodePath(p.get_concatenated_names()))!=skeleton or skeleton.find_bone(b)<0:invalid+=1
        if b not in joints:joints.append(b)
    var steps=roundi(clip.length*30.)+1
    var low=INF
    var highest=-INF
    var max_dist=0.
    var head_range=[INF,-INF]
    var origin=null
    var data={"target":target,"source":source,"joints":joints.size(),"tracks":clip.get_track_count(),"unresolved":invalid,"frames":steps}
    for k in range(steps):
        view.sample(k/30.)
        view.update_view()
        var current=[]
        for bone in ["Hips","Head","LeftFoot","RightFoot","LeftHand","RightHand","LeftToes","RightToes"]:
            var i=skeleton.find_bone(bone)
            var pt=skeleton.global_transform*skeleton.get_bone_global_pose(i).origin
            good=good and pt.is_finite()
            current.append(pt)
        if origin==null:origin=current
        for i in [2,3,4,5]:max_dist=maxf(max_dist,current[i].distance_to(origin[i]))
        low=minf(low,minf(current[6].y,current[7].y))
        highest=maxf(highest,minf(current[6].y,current[7].y))
        head_range=[minf(head_range[0],current[1].y),maxf(head_range[1],current[1].y)]
        if current[1].y<current[0].y or current[1].y-current[0].y>1.5:good=false
    data.merge({"peak_hand_or_foot_movement_m":max_dist,"head_joint_height_m":head_range,"lower_toe_joint_m":[low,highest]})
    if source=="Pip-Motion":
        data["take"]=view.takes[view.selected]
        good=good and joints.size()>10
    else:good=good and joints.size()==52
    good=good and invalid==0 and max_dist>.0001
    report.append(data)

func run():
    var external=OS.get_environment("WITH_SAMPLES")=="1"
    var scene=load("res://TakeCheck.tscn")
    for target in ["Pip","Pace","Rook"]:
        var choices=["Pip-Motion"]
        if external:choices.append_array(["walk","run","jump","idle"])
        for source in choices:
            var view=scene.instantiate()
            view.runner=load("res://"+target+".glb")
            view.motion=load("res://"+source+".fbx")
            root.add_child(view)
            if view.issue!="":
                push_error(view.issue)
                quit(1)
                return
            key(view,KEY_SPACE)
            key(view,KEY_RIGHT)
            good=good and view.paused and is_equal_approx(view.time,1./30.)
            key(view,KEY_LEFT)
            good=good and is_zero_approx(view.time)
            key(view,KEY_SPACE)
            view._process(1./60.)
            good=good and not view.paused and view.time>0.
            key(view,KEY_HOME)
            good=good and is_zero_approx(view.time)
            good=good and view.takes.size()==(9 if source=="Pip-Motion" else 1)
            for i in range(view.takes.size()):
                check_clip(view,target,source)
                key(view,KEY_N)
                good=good and view.selected==(i+1)%view.takes.size() and view.issue==""
            view.free()
    var invalid=scene.instantiate()
    invalid.runner=load("res://Pace.glb")
    invalid.motion=load("res://Pip-Motion.fbx")
    invalid.first_take="Fault control"
    root.add_child(invalid)
    good=good and not invalid.issue.is_empty() and invalid.get_node("Hint").visible
    invalid.free()
    var out=FileAccess.open(OS.get_environment("W")+"/Interop.json",FileAccess.WRITE)
    out.store_string(JSON.stringify({"pass":good,"takes":report,"missing_clip_rejected":true},"  "))
    out.close()
    print("Takes checked ",report.size()," Pass ",good)
    quit(0 if good else 1)
