extends Node3D

## Compare two runs with one intended difference. Everything stays in memory until K.
const EXP = preload("res://experiments.gd").TABLE
const LEVELS = [
    preload("res://Courses/01-Fork.tscn"),
    preload("res://Courses/02-Cadence.tscn"),
    preload("res://Courses/03-Profile.tscn"),
    preload("res://Courses/04-Crosscut.tscn"),
    preload("res://Courses/05-Reach.tscn"),
    preload("res://Courses/06-Workshop.tscn"),
    preload("res://Courses/07-Circuit.tscn")]
const HARD = preload("res://Courses/01-Fork-B.tscn")
const CUSTOM_B = preload("res://Courses/06-Workshop-B.tscn")
const CIRCUIT_B = preload("res://Courses/07-Circuit-B.tscn")
const MAP_GUIDE = [
    "Jump straight across or take the ramp on the left.",
    "Pick a flight. The steps rise 10, 15, 20 and 25 cm from left to right.",
    "Hold C to duck. Release under a roof to test the standing check.",
    "Go around the window. Watch for the camera pulling in at each corner.",
    "Pick a lane from 1.5 to 4 m. Jump close to the edge.",
    "Edit the two 06-Workshop scenes. Keep the Spawn and Goal markers.",
    "Jump or take the left beam. Climb the steps, run down the slope, pass cover and check the last gate."
]
@export_range(1,7) var starting_course := 7
@export var start_in_b := false
@onready var runner = $Runner
@onready var course = $Current
@onready var ui = $Overlay/HUD
var index := 0
var version := 0
var elapsed := 0.0
var armed := false
var finished := false
var started := false
var path_name := ""
var detail := ""
var banner := ""
var banner_time := 0.0
var logbook: Array[Dictionary] = []
var personal := {}
var attempts := {}
var traces := {}
var trace: Array = []
var ghost: Node3D
var ghost_player: AnimationPlayer
var ghost_on := false
var ref_trace: Array = []
var ref_label := ""
var panel := false
var metrics := false
var blind := true
var clean := false
var manual := false
var edge_jump := false
var best_delta := 0.0
var trial_status := ""
var scale_speed := 0
var gravity_adjust := 0
var jump_adjust := 0
var zoom_adjust := 0
var saved_input := {}
var input_log: Array = []
var playback: Array = []
var replay_cursor := -1
var replay_settle := 0
var initial_ticks := 0
var source_label := ""
var outcome_note := ""
var sample_a := false
const MAX_LOG := 10800
var step_clock := 0.0
var csv_location := ""
var last_result := ""
var defeats := 0
var start_spawn: Vector3
var goal_spawn: Vector3
var goal_width: float

func _ready() -> void:
    runner.external_tick=true
    index=clampi(starting_course-1,0,LEVELS.size()-1)
    version=int(start_in_b)
    ui.lab=self
    rebuild_actor(runner.actor_index)
    load_stage(true)

func notice(words:String,duration:=1.9) -> void:
    banner=words
    banner_time=duration

func rebuild_actor(idx:int) -> void:
    runner.set_actor(idx)
    if ghost:
        remove_child(ghost)
        ghost.queue_free()
    ghost=runner.ACTORS[runner.actor_index].instantiate()
    ghost.name="Reference"
    add_child(ghost)
    ghost_player=runner.prepare_animation(ghost)
    var glass:=StandardMaterial3D.new()
    glass.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
    glass.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED
    glass.albedo_color=Color(.22,.22,.22,.33)
    for piece in ghost.find_children("*","MeshInstance3D",true,false):
        piece.material_override=glass
        piece.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    ghost.visible=false
    ghost_player.speed_scale=0.0

func key_for(mode:int) -> String:
    return "%s/%s/%d/%d/%d/%d/%d/%d" % [EXP[index].key,runner.NAMES[runner.actor_index],mode,
        scale_speed,jump_adjust,gravity_adjust,zoom_adjust,int(blind)]

