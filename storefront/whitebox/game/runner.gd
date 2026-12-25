extends CharacterBody3D

## CharacterBody3D with a feet pivot. All movement values are in metres and seconds.
const ACTORS = [
    preload("res://Assets/Runners/Pip.glb"),
    preload("res://Assets/Runners/Pace.glb"),
    preload("res://Assets/Runners/Rook.glb")
]
const NAMES = ["Pip", "Pace", "Rook"]
const HEIGHTS = [1.60, 1.80, 2.00]
const RADII = [0.255, 0.300, 0.360]
const LOW_HEIGHTS = [1.275, 1.435, 1.590]
const LOOPS = ["Ready", "Walk", "Run", "Sneak", "Crouch", "Fall"]
const REF_SPEED = {"Walk":1.90, "Run":5.25, "Sneak":1.15}

@export_enum("Pip", "Pace", "Rook") var actor_index := 1
@export_range(2,10,.05) var run_speed := 5.25
@export_range(3,12,.05) var jump_velocity := 7.3
@export_range(10,35,.5) var gravity := 21.0
@export_range(0,.4,.01) var assist := .235
@export_range(2,7,.05) var reach := 4.2
@export var acceleration := 31.0
@export var air_control := 13.0
@export var edge_grace := .085
@export var jump_buffer := .115

@onready var body: CollisionShape3D = $Body
@onready var camera: Camera3D = $Camera
@onready var look: Node3D = $Look
var avatar: Node3D
var anim: AnimationPlayer
var capsule: CapsuleShape3D
var radius_extra := 0.0
var yaw := 0.0
var pitch := .46
var low := false
var blocked := false
var grounded := false
var grace := 0.0
var queue_jump := 0.0
var jump_air := false
var landing := 0.0
var signal_time := 0.0
var speed := 0.0
var last_distance := 0.0
var last_takeoff := Vector3.ZERO
var last_landing := Vector3.ZERO
var jumps := 0
var jump_held := false
var hint_body: MeshInstance3D
var cam_height := 0.0
var cam_pitch := .46
var cam_length := 0.0
var floor_y := 0.0
var overrides: Dictionary = {}
var controls_locked := false
var external_tick := false

func _ready() -> void:
    capsule = body.shape as CapsuleShape3D
    hint_body = MeshInstance3D.new()
    hint_body.name = "CollisionEnvelope"
    hint_body.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
    hint_body.mesh = CapsuleMesh.new()
    var paint := StandardMaterial3D.new()
    paint.albedo_color = Color(.09, .09, .09, .28)
    paint.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
    paint.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
    hint_body.material_override = paint
    hint_body.visible = false
    add_child(hint_body)
    set_actor(actor_index)
    reset_at(global_position)

static func prepare_animation(node: Node3D) -> AnimationPlayer:
    var player: AnimationPlayer = node.find_children("*","AnimationPlayer",true,false)[0]
    for id in player.get_animation_list():
        var a := player.get_animation(id)
        a.loop_mode = Animation.LOOP_LINEAR if id in LOOPS else Animation.LOOP_NONE
    return player

func set_actor(i: int) -> void:
    actor_index = wrapi(i,0,3)
    if avatar:
        look.remove_child(avatar)
        avatar.queue_free()
    avatar = ACTORS[actor_index].instantiate() as Node3D
    look.add_child(avatar)
    anim = prepare_animation(avatar)
    set_height(false)
    anim.play("Ready",0.0)
    anim.advance(0)

func set_height(duck: bool) -> void:
    low = duck
    capsule.radius = RADII[actor_index]+radius_extra
    capsule.height = LOW_HEIGHTS[actor_index] if duck else HEIGHTS[actor_index]
    body.position.y = capsule.height/2
    hint_body.mesh.radius = capsule.radius
    hint_body.mesh.height = capsule.height
    hint_body.position = body.position

