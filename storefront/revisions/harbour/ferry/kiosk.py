"""A small ferry desk on a 3 m lot. This sample contains no copied shop modules."""
import sys, os, json, hashlib
from pathlib import Path
from math import sin,cos,sqrt,pi,radians
W=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(W/'block'))
from views import ctx,bpy,Vector,Matrix,Maker,palette,world,fill,eye,gpu,q
from parts import portable
P=Path(os.environ["LAUNCH"])/'Quayside'
D=P/'Ferry-Stop';D.mkdir(parents=True,exist_ok=True)
T=P/'Studio'
code='Ferry-Stop'
C=(1.5,1.59,0)
# Original single stroke capitals on the raised enamel sign.
letters={
'F':[[(.04,0),(.04,1),(.68,1)],[(.04,.51),(.53,.51)]],
'E':[[(.68,0),(.04,0),(.04,1),(.68,1)],[(.04,.51),(.55,.51)]],
'R':[[(.04,0),(.04,1),(.48,1),(.65,.9),(.68,.75),(.64,.60),(.46,.5),(.04,.5)],[(.34,.5),(.72,0)]],
'Y':[[(-.05,1),(.35,.48),(.75,1)],[(.35,.48),(.35,0)]],
'1':[[(.16,.80),(.42,1),(.42,0)],[(.14,0),(.68,0)]],
'2':[[(0,.82),(.12,.98),(.51,1),(.66,.86),(.66,.69),(.05,.06),(.05,0),(.7,0)]],
'3':[[(.04,.97),(.54,1),(.67,.86),(.67,.65),(.53,.51),(.21,.51)],[(.53,.51),(.68,.39),(.68,.14),(.52,0),(.13,0),(.02,.10)]],
'4':[[(.56,0),(.56,1),(0,.31),(.72,.31)]],
'5':[[(.65,1),(.09,1),(.07,.55),(.45,.56),(.63,.46),(.67,.29),(.6,.095),(.43,0),(.1,0),(.0,.10)]],
'6':[[(.63,.92),(.5,1),(.23,.96),(.04,.71),(.04,.21),(.16,.02),(.48,0),(.67,.17),(.67,.39),(.52,.55),(.21,.56),(.04,.45)]],
'7':[[(0,1),(.68,1),(.21,0)]],
'8':[[(.21,.51),(.04,.68),(.06,.88),(.22,1),(.49,1),(.65,.87),(.65,.68),(.49,.51),(.21,.51),(.04,.34),(.04,.14),(.2,0),(.49,0),(.67,.14),(.67,.34),(.49,.51)]],
'9':[[(.04,.09),(.18,0),(.45,.03),(.65,.3),(.65,.81),(.52,.98),(.2,1),(.04,.84),(.04,.63),(.20,.45),(.5,.44),(.65,.55)]],
'0':[[(.22,1),(.45,1),(.65,.83),(.65,.15),(.49,0),(.19,0),(.035,.15),(.035,.84),(.22,1)]],
':':[[(.35,.23),(.35,.27)],[(.35,.71),(.35,.75)]]}
class Ferry(Maker):
    def phase(self,layer):
        self.group=layer
        self.orient(C)
    def letter(self,string,x,y,z,sz,ink='Ivory',tracking=1.09):
        base=x-sz*((len(string)-1)*tracking+.7)*.5
        for j,ch in enumerate(string):
            for stroke in letters[ch]:
                for a,b in zip(stroke,stroke[1:]):
                    start=(base+(j*tracking+a[0])*sz,y,z+(a[1]-.5)*sz)
                    end=(base+(j*tracking+b[0])*sz,y,z+(b[1]-.5)*sz)
                    self.rod(ink,start,end,sz*.077,7)
    def platform(self):
        self.phase('Floor')
        for x in (-.89,.89):
            for y in (-.73,.73):
                self.box('Seam metal',x,y,.054,.21,.21,.108)
        self.box('Bottle',0,0,.107,2.094,1.818,.099)
        for i in range(10):
            self.box('Deck' if i%3 else 'Woodcut',0,(i-4.5)*.178,.171,2.056,.174,.051)
        self.box('Seam metal',0,.942,.081,1.031,.17,.162)
        self.box('Oak',0,.94,.146,1.066,.22,.058)
        self.emit('Timber',.008)
    def frame_it(self):
        self.phase('Shell')
        for i in (-1,1):
            for j in (-1,1):
                self.box('Bottle',i*.94,j*.784,1.288,.124,.124,2.28)
                self.box('Sea metal',i*.94,j*.784,.331,.151,.151,.31)
                self.box('Ivory',i*.94,j*.784,2.223,.15,.15,.249)
        for k,(n,d) in enumerate([(.887,.784),(.73,.94),(.887,.784),(.73,.94)]):
            self.transform(0,0,0,pi*k/2)
            # Hatch on the front face. Both side windows are real openings.
            if k!=2:
                self.box('Verdigris',0,-d,.639,2*n,.079,.896)
                nn=10 if k==0 else 8
                for j in range(nn):
                    self.box('Sea metal',(j+.5-nn/2)*2*n/nn,-d-.046,.633,2*n/nn-.008,.021,.731)
                self.box('Bottle',0,-d-.005,.243,2*n+.052,.129,.11)
                self.box('Bottle',0,-d,1.047,2*n,.137,.121)
                self.box('Ivory',0,-d,2.124,2*n,.136,.143)
                if k!=0:
                    for s in (-1,1):
                        self.box('Ivory',s*(n-.037),-d,1.576,.075,.124,1.006)
                    self.glaze(0,-d,1.579,2*n-.065,.97,'Pane')
                    self.box('Ivory',0,-d,1.811,2*n,.093,.055)
                    for x in (-n/3,n/3):
                        self.box('Ivory',x,-d,1.575,.044,.085,.955)
                    self.box('Bronze',0,-d-.033,1.082,2*n,.183,.048)
                else:
                    self.box('Walnut',0,-d,1.111,1.89,.584,.067)
                    self.box('Deck',0,-d,1.153,1.918,.594,.043)
                    for u in (-1,1):
                        self.box('Brass',u*.923,-d-.27,1.111,.073,.05,.092)
                        self.box('Ivory',u*.847,-d,1.60,.069,.096,.99)
                        self.box('Ivory',u*.57,-d,1.605,.049,.084,.926)
                        self.glaze(u*.709,-d,1.601,.271,.92,'Pane')
                        self.rod('Seam metal',(u*.731,-d-.05,.829),(u*.731,-d-.224,1.096),.026)
                    self.box('Ivory',0,-d,1.893,1.644,.083,.052)
                    self.box('Ivory',0,-d,1.974,.035,.063,.151)
                    self.glaze(0,-d,1.969,1.16,.142,'Pane')
            else:
                # Door, fanlight and rear returns. The frame surrounds the landing.
                for u in (-1,1):
                    self.box('Sea metal',u*.678,-d,1.162,.409,.083,1.963)
                    for t in (.552,.66,.768):
                        self.box('Verdigris',u*t,-d-.047,1.136,.012,.014,1.872)
                    self.box('Ivory',u*.453,-d,1.156,.069,.126,1.951)
                    self.box('Bottle',u*.385,-d,1.126,.074,.1,1.933)
                self.box('Bottle',0,-d,.731,.75,.088,1.116)
                self.box('Sea metal',0,-d-.055,.729,.623,.035,.902)
                self.box('Bottle',0,-d,1.999,.838,.124,.231)
                self.box('Ivory',0,-d,2.100,1.826,.142,.133)
                self.glaze(0,-d,1.59,.709,.646,'Pane')
                self.box('Bottle',0,-d,1.611,.044,.084,.624)
                self.box('Bottle',0,-d,1.276,.798,.125,.094)
                self.box('Bronze',.304,-d-.074,1.091,.069,.02,.17)
                self.rod('Bronze',(.304,-d-.077,1.091),(.304,-d-.12,1.091),.024)
                self.bead('Brass',.304,-d-.133,1.091,.047)
                for z in (.349,1.764):
                    self.box('Bronze',-.401,-d-.067,z,.152,.022,.043)
                    self.rod('Brass',(-.413,-d-.087,z-.043),(-.413,-d-.087,z+.043),.016,8)
                    self.bead('Brass',-.35,-d-.083,z,.009,n=7)
            self.box('Ivory',0,-d,2.257,2*n+.065,.116,.225)
            # Mitred cap rails. Their top plane stays above every vertical post.
            width=.94 if k%2==0 else .784
            self.slab('Bottle',[(-width-.099,-d-.099),(width+.099,-d-.099),(width-.099,-d+.099),(-width+.099,-d+.099)],2.362,2.442)
        self.emit('Counters',.003)
    def sign(self):
        self.phase('Timetable')
        self.box('Ocean',0,-.886,2.261,1.953,.095,.329)
        for j in (-1,1):
            self.box('Brass',j*.97,-.942,2.261,.023,.02,.313)
            self.box('Brass',0,-.942,2.261+j*.157,1.966,.02,.024)
            self.bead('Brass',j*.837,-.948,2.258,.035)
        self.letter('FERRY',0,-.944,2.262,.17,'Pearl',1.59)
        # Small board of daily sailings below the oak ledge.
        self.box('Oak',.308,-.859,.684,.981,.062,.583)
        self.box('Blue',.308,-.895,.684,.899,.026,.516)
        for i,tm in enumerate(('08:30','12:15','16:45')):
            z=.833-.149*i
            self.letter(tm,.368,-.912,z,.076,'Sail',1.075)
            self.shape('Gold' if i==1 else 'Sea metal',[(-.003,z-.033),(.069,z),(-.003,z+.033)],-.916,-.905)
        for i in (-1,1):
            for j in (-1,1):self.bead('Brass',.308+i*.447,-.912,.684+j*.245,.014,n=8)
        self.emit('Times')
        # A red and ivory cork float, hung on the harbour side.
        self.phase('Lifebuoy')
        self.transform(0,0,0,-pi/2)
        y=-1.065
        self.rod('Bronze',(0,-.976,.988),(0,y-.057,.988),.029)
        self.rod('Bronze',(0,y-.057,.977),(0,y-.057,1.045),.022)
        for i in range(8):
            rows=[]
            for k in range(8):
                a=pi*(i+k/7)/4+.15
                rows.append([((.283+.068*cos(2*pi*m/10))*cos(a),y+.068*sin(2*pi*m/10),.661+(.283+.068*cos(2*pi*m/10))*sin(a)) for m in range(10)])
            self.loft('Coral' if not i%2 else 'Ivory',rows,False,True,True)
        for i in range(4):
            a=i*pi/2+.15
            self.tube('Cord',[(r*cos(a+t),y-.064,.661+r*sin(a+t)) for r,t in [(.28,0),(.363,.156),(.383,.699),(.369,1.304),(.28,pi/2)]],.012,6)
        self.emit('Cork')
    def roof(self):
        self.phase('Roof')
        self.box('Frame',0,0,2.448,2.24,1.945,.064)
        self.box('Ivory',0,0,2.486,2.344,2.015,.081)
        self.box('Sea metal',0,0,2.537,2.451,2.133,.066)
        # Four courses meet at shared folded corners. Each rib runs to the cap.
        def curve(t):
            return 1.23-t*.98,1.064-t*.876,2.57+.364*t+.203*t*t
        def ring(t):
            a,b,z=curve(t)
            return [(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)]
        knots=[ring(t/7) for t in range(8)]
        self.loft('Verdigris',knots,True,True)
        for i in range(4):
            for f in (0,.25,.5,.75):
                self.tube('Sea metal',[tuple(Vector(r[i]).lerp(Vector(r[(i+1)%4]),f)+Vector((0,0,.008))) for r in knots],.019 if f==0 else .012,7)
        self.box('Seam metal',0,0,3.142,.572,.403,.052)
        self.box('Sea metal',0,0,3.18,.485,.366,.055)
        self.turn('Brass',0,0,[(3.203,.127),(3.251,.143),(3.306,.074),(3.389,.052),(3.432,.058),(3.46,.046)],16)
        self.rod('Bronze',(0,0,3.447),(0,0,4.064),.017)
        self.bead('Gold',0,0,4.077,.046)
        # Double-sided forked pennant, gently curling around the windward edge.
        for i,mat in enumerate(['Coral','Sail','Coral']):
            rows=[]
            for j in range(5):
                t=(i+j/4)/3
                rows.append([(.013+(.665-.133*(1-abs(v)))*t,.081*sin(t*7.5)-.02*t,3.846+v*(.141-.049*t)+.091*t*t-.037*sin(t*pi)) for v in (-1,0,1)])
            self.loft(mat,rows,False,False,True)
        self.emit('Canopy',.005)
    def interior(self):
        self.phase('Ticket desk')
        # A short rack of return tickets, stamp, conductor's stool and book shelf.
        for s in (-1,1):
            for j in (-1,1):
                self.rod('Teak',(.062+s*.157,.193+j*.157,.19),(.062+s*.102,.193+j*.102,.901),.025,8)
            self.rod('Oak',(.062+s*.127,.063,.568),(.062+s*.127,.321,.568),.013,7)
        self.turn('Oak',.062,.193,[(.849,.183),(.87,.208),(.917,.213),(.932,.19)],20)
        self.box('Teak',.717,.167,.655,.352,1.01,.93)
        self.box('Oak',.717,.167,1.137,.416,1.099,.055)
        for j in (-1,1):
            self.box('Deck',.528,.163+.239*j,.621,.043,.441,.678)
            self.bead('Brass',.493,.158+.118*j,.845,.026)
        for i in range(6):
            h=.096+(i%3)*.028
            self.box(('Sail','Pear','Bottle')[i%3],.705,.411+i*.034,1.1641+h/2,.191,.027,h)
        self.box('Oak',.623,-.063,1.212,.14,.29,.098)
        self.box('Bronze',.624,-.063,1.267,.152,.302,.015)
        self.rod('Bronze',(.623,-.063,1.274),(.601,-.06,1.391),.014,9)
        self.bead('Walnut',.6,-.06,1.399,.033,n=9)
        # Lamp and counter hardware, all behind the open serving hatch.
        self.turn('Bronze',-.588,-.608,[(1.1741,.085),(1.189,.092),(1.207,.061),(1.225,.019),(1.448,.014),(1.48,.042)],16)
        self.bead('Bulb',-.588,-.608,1.488,.047)
        self.turn('Golden cloth',-.588,-.608,[(1.457,.131),(1.607,.072)],16,False)
        for i in range(5):
            self.transform(-.051,-.707,1.1762+.00384*i,(i-2)*.031)
            self.box('Sail' if i%2 else 'Paper',0,0,0,.208,.246,.004)
        self.transform(-.051,-.707,1.1932,.062)
        for j in range(5):
            self.box('Ink',-.011,.073-.026*j,.001,.134-.022*(j%2),.005,.002)
        self.rod('Ocean',(.081,-.101,.0042),(.098,.073,.0042),.005,6)
        self.local=Matrix.Identity(4)
        self.box('Brass',.321,-.848,1.194,.242,.173,.039)
        self.box('Dark',.321,-.848,1.217,.207,.124,.017)
        for i in range(7):
            self.box('Golden cloth' if i%2 else 'Ivory',.321,-.881+i*.013,1.224+(.043+i*.004)/2,.135,.009,.043+i*.004)
        self.emit('Office',.00064)
        # The service bell sits on its own timber foot beside the ledger.
        self.turn('Walnut',-.323,-.907,[(1.1741,.084),(1.189,.084),(1.203,.072)],18)
        self.turn('Brass',-.323,-.907,[(1.2025,.069),(1.214,.071),(1.226,.06),(1.262,.052),(1.27,.037),(1.275,.012)],18)
        self.turn('Bronze',-.323,-.907,[(1.268,.008),(1.296,.009),(1.296,.022),(1.309,.022)],14)
        self.emit('Counter bell')
    def make(self):
        self.platform()
        self.frame_it()
        self.sign()
        self.interior()
        self.roof()
        return self.finish()