func update_settings() -> void:
    runner.run_speed=5.25+.25*scale_speed
    runner.gravity=21.0+gravity_adjust
    runner.jump_velocity=([6.2,7.8][version] if index==4 else 7.3)+jump_adjust*.2
    runner.radius_extra=.05 if index==2 and version==1 else 0.
    runner.assist=[.18,.28][version] if index==1 else .235
    runner.reach=([3.1,5.1][version] if index==3 else 4.2)+zoom_adjust*.25
    runner.floor_snap_length=maxf(.21,runner.assist+.025)

func load_stage(first:=false) -> void:
    var prefab:PackedScene=HARD if index==0 and version==1 else LEVELS[index]
    if index==5 and version==1:prefab=CUSTOM_B
    if index==6 and version==1:prefab=CIRCUIT_B
    if not first or index!=6 or version!=0:
        remove_child(course)
        course.queue_free()
        course=prefab.instantiate()
        add_child(course)
    start_spawn=course.get_node("Spawn").global_position
    var goal: Marker3D=course.get_node("Goal")
    goal_spawn=goal.global_position
    goal_width=goal.get_meta("half_width")
    apply_marks()
    last_result=""
    restart()

func apply_marks() -> void:
    for node in course.get_children():
        if node.is_in_group("Paint") and not (node.name.begins_with("Start") or node.name.begins_with("Finish")):
            node.visible=not blind

func update_reference() -> void:
    ref_label=""
    ref_trace=[]
    var other:=1-version
    if traces.has(key_for(other)):
        ref_trace=traces[key_for(other)]
        ref_label="AB"[other]
    elif traces.has(key_for(version)):
        ref_trace=traces[key_for(version)]
        ref_label="AB"[version]
    ghost.visible=false

func restart() -> void:
    update_settings()
    runner.reset_at(start_spawn)
    started=false
    finished=false
    armed=false
    elapsed=0.0
    trace=[]
    input_log=[]
    playback=[]
    replay_cursor=-1
    outcome_note=""
    sample_a=false
    edge_jump=false
    initial_ticks=0
    path_name=""
    detail=""
    trial_status=""
    best_delta=0.0
    edge_jump=false
    step_clock=0.0
    update_reference()

func set_stage(i:int,mode:int) -> void:
    stop_run("switched")
    index=clampi(i,0,LEVELS.size()-1)
    version=mode%2
    zoom_adjust=0
    scale_speed=0
    jump_adjust=0
    gravity_adjust=0
    banner_time=0
    load_stage()

func record_sample() -> void:
    if trace.size()<10800:
        trace.append([runner.position,runner.look.rotation.y,runner.anim.current_animation,runner.anim.current_animation_position,runner.look.position.y])

