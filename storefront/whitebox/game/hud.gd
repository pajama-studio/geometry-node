extends Control

const INK := Color("ffffff")
const DARK := Color("fcfcfcfb")
const SLATE := Color("e8e8e8")
const PEARL := Color("202020")
const PALE := Color("555555")
const EMPHASIS := Color("272727")
const SECONDARY := Color("555555")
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
    var ink=EMPHASIS
    var best=float(lab.personal.get(lab.key_for(a),0))
    var ref="%.2f s" % best if best>0 else "—"
    if not lab.panel:
        if not lab.finished:
            var val=exp.choices[a]
            if lab.index==4:val="%.2f m/s"%r.jump_velocity
            if lab.index==3:val="%.2f m"%r.reach
            var head="%02d   %s     /     %s    %s" % [lab.index+1,exp.title,"AB"[a],val]
            var width=ceilf(bold.get_string_size(head, HORIZONTAL_ALIGNMENT_LEFT,-1,17).x)+36
            box(24,24,width,42,DARK,3)
            label(head,42,51,17,PEARL,true)
            hot.append([Rect2(24,24,width,42),KEY_Q])
            if lab.started:
                box(x-144,24,120,42,DARK,3)
                label(time_string(lab.elapsed)+" s",x-144,51,18,PEARL,true,HORIZONTAL_ALIGNMENT_CENTER,120)
            else:
                button("Tab   Controls",x-189,24,165,42,KEY_TAB,DARK,PEARL,16)
            var note=""
            if lab.banner_time>0:note=lab.banner
            elif r.blocked:note="Low ceiling. Move clear to stand."
            elif lab.replay_cursor>=0:
                note=("Sample run" if lab.sample_a else "Same input")+"   /   "+"AB"[a]+"     ·     R to stop"
            elif not lab.started:
                note="WASD   Move       Space   Jump       C   Duck       Q   A/B       R   Retry"
                if lab.index==0 or lab.index==6:note+="       P   A/B example"
            elif lab.ghost_on and lab.ref_label!="":note="Following best "+lab.ref_label
            if note!="":
                var wid=ceilf(plain.get_string_size(note,HORIZONTAL_ALIGNMENT_LEFT,-1,17).x+42)
                box(x*.5-wid/2,y-68,wid,42,DARK,3)
                label(note,x*.5-wid/2,y-41,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,wid)
            if lab.metrics:
                var mode="Crouch" if r.low else ("Air" if not r.grounded else "Ground")
                var spec=r.NAMES[r.actor_index]+"   %.3f m tall    Ø %.2f m    /    %.2f m/s    %s    /    Best %s"%[r.capsule.height,r.capsule.radius*2,r.speed,mode,ref]
                if lab.detail!="":spec+="    /    "+lab.detail
                var data_width=ceilf(plain.get_string_size(spec,HORIZONTAL_ALIGNMENT_LEFT,-1,17).x+42)
                var yy=y-68 if note=="" else y-118
                box(x*.5-data_width/2,yy,data_width,42,DARK,3)
                label(spec,x*.5-data_width/2,yy+27,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,data_width)
        else:
            # Leave the runner, landing and finish line in view after a trial.
            var target:="AB"[a]
            var heading:=target+"    "+str(exp.choices[a])
            if lab.index==4:heading=target+"    %.2f m/s"%r.jump_velocity
            if lab.index==3:heading=target+"    %.2f m"%r.reach
            heading+="     /     "+lab.trial_status+"     /     %.2f s"%lab.elapsed
            var hint:String=lab.outcome_note
            if hint=="":
                hint="Try the same input on the other version."
                if lab.path_name!="":hint=lab.path_name+"     ·     "+hint
            var width=maxf(562.,maxf(bold.get_string_size(heading,HORIZONTAL_ALIGNMENT_LEFT,-1,24).x,plain.get_string_size(hint,HORIZONTAL_ALIGNMENT_LEFT,-1,17).x)+52)
            box((x-width)/2,24,width,89,DARK,5)
            label(heading,0,60,24,PEARL,true,HORIZONTAL_ALIGNMENT_CENTER,x)
            label(hint,0,91,17,PALE,false,HORIZONTAL_ALIGNMENT_CENTER,x)
            if lab.banner_time>0:
                var bw=ceilf(plain.get_string_size(lab.banner,HORIZONTAL_ALIGNMENT_LEFT,-1,17).x+44)
                box((x-bw)/2,y-139,bw,42,DARK,4)
                label(lab.banner,0,y-112,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,x)
            elif lab.metrics:
                var record="Personal best     ·     "
                for j in [0,1]:
                    var key=lab.key_for(j)
                    var value="%.2f s"%lab.personal[key] if lab.personal.has(key) else "—"
                    record+="AB"[j]+"    "+value+"         "
                box((x-450.)/2,y-139,450,42,DARK,4)
                label(record,0,y-112,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,x)
            var available=not lab.saved_input.is_empty() and lab.saved_input.key==lab.key_for(0)
            var sx=x/2-251
            var sy=y-75
            box(sx-7,sy-7,516,60,DARK,5)
            button("R   Retry "+target,sx,sy,154,46,KEY_R,PEARL,INK)
            button("Q   Switch to "+"BA"[a],sx+162,sy,172,46,KEY_Q)
            if available:button("E   Replay "+"BA"[lab.saved_input.version],sx+342,sy,160,46,KEY_E)
            else:button("Tab   Controls",sx+342,sy,160,46,KEY_TAB)
    else:draw_panel(x,y)


