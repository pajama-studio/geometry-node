extends Node
## Local build check. Inert unless explicitly requested at launch.
var stage:=0
var count:=0
func _ready():
    if not OS.get_cmdline_user_args().has("--check-course"):
        set_physics_process(false)
        queue_free()
func _physics_process(_dt):
    var lab=get_parent()
    count+=1
    if count>1700:
        print("CHECK_FAIL timeout")
        get_tree().quit(1)
        return
    if count==12:
        if lab.index!=6 or lab.runner.avatar==null or absf(lab.goal_spawn.z+58.)>.001 or lab.course.get_child_count()!=37:
            print("CHECK_FAIL first scene ",lab.index,lab.goal_spawn,lab.course.get_child_count())
            get_tree().quit(1)
            return
        print("CHECK_ENTRY ",lab.EXP[lab.index].key," ",lab.runner.avatar.name," ",lab.goal_spawn)
        lab.command(KEY_P)
        stage=1
    elif stage==1 and lab.finished:
        print("CHECK_SAMPLE ",lab.logbook.back())
        if lab.logbook.back().result!="finish":
            get_tree().quit(1)
            return
        stage=2
        lab.command(KEY_E)
    elif stage==2 and lab.finished:
        print("CHECK_REPLAY ",lab.logbook.back())
        if lab.logbook.back().result!="fall":
            get_tree().quit(1)
            return
        stage=3
        lab.command(KEY_7)
    elif stage==3:
        lab.command(KEY_T)
        lab.command(KEY_Q)
        if lab.version==1 and lab.index==6 and lab.runner.actor_index==2:
            print("CHECK_PASS ",lab.course.name," ",lab.runner.avatar.name)
            get_tree().quit(0)
        else:
            print("CHECK_FAIL selection")
            get_tree().quit(1)