def check(items):
    from math import isfinite
    out=[]
    lo=[1000]*3;hi=[-1000]*3;faces=0;under=0
    for ob in items:
        if ob.type!='MESH':continue
        out.append(ob.name)
        me=ob.data
        for v in me.vertices:
            pt=ob.matrix_world@v.co
            for i,x in enumerate(pt):
                assert isfinite(x)
                lo[i]=min(x,lo[i]);hi[i]=max(x,hi[i])
        me.calc_loop_triangles()
        faces+=len(me.loop_triangles)
        under+=sum(1 for f in me.loop_triangles if f.area<1e-12)
        assert len(me.materials) and all(ob.data.materials)
    assert min(lo)>-.0001 and max(hi[:2])<=3.00001,(lo,hi)
    assert .0001>abs(lo[2])
    return {'layers':out,'min':lo,'max':hi,'tris':faces,'degenerate':under}
def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bank=palette()
    bank['Coral']=q.material('Buoy','ce482a','paint')
    bank['Coral']['quay_part']=True
    kiosk=Ferry(bank,code).make()
    g=world((1.501,1.57,1.875),(-6.6,-11.4,5.081),5.878,'Tickets',floor_z=-.005)
    s=ctx.scene
    s.render.resolution_x=1260
    s.render.resolution_y=1000
    s.cycles.samples=32
    s.cycles.device='CPU'
    s.render.filepath='//Render/Ferry-Stop.png'
    lamp=fill(kiosk.users_collection[0],(1.32,1.376,2.17),34,.251)
    lamp.name='Warm light above the tickets'
    lamp.parent=kiosk
    desk=fill(kiosk.users_collection[0],(.888,.944,1.58),5,.092)
    desk.name='Desk light'
    desk.parent=kiosk
    ctx.view_layer.update()
    ctx.preferences.filepaths.save_version=0
    source=check(kiosk.children)
    print('DATA',source,flush=True)
    assert not source['degenerate'],source
    bpy.ops.wm.save_as_mainfile(filepath=str(D/(code+'.blend')),compress=True)
