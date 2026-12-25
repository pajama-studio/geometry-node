extends SceneTree
## Run only on a test copy modified according to Guide/Courses.html.
var lab
var phase:=-1
var tick:=0
var high:=0.
var good:=true
var sets=[]
var runs=[]
var folder=OS.get_environment("W")+"/"
var previous=0

func _initialize():
    lab=load("res://Play.tscn").instantiate()
    lab.manual=true
    root.add_child.call_deferred(lab)
    for actor in [1,0,2]:
        for kind in ["Original A","Custom B","Stair build","Reverse build"]:
            sets.append([actor,kind])

func ensure(ok:bool,msg:String):
    if not ok:push_error(msg)
    good=good and ok

func load_lane():
    for child in lab.course.get_children():
        if child is Marker3D:continue
        lab.course.remove_child(child)
        child.queue_free()
    var i=0
    for entry in [["Deck-4-4",-2.,0.],["Rise-15",-7.,0.],["Table-150",-12.,0.],["Fall-150",-17.,180.],["Deck-4-4",-22.,0.]]:
        var item=load("res://Parts/"+entry[0]+".tscn").instantiate()
        lab.course.add_child(item,true)
        item.position=Vector3(0,0,entry[1])
        item.rotation_degrees=Vector3(0,entry[2],0)
        i+=1
    ensure(i==5,"Expected five pieces")
    ensure(lab.course.find_children("*","CollisionShape3D",true,false).size()==14,"Unexpected number of shapes")

func start_run():
    phase+=1;tick=0;high=0
    previous=lab.defeats
    var entry=sets[phase]
    var c=entry[1]
    lab.set_stage(5,0 if c=="Original A" else 1)
    lab.rebuild_actor(entry[0])
    lab.restart()
    if c=="Original A":
        ensure(lab.course.get_node("Cover-140_07").position==Vector3(-1.75,0,-9),"The A wall moved")
    elif c=="Custom B":
        ensure(lab.course.get_node("Cover-140_08").position==Vector3(1.75,0,-9),"Incorrect wall in B")
        ensure(lab.EXP[5].choices[1]=="Right","Caption should reflect the new test")
    else:load_lane()
    if c=="Reverse build":
        lab.runner.reset_at(Vector3(0,0,-22.5))
        lab.runner.yaw=PI

func _physics_process(_delta:float):
    if not lab.is_node_ready():return false
    if phase<0:
        start_run()
        return false
    tick+=1
    if tick<5:return false
    var c=sets[phase][1]
    var r=lab.runner
    var reverse=c=="Reverse build"
    if reverse:r.simulate(1./60.,Vector2(0,-1),false,false,false)
    else:lab.advance(1./60.,Vector2(0,-1),false,false,false)
    high=maxf(high,r.position.y)
    var end=(r.position.z>=-1.75 and r.grounded) if reverse else lab.finished
    if end or tick>425 or lab.defeats>previous:
        ensure(end and tick<=425 and lab.defeats==previous,"Route not passable "+str(sets[phase])+" at "+str(r.position))
        if "build" in c:
            ensure(absf(high-1.5)<.02 and absf(r.position.y)<.025,"Elevation mismatch")
        var result={"case":c,"actor":r.NAMES[r.actor_index],"peak":high,"end":r.position,"passed":end}
        if c=="Original A" or c=="Custom B":result["row"]=lab.logbook.back()
        runs.append(result)
        if phase+1<sets.size():start_run()
        else:
            for k in [0,1,2,3]:
                for amount in [-24,48]:
                    for j in range(abs(amount)):lab.tune(k,signi(amount))
                    var values=[r.run_speed,r.jump_velocity,r.gravity,r.reach]
                    var expected=[[3.,8.25],[5.7,9.3],[14.,31.],[3.2,5.95]]
                    ensure(is_equal_approx(values[k],expected[k][int(amount>0)]),"Invalid setting "+str(k)+" "+str(values))
                lab.tune(4,0)
            var f=FileAccess.open(folder+"Workshop.json",FileAccess.WRITE)
            f.store_string(JSON.stringify({"runs":runs,"pass":good,"controls":8},"  "));f.close()
            print("Edited course and recipe ",runs.size()," ",good)
            quit(0 if good else 1)
    return false