func stop_run(reason:String) -> void:
    if not started or finished:return
    var uid:=key_for(version)
    var previous:float=personal.get(uid,0.0)
    var clear:=reason=="finish"
    var replay:=replay_cursor>=0
    var mode:="Example" if sample_a else ("Replay" if replay else "Live")
    var path:=path_name if not path_name.is_empty() else "open"
    var row:Dictionary={
        "input":mode,"course":EXP[index].key,"version":"AB"[version],"variable":EXP[index].experiment,
        "choice":EXP[index].choices[version],"tester":runner.NAMES[runner.actor_index],"result":reason,
        "route":path,"seconds":snappedf(elapsed,.001),"jumps":runner.jumps,"last_jump_m":snappedf(runner.last_distance,.01),
        "run_mps":runner.run_speed,"gravity":runner.gravity,"jump_mps":runner.jump_velocity,"radius_m":snappedf(runner.capsule.radius,.001),
        "height_m":runner.HEIGHTS[runner.actor_index],"step_m":runner.assist,"camera_m":runner.reach,"no_arrows":blind}
    logbook.append(row)
    last_result=("%s  %.2f s" % [path,elapsed]) if clear else "%s  %.2f s" % [reason,elapsed]
    if not replay and reason in ["finish","fall"] and not input_log.is_empty() and input_log.size()<=MAX_LOG:
        saved_input={"key":key_for(0),"version":version,"settle":initial_ticks,"input":input_log,"source":"AB"[version]+"   "+last_result}
    if replay and reason in ["finish","fall","short"]:
        trial_status="Same input" if not sample_a else "Example"
        outcome_note=source_label+"     /     "+"AB"[version]+"   "+last_result
        if sample_a:
            saved_input={"key":key_for(0),"version":0,"input":playback.slice(0,replay_cursor),"source":"A   "+last_result}
            outcome_note="Try E to replay these inputs with a wider gap."
        finished=true
        started=false
        replay_cursor=-1
        ghost.visible=false
        runner.anim.play("Ready",.12)
        runner.anim.speed_scale=1.0
        return
    if clear:
        best_delta=elapsed-previous if previous>0 else 0
        if previous<=0 or elapsed<previous:
            personal[uid]=elapsed
            if trace.size()<10800:traces[uid]=trace.duplicate()
            trial_status="New best" if previous>0 else "First finish"
        else:trial_status="Finish"
        finished=true
        runner.anim.play("Ready",.16)
        runner.anim.speed_scale=1
        ghost.visible=false
    elif reason=="fall":
        defeats+=1
    started=false

func track_route() -> void:
    var x:float=runner.position.x
    var d:float=-runner.position.z
    match index:
        0:
            if d>9 and d<16 and path_name.is_empty():path_name="Ramp" if x< -2.85 else "Gap"
            if runner.jumps>0 and runner.last_distance>0:detail="Last jump   %.2f m" % runner.last_distance
        1:
            var lane:=clampi(floori((x+8)/4),0,3)
            detail="%d cm riser    /    %.1f m up" % [10+5*lane,1.0+.5*lane]
            if d>6.2 and d<12:path_name="%d cm" % (10+5*lane)
        2:
            var lane:=clampi(floori((x+10)/4),0,4)
            if d<11.5:detail="Headroom   %.2f m" % [1.30,1.45,1.65,1.85,2.10][lane]
            elif d<18.5:detail="Width   %.2f m" % [.55,.65,.75,.90,1.20][lane]
            else:detail="Keep low until clear"
            if d>7.7 and d<8.4:path_name="H %.2f" % [1.30,1.45,1.65,1.85,2.10][lane]
            if d>14.7 and d<15.4:path_name=path_name.split(" /")[0]+" / W %.2f" % [.55,.65,.75,.90,1.20][lane]
        3:
            if d>6.9 and path_name.is_empty():path_name="Left" if x<0 else "Right"
            detail="Camera   %.2f m" % runner.cam_length
        6:
            if d>7 and d<13 and path_name.is_empty():path_name="Beam" if x < -2.4 else "Jump"
            if d<16:detail="2.50 m gap   /   2 m beam"
            elif d<28:detail="10 steps   /   15 cm each"
            elif d<38:detail="1.50 m descent"
            elif d<46:detail="Cover and sightlines"
            else:detail="Last gate   "+EXP[index].choices[version]
        5:
            if d>9 and path_name.is_empty():path_name="Left" if x<-.9 else ("Right" if x>.9 else "Centre")
            detail="Course   "+["A","B"][version]
        4:
            var lane:=clampi(floori((x+12)/4),0,5)
            detail="Gap   %.1f m" % (1.5+.5*lane)
            if d>8.4 and d<12.85:path_name="%.1f m" % (1.5+.5*lane)
            if runner.last_distance>0:detail="Travel   %.2f m" % runner.last_distance

