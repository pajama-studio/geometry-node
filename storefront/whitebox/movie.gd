extends SceneTree
## Run the shipping controller at 60 physics steps per second. Capture every second draw.
var lab
var phase:="intro"
var tick:=0
var total:=0
var frames:=0
var idx:=0
var album=[]
var last=""
var verified={}
var counters={}
var layer
var card
var path:=[[0.,20.],[0.,38.2],[-1.72,40.94],[-1.72,45.45],[0.,47.6],[0.,58.85]]
var marks={}
var preview:=false
var done=false
var status:=true
var dt:=1./60.
var work:=""
var record:=""
var media:=""
class Caption:
    extends Control
    var phase:="intro"
    var font:Font
    var bold:FontVariation
    func _ready():
        font=ThemeDB.fallback_font
        bold=FontVariation.new()
        bold.base_font=font
        bold.variation_embolden=.8
    func title(s:String,y:float,px:int,weight:bool=false):
        draw_string(bold if weight else font,Vector2(0,y),s,HORIZONTAL_ALIGNMENT_CENTER,size.x,px,Color("222222"))
    func _draw():
        if phase=="intro" or phase=="outro":
            draw_rect(Rect2(Vector2.ZERO,size),Color("f5f5f5"))
            if phase=="intro":
                title("AI can make a game look finished.",size.y/2-30,46)
                title("Is it fun yet?",size.y/2+74,78,true)
            else:
                title("First Play",size.y/2-6,80,true)
                title("A whitebox kit for third-person level tests",size.y/2+65,35)
        if phase=="adjust" or phase=="startlap":
            var s="Take off closer to the edge." if phase=="adjust" else "A full route in one take."
            var width=font.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,23).x+44
            draw_rect(Rect2((size.x-width)/2,30,width,55),Color("fafafa"))
            title(s,66,23,true)
func _initialize():
    work=OS.get_environment("W")
    media=OS.get_environment("M")
    preview=OS.get_environment("STILLS")=="1"
    record=work+"/motion"
    DirAccess.make_dir_recursive_absolute(record)
    lab=load("res://Play.tscn").instantiate()
    lab.manual=true
    root.add_child.call_deferred(lab)
    layer=CanvasLayer.new()
    layer.layer=20
    root.add_child.call_deferred(layer)
    card=Caption.new()
    card.mouse_filter=Control.MOUSE_FILTER_IGNORE
    layer.add_child(card)
    card.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
    root.title="First Play   /   Playtest"
func next(tag):
    phase=tag
    tick=0
    marks[phase]=frames
func ensure(ok,why):
    if not ok:push_error(why)
    status=status and ok
func shoot(tag=""):
    if tag!="" and tag not in album:album.append(tag)
    var num=frames
    var movie=total%2==0
    if movie and phase!="extra":frames+=1
    if tag=="" and (not movie or preview):return
    capture_now.call_deferred(num,movie and phase!="extra",tag)
func capture_now(num:int,movie:bool,tag:String):
    RenderingServer.force_draw(false,dt)
    var src=root.get_texture().get_image()
    if movie and not preview:
        var file=record+"/%05d.png"%num
        ensure(src.save_png(file)==OK,"Cannot write frame")
    if tag!="":
        var dst=(work+"/proofs/Mode-" if preview else media+"/")+tag+".jpg"
        ensure(src.save_jpg(dst,.965)==OK,"Cannot write photograph")
        print("SHOT ",tag," ",src.get_size()," ",lab.runner.position)
func _physics_process(_d):
    if done or not lab.is_node_ready() or not card.is_node_ready():return false
    total+=1
    tick+=1
    var tag=""
    if total>3000:
        push_error("Capture stalled")
        quit(1)
        return false
    var p=lab.runner
    var distance=-p.position.z
    if lab.banner_time>0:lab.banner_time-=dt
    match phase:
        "intro":
            if tick<=6:lab.advance(dt,Vector2.ZERO)
            if tick==150:
                next("sample")
                lab.command(KEY_P)
        "sample":
            lab.replay_step(dt)
            if tick==128:tag="19-Sample-jump"
            if lab.finished:
                ensure(lab.logbook.back().result=="finish","Sample A should finish")
                next("a_end")
        "a_end":
            if tick==66:
                next("replay")
                lab.command(KEY_E)
        "replay":
            lab.replay_step(dt)
            if tick==128:tag="20-Same-input"
            if lab.finished:
                ensure(lab.logbook.back().result=="fall","Sample B should fall")
                next("b_end")
        "b_end":
            if tick==72:
                next("adjust")
                lab.command(KEY_R)
        "adjust","clear_b":
            if tick<5 and phase=="adjust":lab.advance(dt,Vector2.ZERO)
            else:lab.advance(dt,Vector2(0,-1),distance>10.28 and p.jumps==0)
            if tick==87 and phase=="adjust":next("clear_b")
            if lab.finished:
                ensure(lab.logbook.back().result=="finish" and lab.version==1,"Retimed jump should finish B")
                next("b_clear")
        "b_clear":
            if tick==49:
                lab.set_stage(6,1)
                lab.runner.reset_at(lab.start_spawn)
                lab.clean=true
                next("startlap")
        "startlap","lap":
            if tick<5 and phase=="startlap":lab.advance(dt,Vector2.ZERO)
            else:
                var aim=path[idx]
                var off:=Vector2(aim[0]-p.position.x,-aim[1]-p.position.z)
                if off.length()<.30 and idx+1<path.size():idx+=1
                lab.advance(dt,off.normalized(),distance>9.73 and p.jumps==0,distance>47.6 and distance<50.)
            if phase=="startlap" and tick==88:next("lap")
            for point in [[6.,"18-Playtest"],[10.9,"21-Air"],[23.4,"22-Stairs"],[34.5,"23-Downhill"],[40.4,"24-Cover"],[47.97,"25-Duck"],[49.8,"26-Clearance"]]:
                if distance>point[0] and point[1] not in album:tag=point[1]
            if lab.finished:
                ensure(lab.logbook.back().result=="finish" and lab.index==6 and lab.version==1,"Lap failed")
                next("lap_end")
        "lap_end":
            if tick==7:lab.clean=false
            if tick==50:next("outro")
        "outro":
            if tick==135:
                next("extra")
                lab.command(KEY_7)
        "extra":
            if tick==5:tag="27-Start"
            if tick==7:
                lab.command(KEY_TAB)
                tag="28-Test-lab"
            if tick==9:
                lab.command(KEY_3)
                lab.command(KEY_M)
                lab.command(KEY_B)
            if tick>=10 and tick<=122:lab.advance(dt,Vector2(0,-1),false,distance>5.4)
            if tick==104:tag="29-Capsule"
            if tick==124:
                lab.command(KEY_M)
                lab.command(KEY_B)
                lab.command(KEY_4)
            if tick==130:
                lab.runner.yaw=.19
                lab.advance(dt,Vector2.ZERO)
                tag="30-Corners"
            if tick==136:
                done=true
                print("END ",lab.logbook," ",marks," ",album," ",status)
                var file=FileAccess.open(work+("/movie-proof.json" if preview else "/movie.json"),FileAccess.WRITE)
                file.store_string(JSON.stringify({"pass":status,"runs":lab.logbook,"marks":marks,"frames":frames,"shots":album},"  "))
                file.close()
                quit(0 if status else 1)
                return false
    card.phase=phase
    card.queue_redraw()
    lab.ui.queue_redraw()
    if phase!="extra" or tag!="":shoot(tag)
    return false