def load():
    bpy.ops.wm.open_mainfile(filepath=str(D/(code+'.blend')),load_ui=False,use_scripts=False)
    assert not bpy.data.libraries and not bpy.data.texts and not any(i.filepath and i.source=='FILE' for i in bpy.data.images)
    return next(o for o in ctx.scene.objects if o.get('part_code')==code)
def render(k):
    s=ctx.scene
    gpu(s)
    s.render.use_persistent_data=True
    proof=bool(os.environ.get('PROOF'))
    cams=[('Ferry-Front',(1.501,1.57,1.875),(-6.6,-11.4,5.081),5.878),
        ('Ferry-Rear',(1.496,1.63,1.941),(8.2,12,6.142),6.039),
        ('Ferry-Inside',(1.518,1.615,1.13),(3.25,-6.99,23),4.298),
        ('Ferry-Counter',(1.488,.736,1.36),(-1.142,-12,2.97),2.88)]
    for name,t,dr,span in cams:
        if os.environ.get('SHOT') and name not in os.getenv('SHOT').split():continue
        for obj in k.children:obj.hide_render=(name=='Ferry-Inside' and (obj.get('layer')=='Roof' or obj.type=='LIGHT'))
        eye(s.camera,t,dr,span)
        s.cycles.samples=9 if proof else 30
        s.render.resolution_x=700 if proof else 1512
        s.render.resolution_y=556 if proof else 1200
        s.render.filepath=str(T/(('proof-' if proof else '')+name+'.png'))
        bpy.ops.render.render(write_still=True)
