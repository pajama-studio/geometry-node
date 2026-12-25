# SPDX-License-Identifier: MIT
# Copyright 2026 Pajama Miniatures
# Use copies with the humanoid BoneMap applied. This scene does not edit imported assets.
extends Node3D

@export var runner: PackedScene
@export var motion: PackedScene
@export var first_take := ""
@export_range(0.1,2.0,0.05) var playback_speed := 1.0
@export_range(-0.25,0.25,0.005) var vertical_offset_m := 0.0

var player: AnimationPlayer
var skeleton: Skeleton3D
var collection: AnimationLibrary
var takes: Array[StringName] = []
var selected := 0
var paused := false
var time := 0.0
var orbit := 0.48
var hips: int
var issue := ""
var body: Node3D
var frame_enabled := true

func warn_user(reason: String) -> void:
    issue = reason
    frame_enabled = false
    $Hint.text = reason
    $Hint.visible = true
    push_warning(reason)

func _ready() -> void:
    $Hint.visible = false
    $Camera.look_at(Vector3(0,1,0))
    if not runner or not motion:
        warn_user("Assign a mapped runner GLB and motion scene on TakeCheck. See Guide / Rigs.")
        return
    body = runner.instantiate() as Node3D
    if not body:
        warn_user("Choose a 3D runner scene.")
        return
    add_child(body)
    body.position.y+=vertical_offset_m
    var players := body.find_children("*","AnimationPlayer",true,false)
    var rigs := body.find_children("*","Skeleton3D",true,false)
    if players.size()!=1 or rigs.size()!=1:
        warn_user("Choose the motion GLB of one runner with one skeleton and one animation player.")
        return
    skeleton = rigs[0]
    player = players[0]
    hips = skeleton.find_bone("Hips")
    if hips<0 or not skeleton.unique_name_in_owner or skeleton.name!="GeneralSkeleton":
        warn_user("Use the humanoid BoneMap and enable bone renaming on the runner copy.")
        return
    var donor := motion.instantiate()
    var sources := donor.find_children("*","AnimationPlayer",true,false)
    if sources.size()!=1 or not sources[0].has_animation_library(""):
        donor.free()
        warn_user("Choose a motion imported as a 3D scene with one animation player.")
        return
    var original: AnimationLibrary = sources[0].get_animation_library("")
    donor.free()
    collection=AnimationLibrary.new()
    for key in original.get_animation_list():
        if key=="RESET" or original.get_animation(key).length<=0:continue
        var clip=original.get_animation(key).duplicate() as Animation
        # FBX can carry a constant axis conversion on its armature object.
        # Each target already has its own object transform. Keep the bone channels.
        for i in range(clip.get_track_count()-1,-1,-1):
            if clip.track_get_path(i).get_subname_count()==0 and clip.track_get_key_count(i)<=1 and clip.track_get_type(i) in [Animation.TYPE_POSITION_3D,Animation.TYPE_ROTATION_3D,Animation.TYPE_SCALE_3D]:
                clip.remove_track(i)
        collection.add_animation(key,clip)
        takes.append(key)
    if takes.is_empty():
        warn_user("The selected motion scene has no playable takes.")
        return
    if first_take!="":
        selected=takes.find(StringName(first_take))
        if selected<0:
            warn_user("Take not found. Leave First Take empty to start at the first clip.")
            return
    if player.has_animation_library("test") or player.add_animation_library("test",collection)!=OK:
        warn_user("Use a fresh runner copy without a test library.")
        return
    player.callback_mode_process=AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL
    choose(selected)

func choose(index:int) -> void:
    selected=wrapi(index,0,takes.size())
    var clip=collection.get_animation(takes[selected])
    var base=player.get_node(player.root_node)
    var joints={}
    for t in range(clip.get_track_count()):
        if clip.track_get_type(t) not in [Animation.TYPE_POSITION_3D,Animation.TYPE_ROTATION_3D,Animation.TYPE_SCALE_3D]:
            warn_user("Choose a bone-only motion clip.")
            return
        var p: NodePath=clip.track_get_path(t)
        if p.get_subname_count()!=1 or base.get_node_or_null(NodePath(p.get_concatenated_names()))!=skeleton:
            warn_user("Map both skeletons to GeneralSkeleton and reimport the copies.")
            return
        var joint=p.get_subname(0)
        if skeleton.find_bone(joint)<0:
            warn_user("The runner has no matching joint for "+String(joint)+". Check the source map.")
            return
        joints[joint]=true
    if not joints.has("Hips"):
        warn_user("The test expects a humanoid take with a Hips track.")
        return
    player.stop()
    skeleton.reset_bone_poses()
    player.play("test/"+String(takes[selected]),0)
    get_window().title="Take Check    /    "+String(takes[selected])+"    /    "+str(selected+1)+" of "+str(takes.size())
    sample(0.0)
    update_view()

func sample(seconds:float) -> void:
    var duration:=collection.get_animation(takes[selected]).length
    time=clampf(seconds,0.,duration)
    player.seek(time,true)
    player.advance(0.)

func update_view() -> void:
    var anchor:Vector3=skeleton.global_transform*skeleton.get_bone_global_pose(hips).origin
    var focus:=Vector3(anchor.x,1.,anchor.z)
    $Camera.global_position=focus+Vector3(sin(orbit)*4.,.42,cos(orbit)*4.)
    $Camera.look_at(focus)
    $Floor.global_position=Vector3(focus.x,0.,focus.z)

func _process(dt:float) -> void:
    if not frame_enabled or not player:return
    if not paused:
        var length:=collection.get_animation(takes[selected]).length
        sample(fposmod(time+dt*playback_speed,length))
    orbit+=(float(Input.is_physical_key_pressed(KEY_D))-float(Input.is_physical_key_pressed(KEY_A)))*dt*1.9
    update_view()

func _unhandled_input(event:InputEvent) -> void:
    if not frame_enabled or not player:return
    if event is InputEventKey and event.pressed and not event.echo:
        match event.physical_keycode if event.physical_keycode else event.keycode:
            KEY_N: choose(selected+1)
            KEY_HOME: sample(0.)
            KEY_SPACE: paused=not paused
            KEY_LEFT: paused=true;sample(time-1./30.)
            KEY_RIGHT: paused=true;sample(time+1./30.)
    elif event is InputEventMouseMotion and event.button_mask & MOUSE_BUTTON_MASK_RIGHT:
        orbit+=event.relative.x*.008
