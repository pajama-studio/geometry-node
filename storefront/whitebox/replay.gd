extends SceneTree
var lab
var tick=0
var state=0
var counts=[]
var logs=[]
var good=true
var first_path=[]
var pre_landing_error:=0.0
var launch_locations=[]
var marks=[]
func _initialize():
    lab=load("res://Play.tscn").instantiate()
    lab.manual=true
    root.add_child.call_deferred(lab)
func ensure(value,desc):
    good=good and value
    if not value:push_error(desc)
func _physics_process(_dt):
    if not lab.is_node_ready():return false
    tick+=1
    var dt=1./60.
    if tick>4000:
        push_error("Test stalled");quit(1);return false
    match state:
        0:
            lab.command(KEY_P)
            state=1;tick=0
        1,2,4,6:
            lab.replay_step(dt)
            if state==1:
                if lab.runner.jumps==1 and launch_locations.is_empty():
                    launch_locations.append(lab.runner.last_takeoff)
                if lab.runner.last_distance==0.0:first_path.append(lab.runner.position)
            elif state==2 and not lab.finished:
                if lab.runner.jumps==1 and launch_locations.size()==1:
                    launch_locations.append(lab.runner.last_takeoff)
                if tick<=first_path.size():
                    pre_landing_error=maxf(pre_landing_error,lab.runner.position.distance_to(first_path[tick-1]))
            if not lab.finished:return false
            logs.append(lab.logbook.back())
            print("Replay ",state," ",lab.outcome_note," label=",lab.trial_status)
            if state==1:
                ensure(lab.logbook.back().result=="finish","Expected A to finish.")
                ensure(lab.personal.is_empty() and lab.attempts.is_empty(),"Demo affected stats.")
                lab.command(KEY_E)
                state=2;tick=0
            elif state==2:
                ensure(lab.logbook.back().result=="fall" and lab.logbook.back().jumps==1,"Expected B to launch and miss.")
                ensure(launch_locations.size()==2 and launch_locations[0].distance_to(launch_locations[1])<.000001,"Launch marks diverge")
                ensure(pre_landing_error<.00005,"Trajectory changed before landing")
                lab.command(KEY_Q)
                state=3;tick=0
            elif state==4:
                ensure(lab.logbook.back().result=="finish","Expected B to finish after adjusting the launch.")
                ensure(lab.traces.size()==1 and lab.personal.size()==1,"Replay changed records.")
                lab.command(KEY_R)
                state=5;tick=0
            else:
                ensure(lab.logbook.back().result=="finish","Expected A to accept the later B takeoff.")
                state=7;tick=0
        3,5:
            var jump_y=10.26 if state==3 else 10.31
            lab.advance(dt,Vector2.ZERO if tick<6 else Vector2(0,-1),lab.runner.position.z<-jump_y and lab.runner.jumps==0)
            if lab.finished:
                ensure(lab.logbook.back().result=="finish","Manual attempt failed")
                print("Live trial ",state," ",lab.last_result)
                logs.append(lab.logbook.back())
                lab.command(KEY_E)
                state+=1
        7:
            lab.command(KEY_R)
            lab.command(KEY_G)
            lab.command(KEY_B)
            lab.advance(dt,Vector2(0,-1))
            ensure(lab.ghost.visible and lab.runner.hint_body.visible,"Overlay controls failed")
            lab.command(KEY_TAB)
            lab.tune(0,1)
            ensure(lab.runner.run_speed==5.5 and lab.ref_trace.is_empty(),"Tuning did not separate records")
            lab.command(KEY_Z)
            ensure(lab.runner.run_speed==5.25,"Defaults failed")
            lab.command(KEY_3)
            ensure(lab.index==2 and lab.version==0 and not lab.panel,"Stage navigation")
            lab.command(KEY_T)
            ensure(lab.runner.actor_index==2,"Fit cycling")
            lab.command(KEY_V)
            var paint=lab.course.get_node("Arrow-Jump_07")
            if paint:ensure(paint.visible,"Paint on")
            lab.command(KEY_V)
            if paint:ensure(not paint.visible,"Blind mode")
            var work=OS.get_environment("W")+"/"
            lab.save_csv(work)
            var first=lab.csv_location
            lab.save_csv(work)
            var second=lab.csv_location
            ensure(first!=second and FileAccess.file_exists(first) and FileAccess.file_exists(second),"CSV save collision")
            var original=FileAccess.get_file_as_string(first)
            ensure(original==FileAccess.get_file_as_string(second) and original.split("\n",false).size()==lab.logbook.size()+1,"Session changed")
            var example=FileAccess.open(work+"example.csv",FileAccess.WRITE)
            example.store_string(original)
            example.close()
            DirAccess.remove_absolute(first)
            DirAccess.remove_absolute(second)
            var file=FileAccess.open(work+"replay.json",FileAccess.WRITE)
            file.store_string(JSON.stringify({"pass":good,"rows":logs,"takeoffs":launch_locations,"before_landing_error_m":pre_landing_error,"csv_rows":lab.logbook.size(),"same_second_save":first!=second},"  "))
            file.close()
            print("REPLAY ",good)
            quit(0 if good else 1)
    return false
