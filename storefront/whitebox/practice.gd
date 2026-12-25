extends SceneTree
## Scripted gameplay checks against a freshly imported copy of the shipping Godot project.
var lab
var r
var tick:=0
var cases: Array=[]
var current:Dictionary={}
var results: Array=[]
var highest:=0.
var lowest:=0.
var farthest:=0.
var shortest_camera:=50.
var crouch_lock:=false
var overshot:=0.
var failed:=0
var full:=false
var path=[]
var idx=0
var fired=false
var floor_check=0
var max_pre=0.
func _initialize():
    lab=load("res://Play.tscn").instantiate()
    lab.manual=true
    root.add_child.call_deferred(lab)
    full=OS.get_environment("FULL")=="1"
    for act in ([1,0,2] if full else [1]):
        for v in [0,1]:
            register(6,v,act,0.,1.55,"lap",true)
            register(6,v,act,0.,1.55,"bridge",true)
            register(6,v,act,0.,1.55,"tall",act<(2-v))
            register(0,v,act,0.,1.55,"quick",true)
            register(0,v,act,0.,1.55,"via",true)
            register(0,v,act,0.,1.55,"miss",true)
            for n in range(4):
                register(1,v,act,-6+n*4,1.5,"stair",n<2 or v==1)
            var standing= [1.60,1.80,2.0][act]
            var ducking= [1.275,1.435,1.59][act]
            var diameter= [.51,.60,.72][act]+.10*v
            for i in range(5):
                var x:float=-8+4*i
                var h:float=[1.30,1.45,1.65,1.85,2.1][i]
                register(2,v,act,x,5.5,"stand",standing<h)
                register(2,v,act,x,5.5,"duck",ducking<h)
                register(2,v,act,x,12.5,"door",diameter<[.55,.65,.75,.90,1.20][i])
            register(2,v,act,-4. if act==0 else 0.,18.,"lock",true)
            if act==0:register(2,v,act,0.,18.,"upright",true)
            register(2,v,act,0.,1.55,"profile",true)
            register(3,v,act,0.,1.6,"turn",true)
            register(3,v,act,1.6,4.1,"wall",true)
            register(3,v,act,0.,1.6,"window",true)
            register(5,v,act,0.,1.55,"bench",v==0)
            register(5,v,act,0.,1.55,"bend",true)
            for i in range(6):
                var ok=1.5+i*.5<=(3.0 if v==0 else 4.0)
                register(4,v,act,-10+i*4,3.98,"range",ok)
            register(4,v,act,6.,3.98,"rim",v==1 or act!=0)
        register(0,0,act,0.,1.55,"buffer",true)
        register(0,1,act,0.,1.55,"late",true)
func register(c,v,a,x,y,kind,expect):
    cases.append({"map":c,"version":v,"avatar":a,"x":float(x),"y":float(y),"test":kind,"expected":expect})
func setup():
    current=cases.pop_front()
    lab.set_stage(current.map,current.version)
    if r.actor_index!=current.avatar:lab.rebuild_actor(current.avatar)
    lab.restart()
    r.reset_at(Vector3(current.x,0,-current.y))
    tick=0;highest=0;lowest=0;farthest=0;shortest_camera=50.;crouch_lock=false;fired=false
    overshot=lab.defeats
    path=[]
    idx=0
    floor_check=0;max_pre=0.
    match current.test:
        "lap","tall":path=[[0,20],[0,38.2],[-1.72,40.94],[-1.72,45.45],[0,47.6],[0,58.85]]
        "bridge":path=[[-3.65,1.55],[-3.65,17.7],[0,19.75],[0,38.2],[3.4,41.55],[3.4,45.45],[0,47.81],[0,58.85]]
        "bend":path=[[0,5.3],[1.49,8.15],[1.49,9.88],[0,12.7],[0,22.7]]
        "via":path=[[-4.85,1.62],[-5,5],[-5,19.55],[0,20.05],[0,28.9]]
        "turn":path=[[3.17,5.83],[3.35,9.3],[2.04,12.9],[3.42,14.55],[3.31,17.73],[1.4,18.16],[1.4,20.28],[3.27,21.8],[3.23,24.36],[1.37,25.25],[.3,30.9]]
        "profile":path=[[0,6.],[0,10.],[4,12.],[4,17.],[4,24.9],[.6,27.2],[0,28.7]]
