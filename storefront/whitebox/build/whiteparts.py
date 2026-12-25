from pathlib import Path
import re
p=Path('blocks.py');s=p.read_text()
def change(a,b,r):
    global s
    j=s.index(a)
    s=s[:j]+r+s[s.index(b,j):]
# Remove extraneous corner markings and decorative seams on purely structural pieces.
s=s.replace(",physics=True,bands=None",",physics=True")
s=re.sub(r',(True|False),\[\(.*?\]\)',r',\1)',s)
s=re.sub(r",True\)\n",")\n",s).replace("marker('Finish',4)","marker('Finish',4,True)")
change("    for dz,col in sorted(bands", "    rows.extend", "")
change("def ticks(", "def platform(", "")
s=s.replace('    ticks(w,d,z)\n','').replace('    ticks(w,d,h)\n','')
s=s.replace("def arrow(cx,cy,z,colour='Amber',s=1.):","def arrow(cx,cy,z,shaft=False,s=1.):\n    if shaft:rect(cx,cy-.184,z,.135,.515,'Mark')")
s=s.replace("[(0,-.09),(.53,-.45),(.53,-.135),(0,.24)]],z,colour)", "[(0,.073),(.53,-.33),(.53,-.16),(0,.24)]],z,'Mark')")
change("        rect(0,y+.046","        ctx.mesh.polygon", "")
change("    if w>1.75","def slope(", "")
change("    def stripe(","def obstacle(", "")
change("    ink='Midnight'","def gate(", """    block((0,0,h/2),(w,d,h),'White',.018)
""")
s=s.replace('        on_front((w/2+.048)*s,-depth/2-.002,height*.5,.049,height-.08,\'Pool\' if kind==\'width\' else \'Amber\')\n','')
s=s.replace('    if depth>1:grid(frame,depth,total)\n','')
s=s.replace("Straight barrier with a dark registration line.","Plain 3 m wall with a base pivot.")
s=s.replace("    if min(w,d)>=1:grid(w,d,h,'Edge')\n","").replace("        rect(0,-d*.5+.054,h+.002,w-.14,.055,'Amber')\n","")
change("    ink='Pool'","def ring(", """    add(key,'Signals',(wide,.8,.009),label+' paint. No collider. Place on a walkable face.','paint')
    rect(0,.02,.006,wide,.046,'Mark')
    write(label,0,-.215,.006,.196,'Mark','flat')
def post(key,h,w,cat='Cover',col='White'):
    add(key,cat,(w,w,h),'Solid post.' if key!='Gauge' else 'Vertical marker with 0.25 m ticks. Solid.')
    block((0,0,h/2),(w,w,h),'White',.016)
    if key=='Gauge':
        for i in range(1,int(h*4)):
            z=i*.25
            on_front(.0,-w/2-.002,z,w*(.75 if i%4==0 else .32),.016,'Mark')
""")
change('    ctx.mesh.loft([(0,0,0,r-.025','    ctx.shapes.append(dict(hull=[(r*cos',"""    ctx.mesh.loft([(0,0,0,r-.015,r-.015,'White'),(.015,0,0,r,r,'White'),
                 (h-.015,0,0,r,r,'White'),(h,0,0,r-.015,r-.015,'White')],24,pow=1.)
""")
s=s.replace("arrow(0,.105,.006,'Amber' if k=='Jump' else 'Azure')","arrow(0,.1,.006,k=='Bypass')")
s=s.replace("rect(0,0,.006,1.88,.55,'Ink');write(f'{i:.1f} M',0,0,.009,.34,'Chalk','flat')","write(f'{i:.1f} M',0,0,.006,.30,'Mark','flat')")
change("    for key,col in [('Lip'",'    features()',"""    for key in ('Lip','Return'):
        add(key,'Signals',(3,.175,.006),'Take-off line with 0.25 m intervals.' if key=='Lip' else 'Landing line. No collider.','paint')
        rect(0,.03,.006,3,.045,'Mark')
        if key=='Lip':
            for i in range(13):rect((i-6)*.247,-.042,.006,.024,.059 if i%4==2 else .03,'Mark')
""")
s=s.replace("range(13):rect((i-6)*.247","range(11):rect((i-5)*.25").replace('if i%4==2 else .03','if i%4==1 else .03')
s=s.replace("        rect(i-1,0,h+.002,.038,1.9,'Edge')\n",'')
s=s.replace("    for key,h,w,col in [('Bollard',1.0,.3,'Amber'),('Start-post',2,.36,'Amber'),('Flag-post',2.6,.36,'Pool'),('Gauge',3,.52,'Amber')]:","    for key,h,w in [('Bollard',1.0,.3),('Start-post',2,.36),('Flag-post',2.6,.36),('Gauge',3,.52)]:")
s=s.replace("post(key,h,w,'Signals',col)","post(key,h,w,'Signals')")
s=s.replace(".013,d-.035,colour", ".011,d-.035,colour").replace("w-.035,.013,colour","w-.035,.011,colour")
s=s.replace("        me=item.mesh\n","""        me=item.mesh
        palette={'Ink':'Mark','Denim':'White','Cloud':'White','Chalk':'White','Line':'Plane','Pen':'White','Shadow':'Plane'}
        me.fm=[palette.get(v,v) for v in me.fm]
""")
s=s.replace("min(.2,h*.4),'Denim')","min(.2,h*.4),'Mark')").replace("i%5==0 else .105,.014,'Denim'","i%5==0 else .105,.014,'Mark'")
s=s.replace("    label=('W '", "    label=('W '")
s=s.replace("def post(key,h,w,cat='Cover',col='White')","def post(key,h,w,cat='Cover')")
p.write_text(s)