func reset_at(where: Vector3) -> void:
    global_position = where + Vector3.UP*.002
    velocity = Vector3.ZERO
    look.rotation.y = PI
    look.position.y = 0.0
    yaw=0.0
    pitch=.46
    jump_air=false
    jump_held=Input.is_physical_key_pressed(KEY_SPACE)
    grounded=false
    grace=0
    queue_jump=0
    landing=0
    signal_time=0
    speed=0
    jumps=0
    last_distance=0
    blocked=false
    set_height(false)
    cam_height=capsule.height*.68
    floor_y=position.y
    cam_length=reach
    anim.play("Ready",0.0)
    anim.seek(0,true)
    update_camera(0,true)
    reset_physics_interpolation()

func can_fit(height: float) -> bool:
    var query := PhysicsShapeQueryParameters3D.new()
    var test := CapsuleShape3D.new()
    test.radius = capsule.radius-.001
    test.height = height-.006
    query.collision_mask=1
    query.shape = test
    query.transform=Transform3D(Basis.IDENTITY,global_position+Vector3.UP*height*.5)
    return get_world_3d().direct_space_state.intersect_shape(query,1).is_empty()

func axes() -> Vector2:
    var dir := Vector2(
        int(Input.is_physical_key_pressed(KEY_D))-int(Input.is_physical_key_pressed(KEY_A)),
        int(Input.is_physical_key_pressed(KEY_S))-int(Input.is_physical_key_pressed(KEY_W)))
    if Input.is_physical_key_pressed(KEY_UP):dir.y-=1
    if Input.is_physical_key_pressed(KEY_DOWN):dir.y+=1
    return dir.limit_length(1.0)

func _physics_process(dt: float) -> void:
    if external_tick or controls_locked:
        return
    var arrows:=float(int(Input.is_physical_key_pressed(KEY_LEFT))-int(Input.is_physical_key_pressed(KEY_RIGHT)))
    yaw+=arrows*dt*2.85
    var jump:=Input.is_physical_key_pressed(KEY_SPACE)
    var crouch:=Input.is_physical_key_pressed(KEY_C) or Input.is_physical_key_pressed(KEY_CTRL)
    simulate(dt,axes(),jump and not jump_held,crouch,Input.is_physical_key_pressed(KEY_SHIFT))
    jump_held=jump

func try_signal() -> bool:
    if not grounded or low or speed>.15 or not can_fit(HEIGHTS[actor_index]*1.23):
        return false
    signal_time=2.4
    return true

func step(delta_xz: Vector3) -> void:
    # Read the next horizontal tread separately from slope traversal.
    var dir:=delta_xz.normalized()
    var ahead:=global_position+dir*(capsule.radius+.004)+delta_xz
    var space:=get_world_3d().direct_space_state
    var hit:=space.intersect_ray(PhysicsRayQueryParameters3D.create(ahead+Vector3.UP*.46,ahead+Vector3.DOWN*.02,1))
    if hit.is_empty() or hit.normal.y<.999:
        return
    var diff: float=hit.position.y-global_position.y
    if diff<.022:return
    if diff>assist+.0005:
        # Stop a rounded capsule from rolling up a riser above the selected limit.
        if diff<=.43:
            var face:=space.intersect_ray(PhysicsRayQueryParameters3D.create(global_position+Vector3.UP*.017,ahead+Vector3.UP*.017,1))
            if not face.is_empty():
                var slide:Vector3=velocity.slide(face.normal)
                velocity.x=slide.x
                velocity.z=slide.z
        return
    var up:=Vector3.UP*(diff+.002)
    if test_move(global_transform,up) or test_move(global_transform.translated(up),delta_xz):
        return
    global_position+=up
    look.position.y-=diff*.52

