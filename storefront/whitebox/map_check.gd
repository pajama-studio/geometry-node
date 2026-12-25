extends SceneTree
const NAMES = ["Pip","Pace","Rook"]
func _initialize():
    run.call_deferred()
func run():
    var prepare:=OS.get_environment("PREPARE")=="1"
    var report=[]
    var good:=true
    for who in NAMES:
        var url="res://"+who+".glb"
        var loaded=load(url).instantiate()
        root.add_child(loaded)
        var sk=loaded.find_children("*","Skeleton3D",true,false)[0]
        var sub_path="PATH:"+str(loaded.get_path_to(sk))
        var anim=loaded.find_children("*","AnimationPlayer",true,false)[0]
        if prepare:
            var cfg=ConfigFile.new()
            var err=cfg.load(url+".import")
            if err!=OK:push_error("Missing import file");quit(1);return
            var map=load("res://FirstPlayHumanoid.tres")
            cfg.set_value("params","_subresources",{"nodes":{sub_path:{"retarget/bone_map":map,"retarget/bone_renamer/rename_bones":true}}})
            err=cfg.save(url+".import")
            if err!=OK:push_error("Could not save settings");quit(1);return
            print("Test copy set ",who," ",sub_path," ",sk.get_bone_name(0))
        else:
            var rec={"runner":who,"node":sub_path,"top":sk.get_bone_name(0),"bones":sk.get_bone_count(),"mapped":0,"takes":[]}
            var map=load("res://FirstPlayHumanoid.tres")
            for i in range(map.profile.bone_size):
                var joint=map.profile.get_bone_name(i)
                if map.get_skeleton_bone_name(joint)!="" and sk.find_bone(joint)>=0:rec.mapped+=1
            print("Renamed ",rec)
            good=good and rec.mapped==52 and sk.get_bone_count()==65
            if rec.mapped==52:
                var elbow=sk.find_bone("RightHand")
                var ankle=sk.find_bone("LeftFoot")
                for key in anim.get_animation_list():
                    var clip=anim.get_animation(key)
                    var base=[]
                    var distance=0.
                    for frac in [0.,.25,.5,.75,1.]:
                        anim.play(key,0.)
                        anim.seek(clip.length*frac,true)
                        anim.advance(0.)
                        var a=sk.get_bone_global_pose(elbow).origin
                        var b=sk.get_bone_global_pose(ankle).origin
                        if base.is_empty():base=[a,b]
                        distance=maxf(distance,maxf(a.distance_to(base[0]),b.distance_to(base[1])))
                        good=good and a.is_finite() and b.is_finite()
                    rec.takes.append({"name":key,"max_sampled_hand_or_foot_delta":distance})
                    if distance<.0001:good=false
            report.append(rec)
        loaded.free()
    if not prepare:
        var f=FileAccess.open(OS.get_environment("W")+"/Map-probe.json",FileAccess.WRITE)
        f.store_string(JSON.stringify({"results":report,"pass":good},"  "))
        f.close()
    quit(0 if good else 1)