func _physics_process(delta:float) -> bool:
    if not lab.is_node_ready():return false
    if current.is_empty():
        if cases.is_empty():
            var f=FileAccess.open(OS.get_environment("W")+"/trials.json",FileAccess.WRITE)
            f.store_string(JSON.stringify({"trials":results,"failed":failed,"version":Engine.get_version_info().string},"  "))
            f.close()
            print("PLAYTESTS ",results.size()," FAILED ",failed)
            quit(0 if failed==0 else 1)
            return false
        r=lab.runner
        setup()
        return false
    tick+=1
    if tick<=5:
        lab.advance(1./60.,Vector2.ZERO)
        return false
    var kind:String=current.test
    var d:float=-r.global_position.z
    var dir:=Vector2(0,-1)
    var jump:=false
    var low:=kind=="duck" or (kind in ["lock","upright"] and d<21) or (kind=="profile" and d>5.2 and d<9.5)
    if kind in ["lap","bridge"] and d>47.6 and d<50.0:low=true
    if kind in ["lap","tall"] and d>9.73 and not fired:
        jump=true
        fired=true
    if kind in ["quick","buffer","late"] and not fired:
        var mark=10.5- (.24 if kind=="quick" else (-.22 if kind=="late" else .44))
        if d>mark:
            jump=true
            fired=true
    if kind in ["range","rim"] and not fired and d>14.-(1.5+(current.x+10.)*.125)-(.07 if kind=="rim" else .18):
        jump=true
        fired=true
    if not path.is_empty() and idx<path.size():
        var point=path[idx]
        var off:=Vector2(point[0]-r.position.x,-point[1]-r.position.z)
        if off.length()<.3:idx+=1
        dir=off.normalized()
    if kind in ["wall","window"]:
        if d>6.3:
            dir=Vector2.ZERO
            r.yaw=PI
    lab.advance(1./60.,dir,jump,low,false)
    farthest=maxf(farthest,-r.position.z)
    lowest=minf(lowest,r.position.y)
    highest=maxf(highest,r.position.y)
    shortest_camera=minf(shortest_camera,r.cam_length)
    if r.blocked:crouch_lock=true
    var outcome=false
    var stop=tick>=(1140 if current.map==6 else 540)
    var fell=lab.defeats>overshot
    if kind in ["lap","bridge","tall","quick","via","late","buffer","turn","profile","bench","bend"]:
        outcome=lab.finished
        if current.map==6:
            outcome=outcome and highest>=1.49 and farthest>=58 and lab.logbook.back().route==("Beam" if kind=="bridge" else "Jump")
            if kind=="tall" and not current.expected and stop and not (48.2<farthest and farthest<49.1):outcome=true
        stop=stop or lab.finished or fell
    elif kind=="stair":
        outcome=farthest>23.5
        stop=outcome or tick>350 or fell
    elif kind=="miss":
        outcome=fell and not lab.started and r.position.distance_to(lab.start_spawn)<.1
        stop=outcome or tick>240
    elif kind in ["stand","duck","door"]:
        outcome=farthest>current.y+3.5
        stop=outcome or tick>245
    elif kind in ["lock","upright"]:
        outcome=farthest>25.4 and crouch_lock==(kind=="lock") and not r.low
        stop=outcome or tick>450
    elif kind in ["range","rim"]:
        outcome=farthest>15.3 and not fell and r.grounded
        stop=outcome or fell or tick>250
    elif kind in ["wall","window"]:
        outcome=(shortest_camera<1.0 if kind=="wall" else shortest_camera>2.0) and farthest<=6.57
        stop=tick>150 or fell
    if stop:
        var good=outcome==current.expected
        var result=current.duplicate()
        result.merge({"pass":good,"observed":outcome,"high":snappedf(highest,.001),"low":snappedf(lowest,.001),"progress":snappedf(farthest,.01),"seconds":snappedf(lab.elapsed,.001),"camera":snappedf(shortest_camera,.01),"lock":crouch_lock,"distance":snappedf(r.last_distance,.01),"x_end":snappedf(r.position.x,.01),"index":idx})
        results.append(result)
        if not good:
            failed+=1
            print("FAIL ",kind," v",current.version," actor ",current.avatar," x",current.x," expect ",current.expected," got ",outcome," pos ",r.position," peak ",highest," d ",farthest," waypoint ",idx," shortest ",shortest_camera, " locked ",crouch_lock)
        current={}
    return false
