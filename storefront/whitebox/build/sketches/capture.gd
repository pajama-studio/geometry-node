extends SceneTree
var lab
var driver
var mode=""
var tick:=0
var stage:=0
var saved:=[]
func _initialize():
    lab=load("res://Play.tscn").instantiate()
    lab.manual=true
    root.add_child.call_deferred(lab)
    mode=OS.get_environment("CAPTURE")
    root.title="First Play | Preview"
func photo(tag:String):
    if tag in saved:return
    saved.append(tag)
    lab.ui.queue_redraw()
    await RenderingServer.frame_post_draw
    var src=root.get_texture().get_image()
    var dst=OS.get_environment("W")+"/proofs/Play-"+tag+".png"
    print(tag," ",src.get_size()," ",lab.runner.position," ",lab.runner.anim.current_animation)
    src.save_png(dst)
func _physics_process(_dt):
    if not lab.is_node_ready():return false
    var dt:=1./60.
    tick+=1
    if tick==1:lab.command(KEY_1)
    if tick<8:
        lab.advance(dt,Vector2.ZERO)
        return false
    if tick==8:photo("start")
    if tick==12:
        lab.command(KEY_TAB)
        photo("lab")
    if tick==15:lab.command(KEY_TAB)
    if tick>=18:
        var pos=lab.runner.position
        lab.advance(dt,Vector2(0,-1),pos.z< -9.93 and lab.runner.jumps==0)
    if tick==92:photo("approach")
    if tick==137:photo("leap")
    if tick==192:photo("landing")
    if lab.finished:photo("finish")
    if tick==360:
        print("Results ",lab.logbook)
    if tick>365:return true
    lab.ui.queue_redraw()
    return false
