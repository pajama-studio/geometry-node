from pathlib import Path
p=Path('game/hud.gd');s=p.read_text()
s=s[:s.index('const INK')]+"""const INK := Color("ffffff")
const DARK := Color("fcfcfcfb")
const SLATE := Color("e8e8e8")
const PEARL := Color("202020")
const PALE := Color("555555")
const EMPHASIS := Color("272727")
const SECONDARY := Color("555555")
"""+s[s.index('var lab'):]
s=s.replace('var actor=[TEAL,ORANGE,GOLD][r.actor_index]','var ink=EMPHASIS').replace('    var ink=ORANGE if a==0 else TEAL\n','')
s=s[:s.index('        box(28,26,316,102')]+"""        if not lab.finished:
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
                if lab.index==0:note+="       P   Watch a run"
            elif lab.ghost_on and lab.ref_label!="":note="Following best "+lab.ref_label
            if note!="":
                var wid=ceilf(plain.get_string_size(note,HORIZONTAL_ALIGNMENT_LEFT,-1,17).x+42)
                box(x*.5-wid/2,y-68,wid,42,DARK,3)
                label(note,x*.5-wid/2,y-41,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,wid)
            if lab.metrics:
                var mode="Crouch" if r.low else ("Air" if not r.grounded else "Ground")
                var spec=r.NAMES[r.actor_index]+"   %.3f m tall    Ø %.2f m    /    %.2f m/s    %s    /    Best %s"%[r.capsule.height,r.capsule.radius*2,r.speed,mode,ref]
                if lab.detail!="":spec+="    /    "+lab.detail
                var wid=ceilf(plain.get_string_size(spec,HORIZONTAL_ALIGNMENT_LEFT,-1,17).x+42)
                var yy=y-68 if note=="" else y-118
                box(x*.5-wid/2,yy,wid,42,DARK,3)
                label(spec,x*.5-wid/2,yy+27,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,wid)
"""+s[s.index('        else:\n            var sx=x/2'):]
s=s.replace('ORANGE','EMPHASIS').replace('TEAL','SECONDARY').replace('Color("0e202c96")','Color("22222288")')
s=s.replace('button("Tab    Resume",xx+892','button("M   Data   "+("on" if lab.metrics else "off"),xx+698,yy+36,177,54,KEY_M)\n    button("Tab    Resume",xx+892')
s=s.replace('label("Change one thing. Run it again.",xx+34,yy+91,34,PEARL,true)','label(exp.question,xx+34,yy+91,24,PEARL,true)')
s=s.replace('lab.banner if lab.banner_time>0 else "No network or tracking. K saves this session in the Godot user data folder."','lab.banner if lab.banner_time>0 else lab.MAP_GUIDE[lab.index]')
s=s.replace('"V   Arrows   "',' "V   Paint   "')
s=s.replace('KEY_B,SECONDARY if r.hint_body.visible else SLATE,INK if r.hint_body.visible else PEARL','KEY_B,SECONDARY if r.hint_body.visible else SLATE,INK if r.hint_body.visible else PEARL')
s=s.replace('KEY_1+j,EMPHASIS if j==lab.index else SLATE,INK if j==lab.index else PEARL','KEY_1+j,EMPHASIS if j==lab.index else SLATE,INK if j==lab.index else PEARL')
s=s.replace('642,278,DARK,14','642,278,DARK,5').replace('1136,710,DARK,15','1136,710,DARK,5')
s=s.replace('var wid=ceilf(plain.get_string_size(spec','var data_width=ceilf(plain.get_string_size(spec').replace('x*.5-wid/2,yy,wid','x*.5-data_width/2,yy,data_width').replace('x*.5-wid/2,yy+27,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,wid','x*.5-data_width/2,yy+27,17,PEARL,false,HORIZONTAL_ALIGNMENT_CENTER,data_width')
p.write_text(s)
p=Path('game/play.gd');s=p.read_text().replace('Jump the orange gap or take the blue ramp on the left.', 'Jump straight across or take the ramp on the left.').replace('Start your jump at the orange edge.', 'Jump close to the edge.').replace('var blind := false','var metrics := false\nvar blind := true').replace('        blind=false', '        blind=true').replace('Color(.02,.68,.76,.32)','Color(.22,.22,.22,.33)').replace('        KEY_H:', '        KEY_M: metrics=!metrics\n        KEY_H:')
s=s.replace('        KEY_B: runner.hint_body.visible=not runner.hint_body.visible','        KEY_B: runner.hint_body.visible=not runner.hint_body.visible')
s=s.replace('            rebuild_actor(runner.actor_index+1)\n            restart()','            rebuild_actor(runner.actor_index+1)\n            restart()\n            notice("%s   /   %.2f m" % [runner.NAMES[runner.actor_index],runner.capsule.height])')
s=s.replace('        if node.is_in_group("Paint") and not (node.name.begins_with("Start") or node.name.begins_with("Finish")):', '        if node.is_in_group("Paint") and not (node.name.begins_with("Start") or node.name.begins_with("Finish")):')
p.write_text(s)
p=Path('replay.gd');s=p.read_text().replace('if paint:ensure(not paint.visible,"Blind mode")','if paint:ensure(paint.visible,"Paint on")\n            lab.command(KEY_V)\n            if paint:ensure(not paint.visible,"Blind mode")')
p.write_text(s)
p=Path('game/runner.gd');s=p.read_text().replace('Color(.10, .89, 1, .26)','Color(.09, .09, .09, .28)');p.write_text(s)
p=Path('game/Play.tscn')
s=p.read_text().replace('0.24, 0.33, 0.39','0.68, 0.68, 0.68').replace('0.88, 0.93, 1, 1','1, 1, 1, 1').replace('1, 0.962, 0.892, 1','1, 1, 1, 1').replace('0.68, 0.85, 1, 1','1, 1, 1, 1')
p.write_text(s)
p=Path('game/project.godot')
s=p.read_text().replace('0.076, 0.123, 0.175','0.84, 0.84, 0.84').replace('.795, 0.855, 0.88','.68, 0.68, 0.68')
p.write_text(s)
p=Path('game/mark.svg')
p.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128"><rect x="3" y="3" width="122" height="122" rx="27" fill="#f4f4f4"/><path d="M30 33h13v62H30zM54 33l49 31-49 31z" fill="#2b2b2b"/></svg>')