func draw_panel(x,y):
    var r=lab.runner
    var exp=lab.EXP[lab.index]
    var xx=x/2-568
    var yy=y/2-355
    box(0,0,x,y,Color("22222288"))
    box(xx,yy,1136,710,DARK,5)
    label("FIRST PLAY    /    TEST LAB",xx+36,yy+44,16,SECONDARY,true)
    label(exp.question,xx+34,yy+91,24,PEARL,true)
    button("M   Data   "+("on" if lab.metrics else "off"),xx+698,yy+36,177,54,KEY_M)
    button("Tab    Resume",xx+892,yy+36,208,54,KEY_TAB,PEARL,INK)
    for j in range(7):
        button("%d   "%(j+1)+lab.EXP[j].title,xx+36+j*153,yy+122,146,52,KEY_1+j,EMPHASIS if j==lab.index else SLATE,INK if j==lab.index else PEARL,16)
    label("CONTROLLER",xx+36,yy+222,15,SECONDARY,true)
    var names=["Run speed","Jump velocity","Gravity","Camera reach"]
    var vals=["%.2f m/s"%r.run_speed,"%.2f m/s"%r.jump_velocity,"%.0f m/s²"%r.gravity,"%.2f m"%r.reach]
    for i in range(4):
        var top=yy+245+i*58
        label(names[i],xx+36,top+27,18)
        label(vals[i],xx+205,top+27,18,PEARL,true)
        button("−",xx+340,top,48,41,[i,-1],SLATE,PEARL,22)
        button("+",xx+399,top,48,41,[i,1],SLATE,PEARL,22)
    button("Z    Restore defaults",xx+36,yy+482,412,46,KEY_Z)
    label("COMPARE    /    "+exp.experiment.to_upper(),xx+514,yy+222,15,SECONDARY,true)
    for a in [0,1]:
        var k=lab.key_for(a)
        var tx="%.2f s"%lab.personal[k] if lab.personal.has(k) else "—"
        var value=exp.choices[a]
        if lab.index==3:value="%.2f m" % ([3.1,5.1][a]+.25*lab.zoom_adjust)
        if lab.index==4:value="%.2f m/s" % ([6.2,7.8][a]+.20*lab.jump_adjust)
        label("AB"[a]+"     "+value,xx+514,yy+270+39*a,20,[EMPHASIS,SECONDARY][a],true)
        var tries=lab.attempts.get(k,0)
        if a==lab.version:draw_circle(Vector2(xx+501,yy+263+39*a),4,PEARL)
        label("1 try" if tries==1 else "%d tries"%tries,xx+744,yy+270+39*a,17,PALE)
        label("Best    "+tx,xx+900,yy+270+a*39,18,PEARL,true)
    button("Q   Switch A/B",xx+514,yy+337,176,50,KEY_Q)
    button("T   "+r.NAMES[r.actor_index],xx+703,yy+337,172,50,KEY_T)
    button("B   Capsule",xx+888,yy+337,212,50,KEY_B,SECONDARY if r.hint_body.visible else SLATE,INK if r.hint_body.visible else PEARL)
    button("G   Ghost   "+("on" if lab.ghost_on else "off"),xx+514,yy+401,176,50,KEY_G)
    button( "V   Paint   "+("off" if lab.blind else "on"),xx+703,yy+401,172,50,KEY_V)
    button("K   Save CSV  (%d)" % lab.logbook.size(),xx+888,yy+401,212,50,KEY_K)
    label("E   Replay the last input in the other version.",xx+514,yy+488,17,PALE)
    label("P   Watch a sample run. Tuning starts a new test.",xx+514,yy+516,17,PALE)
    box(xx+36,yy+556,1064,1,SLATE)
    label("WASD   Move      Shift   Walk      Space   Jump      C   Duck      R   Retry      F   Reach      H   Hide HUD",xx+36,yy+597,18,PEARL,true)
    label("Right drag or arrows   Orbit       Home   Reset camera       Esc   Return       1 – 7   Change course",xx+36,yy+634,17,PALE)
    label(lab.banner if lab.banner_time>0 else lab.MAP_GUIDE[lab.index],xx+36,yy+676,16,SECONDARY)

