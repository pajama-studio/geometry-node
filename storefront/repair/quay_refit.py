"""Produce the separate maintenance build of the GPL Quayside add-on."""
from pathlib import Path
import re
P=Path(__file__).resolve().parents[1]
R=P/'revisions'
s=(P/'quayside.py').read_text()
h=(P/'town-at-work/hands.py').read_text()
h=h[h.index('from collections import defaultdict'):h.index('    with b.section(')]
h=h.replace('    axes=b.guides[side]={}','    axes={}')
h=h.replace('def hand(b,j,side,skin):','def sculpt_hand(b,j,side,skin):')
h=h.replace('w,h,1.)','w*scale,h*scale,1.)')
h=h.replace('min(.28,.059/(origin-e).length)','min(.16,.039/(origin-e).length)')
h=h.replace("(.087,.061,.005),(.097,.079,.003),(.11,.087,-.003)","(.086,.058,.009),(.1,.078,.014),(.11,.088,.018)")
h=h.replace("POSES=[]\nHAND_SIZE=[]",'''FINGERS=('Little','Ring','Middle','Index','Thumb')
POSES=[
    tuple(((s*.30,-.056,1.068),(s*.157,-.284,1.04854),(-s*.19,-1,.175),(0,0,1),'tray') for s in (-1,1)),
    (((-.238,-.166,.938),(-.164,-.261,.858),(.399,-.781,-.636),(.823,-.40,.573),'paper'),
     ((.21,-.355,1.218),(.184,-.441,1.335),(-.216,-.602,.813),(-1.,.05,.049),'point'))]
HAND_SIZE=[.939,.852]''')
h=h.replace('class Sculpture:',"""GRIPS['point']=([(35,83,135),(27,86,138),(26,79,117),(-3,2,5)],
       [(.077,.043,.013),(.079,.06,.036),(.073,.08,.055),(.059,.094,.063)])

class Sculpture:""")
h+='''    cursor=len(b.ids)
    b.mesh(skin,points,polys,True)
    shade=b.slots.setdefault('Nail'+skin,len(b.slots))
    for index,f in enumerate(cage.faces):
        if index in cage.nails:
            b.ids[cursor:cursor+len(f)]=[shade]*len(f)
        cursor+=len(f)
    assert cursor==len(b.ids)

'''
s=s.replace('class Build:',h+'\nclass Build:')
s=s.replace("'Cider': ('ab6445',)","'NailHoney': ('e8ad8b',), 'NailCider': ('c68364',), 'Cider': ('ab6445',)")
def span(a,b,v):
    global s
    i=s.index(a);j=s.index(b,i+1)
    s=s[:i]+v+s[j:]
