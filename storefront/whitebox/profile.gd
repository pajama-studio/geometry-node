extends SceneTree
func _initialize():
    var profile=SkeletonProfileHumanoid.new()
    var table={"Hips":"Hips","Spine":"Spine","Chest":"Spine1","UpperChest":"Spine2","Neck":"Neck","Head":"Head"}
    for s in ["Left","Right"]:
        var members={"Shoulder":"Shoulder","UpperArm":"Arm","LowerArm":"ForeArm","Hand":"Hand","UpperLeg":"UpLeg","LowerLeg":"Leg","Foot":"Foot","Toes":"ToeBase"}
        for name in members:table[s+name]=s+members[name]
        for finger in ["Thumb","Index","Middle","Ring","Little"]:
            var chain=["Proximal","Intermediate","Distal"] if finger!="Thumb" else ["Metacarpal","Proximal","Distal"]
            for i in range(3):table[s+finger+chain[i]]=s+"Hand"+("Pinky" if finger=="Little" else finger)+str(i+1)
    var root_folder=OS.get_environment("K")
    var bind=BoneMap.new()
    bind.profile=profile
    var report=[]
    for key in table:
        bind.set_skeleton_bone_name(key,"mixamorig_"+table[key])
    var file=root_folder+"/Godot/FirstPlayHumanoid.tres"
    if OS.get_environment("WRITE_MAP")=="1":
        var code=ResourceSaver.save(bind,file)
        assert(code==OK)
        var path=root_folder+"/Data/Runners/Joint-map.csv"
        var chart=FileAccess.open(path,FileAccess.WRITE)
        chart.store_csv_line(["Humanoid","Mixamo","Godot"])
        for key in table:
            chart.store_csv_line([key,"mixamorig:"+table[key],bind.get_skeleton_bone_name(key)])
        chart.close()
    var check=ResourceLoader.load(file,"BoneMap",ResourceLoader.CACHE_MODE_IGNORE)
    var failures=0
    for who in ["Pip","Pace","Rook"]:
        var runner=load("res://Assets/Runners/"+who+".glb").instantiate()
        var anim=runner.find_children("*","AnimationPlayer",true,false)[0]
        var sk=runner.find_children("*","Skeleton3D",true,false)[0]
        var got=[]
        for j in range(profile.bone_size):
            var std=profile.get_bone_name(j)
            var real=check.get_skeleton_bone_name(std)
            if real!=&"":
                var bone=sk.find_bone(real)
                if bone<0 or bone in got:failures+=1
                got.append(bone)
        if got.size()!=52 or sk.get_bone_count()!=65 or anim.get_animation_list().size()!=9:failures+=1
        report.append({"runner":who,"profile":"SkeletonProfileHumanoid","mapped":got.size(),"bones":sk.get_bone_count(),"animations":anim.get_animation_list()})
        runner.free()
    print("Joint maps ",report," failures ",failures)
    var log=FileAccess.open(OS.get_environment("W")+"/humanoid.json",FileAccess.WRITE)
    log.store_string(JSON.stringify(report,"  "))
    log.close()
    quit(failures)

