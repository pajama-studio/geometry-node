extends Control

const INK:= Color("132733")
const DARK:= Color("0e202cef")
const SLATE:= Color("294451")
const PEARL:= Color("f6f5ec")
const PALE:= Color("bdd1d5")
const ORANGE:= Color("ff803e")
const TEAL:= Color("67e5df")
const GOLD:= Color("fad766")
var lab
var hot:Array=[]
var plain:Font
var bold:FontVariation

func _ready():
    plain=ThemeDB.fallback_font
    bold=FontVariation.new()
    bold.base_font=plain
    bold.variation_embolden=.75

func box(x,y,w,h,colour,r=0):
    if r==0:
        draw_rect(Rect2(x,y,w,h),colour)
        return
    var style:=StyleBoxFlat.new()
    style.bg_color=colour
    style.set_corner_radius_all(r)
    style.anti_aliasing=true
    draw_style_box(style,Rect2(x,y,w,h))

func label(text,x,y,px=18,col=PEARL,weight=false,alignment=HORIZONTAL_ALIGNMENT_LEFT,w=-1):
    draw_string(bold if weight else plain,Vector2(round(x),round(y)),str(text),alignment,w,px,col)

func button(s,x,y,w,h,cmd,tint=SLATE,fg=PEARL,px=17):
    var rect:=Rect2(x,y,w,h)
    box(x,y,w,h,tint.lightened(.09) if rect.has_point(get_local_mouse_position()) else tint,5)
    label(s,x,y+h*.5+px*.36,px,fg,true,HORIZONTAL_ALIGNMENT_CENTER,w)
    hot.append([rect,cmd])

func hit(loc):
    for item in hot:
        if item[0].has_point(loc):
            if item[1] is Array:lab.tune(item[1][0],item[1][1])
            else:lab.command(item[1])
            return

func time_string(value):
    return "%05.2f" % value

func _draw():
    hot.clear()
    if not lab or not lab.runner or lab.clean:return
    var x:=size.x
    var y:=size.y
    var r=lab.runner
    var exp=lab.EXP[lab.index]
    var a=lab.version
    var actor=[TEAL,ORANGE,GOLD][r.actor_index]
    var ink=ORANGE if a==0 else TEAL
    var best=float(lab.personal.get(lab.key_for(a),0))
    var ref="%.2f s" % best if best>0 else "—"
    if not lab.panel:
        box(28,26,316,102,DARK,10)
        box(46,44,57,65,ink,6)
        label("%02d"%(lab.index+1),46,87,29,INK,true,HORIZONTAL_ALIGNMENT_CENTER,57)
        label("FIRST PLAY    /    "+["A","B"][a],120,63,14,ink,true)
        label(exp.title,119,98,25,PEARL,true)
        box(x-311,26,283,102,DARK,10)
        label("TIME",x-290,54,14,PALE,true)
        label(time_string(lab.elapsed),x-291,99,38,PEARL,true)
        label("BEST   "+["A","B"][a],x-145,54,14,PALE,true)
        label(ref,x-145,93,21,PEARL,true)
        if not lab.finished:
            if not lab.started:
                box(x*.5-332,28,664,92,PEARL,9)
                label(exp.question,x*.5-321,65,23,INK,true,HORIZONTAL_ALIGNMENT_CENTER,642)
                label(lab.MAP_GUIDE[lab.index],x*.5-323,96,16,SLATE,false,HORIZONTAL_ALIGNMENT_CENTER,646)
            box(28,y-144,348,116,DARK,9)
            box(47,y-122,6,71,actor,2)
            label(r.NAMES[r.actor_index]+"  /  %.2f m"%r.capsule.height,68,y-96,22,PEARL,true)
            label("%.2f m/s    ·    Ø %.2f m    ·    "%[r.speed,r.capsule.radius*2]+("Crouch" if r.low else ("Air" if not r.grounded else "Ground")),68,y-62,16,PALE)
            box(x-344,y-144,316,116,DARK,9)
            label(exp.experiment.to_upper(),x-320,y-109,14,ink,true)
            var val=exp.choices[a]
            if lab.index==4:val="%.2f m/s"%r.jump_velocity
            if lab.index==3:val="%.2f m"%r.reach
            label(val,x-320,y-66,28,PEARL,true)
            button("Q   A/B",x-142,y-113,94,56,KEY_Q,ink,INK)
            var caption="WASD   Move       Space   Jump       C   Crouch       R   Reset       Tab   Lab"
            box(x*.5-330,y-88,660,60,DARK,8)
            label(caption,x*.5-330,y-51,17,PEARL,true,HORIZONTAL_ALIGNMENT_CENTER,660)
            hot.append([Rect2(x*.5+211,y-88,119,60),KEY_TAB])
            var note=""
            if lab.replay_cursor>=0:note="Same input   /   "+"AB"[a]+"     ·     R to stop"
            elif r.blocked:note="Low ceiling    /    Move clear to stand"
            elif lab.banner_time>0:note=lab.banner
            elif lab.detail!="":note=lab.detail
            elif not lab.started and lab.index==0:note="P   Watch a sample run"
            elif lab.ghost_on and lab.ref_label!="":note="Chasing best "+lab.ref_label
            if note!="":
                var wid=maxf(160,plain.get_string_size(note,HORIZONTAL_ALIGNMENT_LEFT,-1,17).x+46)
                box(x*.5-wid/2,y-149,wid,44,DARK,6)
                label(note,x*.5-wid/2,y-120,17,TEAL,true,HORIZONTAL_ALIGNMENT_CENTER,wid)
        else:
            var sx=x/2-321
            var sy=y*.5-140
            box(sx,sy,642,278,DARK,14)
            label(lab.trial_status.to_upper()+"    /    "+lab.path_name.to_upper(),sx+32,sy+43,15,TEAL,true)
            label("%.2f s" % lab.elapsed,sx+29,sy+114,55,PEARL,true)
            for j in [0,1]:
                var k=lab.key_for(j)
                var txt="%.2f s"%lab.personal[k] if lab.personal.has(k) else "—"
                label("AB"[j]+"    "+txt,sx+353,sy+69+j*38,22,[ORANGE,TEAL][j],true)
            label(lab.outcome_note if lab.outcome_note!="" else "Did that feel earned? Run the same input on the other version.",sx+32,sy+157,18,PALE)
            button("R   Retry",sx+32,sy+190,157,55,KEY_R)
            button("Q   Switch to "+"BA"[a],sx+201,sy+190,211,55,KEY_Q,ink,INK)
            button("E   Replay "+"BA"[lab.saved_input.get("version",a)],sx+424,sy+190,185,55,KEY_E)
    else:draw_panel(x,y)