def export(k):
    source=check(k.children)
    bpy.ops.object.select_all(action='DESELECT')
    for obj in [k,*k.children]:
        if obj.type in ('EMPTY','MESH'):obj.select_set(True)
    ctx.view_layer.objects.active=k
    portable()
    for m in bpy.data.materials:
        if m.get('thin_glass'):
            nt=m.node_tree
            nt.links.new(nt.nodes['Principled BSDF'].outputs[0],nt.nodes['Material Output'].inputs[0])
    path=D/(code+'.glb')
    assert 'FINISHED' in bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=True,
           export_apply=False,export_texcoords=False,export_lights=False,export_cameras=False,export_animations=False,
           export_materials='EXPORT',export_yup=True,export_extras=False)
    data=path.read_bytes();m=json.loads(data[20:20+int.from_bytes(data[12:16],'little')])
    assert not m.get('images') and not m.get('animations') and not any('uri' in b for b in m['buffers'])
    assert any(mat.get('alphaMode')=='BLEND' for mat in m['materials'])
    assert len(m['meshes'])==len(source['layers'])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(path))
    ctx.view_layer.update()
    reimport=check(ctx.scene.objects)
    assert reimport['tris']==source['tris'] and reimport['degenerate']==source['degenerate']==0,(source,reimport)
    assert all(abs(b-a)<.00001 for z in ['min','max'] for a,b in zip(source[z],reimport[z]))
    print('REIMPORTED',reimport,flush=True)
    (T/'Ferry-check.json').write_text(json.dumps({'source':source,'glb':reimport,'glb_sha256':hashlib.sha256(data).hexdigest(),'blender':bpy.app.version_string,'grid':3},indent=2))
if __name__=='__main__':
    build()
    if not os.environ.get('TEST'):render(load())
    export(load())