span('            self.tube("Honey",[(s*.298','        self.head(True)','''            sculpt_hand(self,0,s,'Honey')
''')
span('        self.tube("Cider",[(.197','        self.tube("Mustard",[(-.148',"""        sculpt_hand(self,1,1,'Cider')
""")
span('        self.oval("Cider",(-.151','        self.tube("Saddle",[(.16',"""        sculpt_hand(self,1,-1,'Cider')
""")
span('        # A small clinker dinghy','    def visitor(self):','''        # A thick hull with a curved keel line and closed transoms. The three
        # thwarts sit on six cleats which follow the changing width of the hull.
        rows=[]
        for j in range(25):
            t=j/12-1
            b=.102*(1-.88*t*t)
            z=1.074+.045*t*t
            rows.append([(.348*t,-.356+u*b,z+v) for u,v in
                         ((-1,.109),(-.91,.062),(-.62,.019),(-.23,.003),(0,0),(.23,.003),(.62,.019),(.91,.062),(1,.109),
                          (.892,.109),(.804,.066),(.544,.028),(.18,.014),(-.18,.014),(-.544,.028),(-.804,.066),(-.892,.109))])
        self.loft("Rust",rows,True,True,True)
        for i in (0,8):
            self.tube("Chalk",[row[i] for row in rows],.0078,10)
            self.tube("Gold",[(x,y+(.002 if i else -.002),z-.014) for x,y,z in [row[i] for row in rows]],.0034,7)
        for sign in [-1,1]:
            self.shape_end(sign)
        for t in (-.56,0,.56):
            w=.102*(1-.88*t*t)
            x=.348*t
            z=1.158+.045*t*t
            for side in [-1,1]:
                self.box("Pear",x,-.356+side*w*.808,z-.012,.041,w*.194,.015)
            self.box("Ash",x,-.356,z,.046,w*1.611,.014)
            for side in [-1,1]:
                self.bead('Gold',x,-.356+side*w*.689,z+.007,.0036,.0018,8)
        self.emit("26  /  Tender",.0,(0,-.356,1.084))

    def shape_end(self,s):
        self.loft("Pear",[[(.348*s+s*t,-.356+u*.01224,1.119+v) for u,v in
             ((-.951,.109),(-.864,.062),(-.568,.019),(0,.006),(.568,.019),(.864,.062),(.951,.109))]
             for t in (-.01,.002)],True,True)

''')
# A continuous striped fabric uses per-face pigment. A second stack of discs
# intersecting the arms leaves ledges on the sides of the model.
span('        self.contour("Cotton",[(.849','        self.contour("Ocean",[(1.367','''        shirt=[(.849,0,0,.204,.146),(.89,0,0,.227,.165),(.98,0,0,.223,.162),
               (1.063,0,.004,.233,.169),(1.167,0,.005,.238,.176),(1.299,0,.003,.257,.145),
               (1.346,0,.003,.237,.132),(1.392,0,0,.129,.102),(1.4,0,0,.092,.092)]
        self.striped(shirt,[(1.102+j*.051,1.119+j*.051) for j in range(5)],32)
''')
span('        self.loft("Ocean", [[(a*sin','        self.contour("Boot",[(.978','''        apron=[]
        for z,a,b,arc in ((.513,.274,.24,1.59),(.55,.27,.236,1.59),(.843,.246,.171,1.64),
                (1.019,.241,.172,1.65),(1.115,.237,.181,.959),(1.293,.23,.171,.712)):
            outline=[]
            for shift,it in [(0,range(29)),(.012,range(28,-1,-1))]:
                for k in it:
                    t=arc*(k/14-1)
                    outline.append(((a-shift)*sin(t),-(b-shift)*cos(t)-.012,z+.006*cos(t*5)))
            apron.append(outline)
        self.loft("Ocean",apron,True,True,True)
''')
span('            arm=[(s*.197','            sculpt_hand(self,0','''            arm=[(1.041,s*.297,-.079,.079,.069),(1.058,s*.301,-.068,.09,.081),
                 (1.114,s*.301,-.043,.093,.091),(1.193,s*.288,-.02,.098,.095),
                 (1.247,s*.27,-.004,.102,.095),(1.291,s*.244,.003,.099,.089),
                 (1.33,s*.218,.009,.091,.072),(1.35,s*.205,.012,.063,.06),
                 (1.356,s*.199,.014,.041,.041)]
            self.striped(arm,[(1.139+j*.046,1.155+j*.046) for j in range(3)],22)
            self.contour("Cotton",[(1.023,s*.295,-.082,.083,.073),(1.032,s*.295,-.081,.103,.092),
                         (1.083,s*.299,-.06,.105,.101),(1.104,s*.301,-.048,.098,.096),
                         (1.109,s*.302,-.044,.091,.09)],24)
''')
s=s.replace('    def artisan(self):','''    def striped(self,base,stripes,n):
        knots=sorted(set([a[0] for a in base]+[z for pair in stripes for z in pair]))
        zone=self.slots.setdefault('Ocean',len(self.slots))
        def at(z):
            for a,b in zip(base,base[1:]):
                if a[0]<=z<=b[0]:
                    u=(z-a[0])/(b[0]-a[0])
                    return tuple(x+(y-x)*u for x,y in zip(a,b))
        start=len(self.ids)
        self.contour('Cotton',[at(z) for z in knots],n)
        for i,(a,b) in enumerate(zip(knots,knots[1:])):
            if any(lo<=.5*(a+b)<=hi for lo,hi in stripes):
                self.ids[start+n*i:start+n*(i+1)]=[zone]*n

    def artisan(self):''')
# The crease above the knee should ease into the shin.
span('            self.contour("Denim",[(.172','            self.contour("Cuff",[(.164','''            rings=[(.172,x,y,.083,.084),(.246,x,y,.081,.09),
                         (.311,x,y-.008,.081,.083),(.444,x*.943,y*.78-.032,.091,.101),
                         (.484,x*.918,y*.719-.038,.095,.106),(.513,x*.889,y*.64-.038,.096,.108),
                         (.54,x*.864,y*.60-.029,.094,.105),(.568,x*.852,y*.558-.015,.093,.101),
                         (.725,x*.812,y*.26,.115*hip,.121*hip),(.871,s*.1*hip,.005,.116*hip,.136*hip),
                         (.936,s*.092*hip,0,.103*hip,.127*hip)]
            self.contour("Denim",rings,24)
''')
s=s.replace('mod.width = bevel','mod.width = bevel * (.915 if name.startswith("10  /") else .27 if name.startswith("11  /") else 1.)')
s=s.replace('"version": (1, 0, 0)','"version": (1, 0, 1)').replace('1.0.0','1.0.1')
(R/'quayside.py').write_text(s)
for f in [R/'START.html',R/'Seller-notes.md',R/'Listing-EN.md',R/'dev/package.py',R/'block/launch.py',R/'block/release.py',R/'block/Seller-notes.md',R/'block/Listing-EN.md',R/'block/START.html',R/'block/README.md']:
    if f.exists():
        u=f.read_text().replace('1.0.0','1.0.1').replace('2.0.0','2.0.1')
        f.write_text(u)