func draw_panel(x,y):
    var r=lab.runner
    var exp=lab.EXP[lab.index]
    var xx=x/2-568
    var yy=y/2-355
    box(0,0,x,y,Color("0e202c96"))
    box(xx,yy,1136,710,DARK,15)
    label("FIRST PLAY    /    TEST LAB",xx+36,yy+44,16,TEAL,true)
    label("Change one thing. Run it again.",xx+34,yy+91,34,PEARL,true)
    button("Tab    Resume",xx+892,yy+36,208,54,KEY_TAB,PEARL,INK)
    for j in range(6):
        button("%d   "%(j+1)+lab.EXP[j].title,xx+36+j*179,yy+122,168,52,KEY_1+j,ORANGE if j==lab.index else SLATE,INK if j==lab.index else PEARL)
    label("CONTROLLER",xx+36,yy+222,15,TEAL,true)
    var names=["Run speed","Jump velocity","Gravity","Camera reach"]
    var vals=["%.2f m/s"%r.run_speed,"%.2f m/s"%r.jump_velocity,"%.0f m/s²"%r.gravity,"%.2f m"%r.reach]
    for i in range(4):
        var top=yy+245+i*58
        label(names[i],xx+36,top+27,18)
        label(vals[i],xx+205,top+27,18,PEARL,true)
        button("−",xx+340,top,48,41,[i,-1],SLATE,PEARL,22)
        button("+",xx+399,top,48,41,[i,1],SLATE,PEARL,22)
    button("Z    Restore defaults",xx+36,yy+482,412,46,KEY_Z)
    label("COMPARE    /    "+exp.experiment.to_upper(),xx+514,yy+222,15,TEAL,true)
    for a in [0,1]:
        var k=lab.key_for(a)
        var tx="%.2f s"%lab.personal[k] if lab.personal.has(k) else "—"
        var value=exp.choices[a]
        if lab.index==3:value="%.2f m" % ([3.1,5.1][a]+.25*lab.zoom_adjust)
        if lab.index==4:value="%.2f m/s" % ([6.2,7.8][a]+.20*lab.jump_adjust)
        label("AB"[a]+"     "+value,xx+514,yy+270+39*a,20,[ORANGE,TEAL][a],true)
        label("%d tries"%lab.attempts.get(k,0),xx+744,yy+270+39*a,17,PALE)
        label("Best    "+tx,xx+900,yy+270+a*39,18,PEARL,true)
    button("Q   Switch A/B",xx+514,yy+337,176,50,KEY_Q)
    button("T   "+r.NAMES[r.actor_index],xx+703,yy+337,172,50,KEY_T)
    button("B   Capsule",xx+888,yy+337,212,50,KEY_B,TEAL if r.hint_body.visible else SLATE,INK if r.hint_body.visible else PEARL)
    button("G   Ghost   "+("on" if lab.ghost_on else "off"),xx+514,yy+401,176,50,KEY_G)
    button("V   Arrows   "+("off" if lab.blind else "on"),xx+703,yy+401,172,50,KEY_V)
    button("K   Save CSV  (%d)" % lab.logbook.size(),xx+888,yy+401,212,50,KEY_K)
    label("E   Replay the last input in the other version.",xx+514,yy+488,17,PALE)
    label("P   Watch a sample run. Tuning starts a new test.",xx+514,yy+516,17,PALE)
    box(xx+36,yy+556,1064,1,SLATE)
    label("WASD   Move      Shift   Walk      Space   Jump      C   Duck      R   Retry      F   Reach      H   Hide HUD",xx+36,yy+597,18,PEARL,true)
    label("Right drag or arrows   Orbit       Home   Reset camera       Esc   Return       1 – 6   Change course",xx+36,yy+634,17,PALE)
    label(lab.banner if lab.banner_time>0 else "No network or tracking. K saves this session in the Godot user data folder.",xx+36,yy+676,16,TEAL)