func simulate(dt:float,axis:Vector2,leap:bool,duck:bool,walk:bool) -> void:
    var was_grounded:=grounded
    var press:=axis.length_squared()>.00001
    var want_low:=duck and not jump_air
    blocked=false
    if low and not want_low and not can_fit(HEIGHTS[actor_index]):
        blocked=true
        want_low=true
    if want_low!=low:set_height(want_low)
    if grounded:
        grace=edge_grace
    else:
        grace=maxf(0,grace-dt)
    queue_jump=maxf(0,queue_jump-dt)
    if leap and not low:queue_jump=jump_buffer
    var dir:=Basis(Vector3.UP,yaw)*Vector3(axis.x,0,axis.y)
    var pace:=1.15 if low else (1.9 if walk else run_speed)
    var planar:=Vector3(velocity.x,0,velocity.z)
    planar=planar.move_toward(dir*pace,(acceleration if grounded else air_control)*dt)
    velocity.x=planar.x
    velocity.z=planar.z
    if press or leap or low:signal_time=0
    if queue_jump>0 and grace>0 and not low:
        last_takeoff=global_position
        velocity.y=jump_velocity
        jumps+=1
        grace=0
        queue_jump=0
        jump_air=true
        grounded=false
        landing=0
    elif not grounded:
        velocity.y=maxf(velocity.y-gravity*dt,-28.)
    else:
        velocity.y=-.55
        if planar.length_squared()>.015:step(planar*dt)
    var from:=global_position
    move_and_slide()
    grounded=is_on_floor()
    if grounded:
        if jump_air:
            last_landing=global_position
            last_distance=Vector2(last_landing.x-last_takeoff.x,last_landing.z-last_takeoff.z).length()
            landing=.14 if press else .30
            jump_air=false
        elif not was_grounded and from.y-global_position.y>.06:
            landing=.11
        velocity.y=0
    if is_on_ceiling() and velocity.y>0:velocity.y=0.
    var travel:=Vector2(position.x-from.x,position.z-from.z).length()
    speed=travel/dt
    look.position.y=move_toward(look.position.y,0.,dt*1.55)
    if dir.length_squared()>.01:
        look.rotation.y=lerp_angle(look.rotation.y,atan2(dir.x,dir.z),1-exp(-dt*22))
    signal_time=maxf(0,signal_time-dt)
    landing=maxf(0,landing-dt)
    var clip: StringName="Ready"
    var scale_time:=1.0
    if not grounded:
        clip="Jump" if jump_air and velocity.y>-jump_velocity else "Fall"
        if clip=="Jump":scale_time=.7*gravity/(2*jump_velocity)
    elif low:
        clip="Sneak" if speed>.15 else "Crouch"
    elif landing>.001:
        clip="Land"
        scale_time=1.5 if press else 1.0
    elif speed>.15:
        clip="Walk" if walk or speed<2.25 else "Run"
    elif signal_time>0:
        clip="Signal"
    if clip in REF_SPEED:
        scale_time=clampf(speed/(REF_SPEED[clip]*HEIGHTS[actor_index]/1.8),.26,2.25)
    if anim.current_animation!=clip:
        anim.play(clip,.057 if clip in ["Land","Jump","Crouch","Sneak"] else .102)
    anim.speed_scale=scale_time
    update_camera(dt,false)

func update_camera(dt:float,instant:bool) -> void:
    var k:=1.0 if instant else 1.0-exp(-dt*13)
    floor_y=lerpf(floor_y,global_position.y,k)
    cam_height=lerpf(cam_height,capsule.height*.68,k)
    var center:=Vector3(global_position.x,floor_y+cam_height,global_position.z)
    # Lower the eye line with a crouching runner so the lintel stays above the head.
    var tilt:=pitch
    if low:
        tilt=minf(pitch,asin(clampf(capsule.height*.257/(reach+.16),0.,1.)))
    cam_pitch=tilt if instant else lerpf(cam_pitch,tilt,1.0-exp(-dt*12.))
    var back:=Basis(Vector3.UP,yaw)*Vector3(0,sin(cam_pitch),cos(cam_pitch))
    var hit:=get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(center,center+back*(reach+.16),1))
    var limit:=reach
    if not hit.is_empty():
        limit=clampf(center.distance_to(hit.position)-.16,.16,reach)
    if instant or cam_length>limit:cam_length=limit
    else:cam_length=lerpf(cam_length,limit,k)
    camera.global_position=center+back*cam_length
    camera.look_at(center)
    look.visible=cam_length>.64