func advance(dt:float,axis:Vector2,leap:=false,duck:=false,walk:=false) -> void:
    if panel or finished:return
    if not started and axis.length_squared()<=.01 and not leap:
        initial_ticks=mini(initial_ticks+1,5)
    if not started and (axis.length_squared()>.01 or leap):
        started=true
        var uid:=key_for(version)
        if replay_cursor<0:attempts[uid]=attempts.get(uid,0)+1
    if started and replay_cursor<0 and input_log.size()<=MAX_LOG:
        input_log.append([axis,leap,duck,walk,runner.yaw,runner.pitch])
    runner.simulate(dt,axis,leap,duck,walk)
    if not started:return
    elapsed+=dt
    record_sample()
    track_route()
    if ghost_on and trace.size()<=ref_trace.size() and not trace.is_empty():
        var pose:Array=ref_trace[trace.size()-1]
        ghost.visible=runner.cam_length>1.0
        ghost.position=pose[0]+Vector3.UP*pose[4]
        ghost.rotation.y=pose[1]
        if pose[2]!="":
            if ghost_player.current_animation!=pose[2]:ghost_player.play(pose[2],0)
            ghost_player.seek(pose[3],true)
    else:ghost.visible=false
    if runner.position.y< -1.6:
        var automatic:=replay_cursor>=0
        stop_run("fall")
        if automatic:
            trial_status="Missed the landing"
            runner.reset_at(start_spawn)
            return
        restart()
        notice("Missed the landing. Try again.",1.35)
    elif runner.grounded and runner.position.z<=goal_spawn.z and absf(runner.position.x-goal_spawn.x)<=goal_width:
        stop_run("finish")

func begin_replay(example:=false) -> void:
    if replay_cursor>=0 and not finished:
        return
    if not example and (saved_input.is_empty() or saved_input.key!=key_for(0)):
        notice("Finish or miss a run with these settings first.")
        return
    if example:
        set_stage(0,0)
        if runner.actor_index!=1:rebuild_actor(1)
        blind=true
        apply_marks()
        restart()
        # Hold straight ahead and press jump once. Both passes use these inputs.
        for i in range(345):playback.append([Vector2(0,-1),i==96,false,false,0.,.46])
        sample_a=true
        source_label="Example"
    else:
        stop_run("retry")
        version=1-saved_input.version
        load_stage()
        playback=saved_input.input
        source_label=saved_input.source
    panel=false
    clean=false
    banner_time=0
    replay_settle=5 if example else saved_input.get("settle",5)
    replay_cursor=0

func replay_step(dt:float) -> void:
    if replay_settle>0:
        advance(dt,Vector2.ZERO)
        replay_settle-=1
        return
    if replay_cursor<playback.size():
        var sample:Array=playback[replay_cursor]
        replay_cursor+=1
        runner.yaw=sample[4]
        runner.pitch=sample[5]
        advance(dt,sample[0],sample[1],sample[2],sample[3])
    elif started:
        stop_run("short")
        trial_status="Input ended"

func _physics_process(dt:float) -> void:
    if manual or panel:return
    if banner_time>0:banner_time-=dt
    if replay_cursor>=0:
        replay_step(dt)
    elif not finished:
        runner.yaw+=(float(int(Input.is_physical_key_pressed(KEY_LEFT))-int(Input.is_physical_key_pressed(KEY_RIGHT))))*dt*2.65
        advance(dt,runner.axes(),edge_jump,Input.is_physical_key_pressed(KEY_C) or Input.is_physical_key_pressed(KEY_CTRL),Input.is_physical_key_pressed(KEY_SHIFT))
        edge_jump=false
    ui.queue_redraw()


func save_csv(folder:="user://") -> void:
    if logbook.is_empty():
        notice("Complete or reset a run before saving.")
        return
    var stamp:=Time.get_datetime_string_from_system().replace(":","-")
    var url:=folder+"First-Play-"+stamp+".csv"
    var seq:=1
    while FileAccess.file_exists(url):
        url=folder+"First-Play-"+stamp+"-"+str(seq)+".csv"
        seq+=1
    var file:=FileAccess.open(url,FileAccess.WRITE)
    if file==null:
        notice("The local results folder is unavailable.")
        return
    file.store_csv_line(PackedStringArray(logbook[0].keys()))
    for row in logbook:
        var values:=PackedStringArray()
        for key in logbook[0].keys():values.append(str(row[key]))
        file.store_csv_line(values)
    file.close()
    csv_location=url
    notice("Saved "+url.get_file()+" in user://",3.8)

