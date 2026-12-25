extends SceneTree
var lab
var f:=0
func _initialize():
    lab=load("res://Play.tscn").instantiate()
    lab.manual=true
    root.add_child.call_deferred(lab)
func capture(k):
    await RenderingServer.frame_post_draw
    var src=root.get_texture().get_image()
    src.save_png(OS.get_environment("W")+"/proofs/light"+str(k)+".png")
    print(k," ",src.get_pixel(int(src.get_width()*.26),int(src.get_height()*.75)))
func _physics_process(dt):
    if not lab.is_node_ready():return false
    f+=1
    lab.clean=true
    lab.advance(1./60.,Vector2.ZERO)
    lab.ui.queue_redraw()
    if f%4==0:
        var k=f/4-1
        if k>=5:return true
        lab.get_node("Sun").light_energy=[.16,.148,.14,.149,.154][k]
        lab.get_node("World").environment.ambient_light_energy=[.36,.32,.325,.30,.29][k]
        lab.get_node("Bounce").light_energy=.046
        capture(k)
    return false