func open_lab() -> void:
    panel=!panel
    if panel:
        clean=false
        runner.anim.speed_scale=0
    else:
        runner.anim.speed_scale=1
    edge_jump=false
    ui.queue_redraw()

func tune(which:int,signum:int) -> void:
    stop_run("tuned")
    match which:
        0: scale_speed=clampi(scale_speed+signum,-9,12)
        1: jump_adjust=clampi(jump_adjust+signum,-8,10)
        2: gravity_adjust=clampi(gravity_adjust+signum,-7,10)
        3: zoom_adjust=clampi(zoom_adjust+signum,-4,7)
        4:
            scale_speed=0
            jump_adjust=0
            gravity_adjust=0
            zoom_adjust=0
    restart()
    if panel:runner.anim.speed_scale=0
    ui.queue_redraw()

func command(key:int) -> void:
    match key:
        KEY_TAB, KEY_ESCAPE: open_lab()
        KEY_SPACE:
            if not panel:edge_jump=true
        KEY_1,KEY_2,KEY_3,KEY_4,KEY_5,KEY_6,KEY_7:
            set_stage(key-KEY_1,0)
            panel=false
        KEY_R:
            stop_run("reset")
            restart()
            panel=false
        KEY_Q:
            stop_run("switched")
            version=1-version
            load_stage()
            panel=false
        KEY_T:
            stop_run("changed runner")
            rebuild_actor(runner.actor_index+1)
            restart()
            notice("%s   /   %.2f m" % [runner.NAMES[runner.actor_index],runner.capsule.height])
            panel=false
        KEY_B: runner.hint_body.visible=not runner.hint_body.visible
        KEY_V:
            stop_run("changed signs")
            blind=!blind
            apply_marks()
            restart()
            notice("Route paint off" if blind else "Route paint on")
            if panel:runner.anim.speed_scale=0
        KEY_G:
            ghost_on=!ghost_on
            if not ghost_on:ghost.visible=false
            notice(("Reference "+ref_label+" enabled" if ref_label!="" else "Finish once to record a reference") if ghost_on else "Reference off")
        KEY_F:
            if not panel and not finished and not runner.try_signal():
                notice("Stop on open ground to check reach.")
        KEY_M: metrics=!metrics
        KEY_H:
            if not panel:clean=!clean
        KEY_K: save_csv()
        KEY_E: begin_replay()
        KEY_P: begin_replay(true)
        KEY_HOME:
            runner.yaw=0
            runner.pitch=.46
            if finished:runner.update_camera(0,true)
        KEY_Z:
            if panel:tune(4,0)
        KEY_MINUS:
            if panel:tune(0,-1)
        KEY_EQUAL:
            if panel:tune(0,1)
    ui.queue_redraw()

func _unhandled_input(event:InputEvent) -> void:
    if event is InputEventKey and event.pressed and not event.echo:
        if event.meta_pressed or event.alt_pressed:return
        command(event.physical_keycode if event.physical_keycode else event.keycode)
    elif event is InputEventMouseMotion:
        if not panel and event.button_mask&MOUSE_BUTTON_MASK_RIGHT:
            runner.yaw-=event.relative.x*.005
            runner.pitch=clampf(runner.pitch+event.relative.y*.004,-.14,1.15)
            if finished:runner.update_camera(0,true)
        if panel:ui.queue_redraw()
    elif event is InputEventMouseButton and event.pressed and event.button_index==MOUSE_BUTTON_LEFT:
        ui.hit(event.position)

