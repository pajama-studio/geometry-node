"""Independent panels for a buildable 3 m kiosk. All origins share the paving datum."""
from town import *

SILL=.16
EAVE=2.74
APEX=3.64
DEPTH=.16

@item('Timber-floor','3 m square platform. Boards finish 16 cm above the paving.','Floor',(3,3))
def floorboard(b):
    b.block('Oiled',0,3,0,3,0,.107)
    for j in range(15):
        b.block(('Birch','Driftwood','Clinker','Ash','Clinker')[j%5],j*.2+.001,j*.2+.199,0,3,.106,.16,-.001)
    for s in (-1,1):
        b.box('Grain',1.5,1.5+1.48*s,.1,2.973,.038,.021)
        for j in range(5):
            b.turn('Bronze',.298+j*.602,1.5+1.285*s,[(.154,.01),(.16,.01)],6)

def mitred_sill(b,margin,front,back,lo,hi):
    # Cut the two rear corners to 45 degrees. A full rectangle would collide
    # with a second internal shelf when two display windows meet.
    m=.006
    b.slab('Grain',[(margin+m,front),(3-margin-m,front),(3-margin,front+m),
         (3-margin,margin),(3-back,back),(back,back),(margin,margin),(margin,front+m)],lo,hi)

def wall(b,kind):
    # All five walls have exactly the same footprint. Their mitres meet at 90 degrees.
    opening={'open':(.26,2.74,SILL,2.395),'display':(.322,2.678,.706,2.25),
          'service':(.276,2.724,.98,2.254),'door':(.947,2.053,SILL,2.397),'shut':None}[kind]
    for s in (0,1):
        def edge(points):return [(x if not s else 3-x,y) for x,y in points]
        b.slab('Beam',edge([(0,0),(.21,0),(.21,DEPTH),(DEPTH,DEPTH)]),SILL,EAVE)
        for z1,z2,mat in ((.197,.311,'Enamel'),(2.47,2.574,'Gold'),(2.551,2.678,'Enamel')):
            b.slab(mat,edge([(.024,-.017),(.18,-.017),(.18,.009),(.024,.009)]),z1,z2)
        b.box('Rail',.099 if not s else 2.901,-.004,1.361,.079,.046,1.967,.008)
    b.block('Beam',.21,2.79,0,.16,2.41,EAVE)
    b.block('Jade',.21,2.79,-.009,.018,2.452,2.659)
    b.block('Brass',.232,2.768,-.016,.006,2.451,2.48)
    def infill(a,c,z0,z1):
        if z1-z0<.003 or c-a<.003:return
        b.block('Mint',a,c,.037,.152,z0,z1)
        n=max(1,round((c-a)/.143))
        for k in range(n):
            b.block('Sash' if k%5 else 'Gypsum',a+k*(c-a)/n+.002,a+(k+1)*(c-a)/n-.002,.014,.042,z0,z1)
    if not opening:
        infill(.21,2.79,SILL,2.41)
        for h in (.243,1.25,2.272):b.box('Rail',1.5,.009,h,2.58,.051,.108)
        for x in (.998,2.002):b.box('Jade',x,.009,1.296,.07,.049,2.198)
        for i in range(3):
            for h in (.629,1.772):
                b.beam('Rail',(.261+i*.85,.009,h-.368),(.923+i*.85,.009,h+.367),.048)
                b.beam('Rail',(.261+i*.85,.009,h+.367),(.923+i*.85,.009,h-.368),.048)
        return
    a,c,z0,z1=opening
    infill(.21,a,SILL,2.41)
    infill(c,2.79,SILL,2.41)
    infill(a,c,SILL,z0)
    infill(a,c,z1,2.41)
    with b.section('Frames'):
        for x in (a,c):
            b.box('Rail',x,.078,(z0+z1)/2,.079,.157,z1-z0)
            b.box('Brass',x,-.007,(z0+z1)/2,.026,.02,z1-z0)
        b.box('Rail',1.5,.076,z1,c-a+.122,.166,.091,.005)
        if z0>SILL:
            b.box('Rail',1.5,.069,z0-.019,c-a+.167,.221,.092,-.005)
            b.box('Oiled',1.5,.023,.222,c-a+.083,.069,.124)
    if kind=='display':
        with b.section('Glass'):
            b.box('Pane',1.5,.069,(z0+z1)/2,c-a-.061,.022,z1-z0-.036)
        with b.section('Frames'):
            for x in (.914,1.5,2.086):b.box('Sash',x,.069,(z0+z1)/2,.051,.093,z1-z0)
            for z in (1.204,1.873):b.box('Sash',1.5,.068,z,c-a,.093,.046)
            mitred_sill(b,a-.0665,-.0875,.4155,z0-.043,z0+.009)
    elif kind=='service':
        with b.section('Counter'):
            mitred_sill(b,a-.1115,-.3005,.3925,z0-.021,z0+.045)
            b.box('Birch',1.5,-.272,z0+.022,c-a+.205,.061,.043,.007)
            for x in (.51,2.49):
                b.beam('Oiled',(x,-.258,.958),(x,.031,.642),.059)
                b.beam('Oiled',(x,.351,.958),(x,.128,.662),.059)
            b.box('Rail',1.5,.072,2.007,c-a,.085,.068)
            for x in (.912,1.5,2.088):b.box('Sash',x,.071,2.13,.039,.073,.263)
        with b.section('Glass'):
            b.box('Pane',1.5,.07,2.137,c-a-.039,.021,.222)
    elif kind=='door':
        with b.section('Door'):
            with b.at(a+.051,.068,SILL+.006):door_panel(b,c-a-.102,z1-z0-.059,'Rail',True)
            for z in (.521,1.893):b.rod('Brass',(a+.044,.001,z),(a+.044,.021,z+.126),.02)

for code,label,kind in [
 ('Open-bay','An open 2.40 m entrance.','open'),('Display-window','A glazed display with a deep inner sill.','display'),
 ('Service-hatch','An open counter at 1.025 m above paving.','service'),('Side-door','Closed glazed door with its own mesh layer.','door'),
 ('Close-panel','Opaque timber panel with diagonal braces.','shut')]:
    item(code,label+' Snap to a 3 m floor edge.','Posts',(3,.16))(lambda b,k=kind:wall(b,k))

@item('Gable-end','Gable infill under the pitched roof. One at each end.','Gable',(3,.16))
def gable(b):
    b.profile('Gypsum',[(0,EAVE),(3,EAVE),(1.5,APEX)],0,.16)
    b.box('Rail',1.5,.016,2.788,2.678,.047,.081)
    for x in (.503,.844,1.173,1.5,1.827,2.156,2.497):
        z=APEX-abs(x-1.5)*.6-.034
        b.box('Rail',x,.005,(z+2.791)/2,.068,.063,z-2.791)
    for s in (-1,1):
        b.profile('Beam',[(1.5,3.519),(1.5,3.64),(1.5+s*1.5,2.74),(1.5+s*1.296,2.74)],-.029,.027)

@item('Pitched-roof','A 3 m ridge along Y. Can repeat end to end. Add gables at both ends.','Roof',(3,3))
def booth_pitch(b):
    for x in (0,3):
        b.profile('CopperRoof',[(x,EAVE),(1.5,APEX),(1.5,APEX+.113),(x,EAVE+.113)],0,3)
    for i in range(6):
        y=i*.5+.25
        for s in (-1,1):
            b.profile('Patina',[(1.5,APEX+.135),(1.5+s*1.5,EAVE+.135),(1.5+s*1.5,EAVE+.104),(1.5,APEX+.104)],y-.021,y+.021)
    ridgecap(b,'Beam',1.5,APEX+.113,0,3,.6,.104)
    for s in (-1,1):
        x=1.5+1.5*s
        b.profile('Beam',[(x+s*.044,EAVE),(x,EAVE),(x-.027*s,EAVE+.021),
                     (x-.027*s,EAVE+.12),(x+.044*s,EAVE+.12)],.002,2.998)

@item('Flat-roof','Flat zinc lid for a kiosk or a low shop. No gables required.','Roof',(3,3))
def booth_flat(b):
    b.block('Oiled',0,3,0,3,EAVE,EAVE+.103)
    b.block('Tin',0,3,0,3,EAVE+.103,EAVE+.152)
    for j in range(7):b.box('Pewter',j*.439+.183,1.5,EAVE+.159,.025,3,.031,.003)
    for x in (.035,2.965):b.box('Rail',x,1.5,EAVE+.146,.078,2.996,.188)

@item('Canvas-shade','A folding-stripe awning. Use the same origin as a straight wall.','Canvas',(3,.16))
def booth_sun(b):
    for x in (.366,2.634):
        b.box('Iron',x,-.042,2.558,.087,.066,.134)
        b.beam('Brass',(x,-.049,2.497),(x,-.84,2.297),.043)
    b.rod('Grain',(.112,-.829,2.302),(2.888,-.829,2.302),.028,9)
    for j in range(12):
        x=.246+j*.228
        m='Terracotta' if (j//2)%2 else 'Cream'
        panel(b,m,x,.228,-.877,-.034,2.318,2.65,.029)
        hem(b,m,x,.228,-.866,2.316,.127)

@item('End-cap','Triangular infill at the joint of two straight panels. Snap to the seam.','Join')
def stripcap(b):
    b.slab('Beam',[(0,0),(.16,.16),(-.16,.16)],SILL,EAVE)

@item('Hanging-sign','Projecting painted sign. Shares a wall origin. Use it on an unshaded side.','Bracket',(3,.16))
def sideplate(b):
    b.box('Iron',.328,-.039,2.558,.121,.06,.134)
    b.box('Iron',.328,-.504,2.598,.061,.936,.061,.013)
    b.beam('Iron',(.328,-.066,2.492),(.328,-.284,2.591),.036)
    for y in (-.327,-.793):b.rod('Brass',(.328,y,2.417),(.328,y,2.596),.017)
    for s in (-1,1):
        with b.at(.328,-.562,2.281,az=pi*.5*s):
            placard(b,'OPEN',0,-.051,0,.812,.284,'Wine','Cream','Brass',.472)

@item('Two-step','A pair of 8 cm steps. Use at an Open-bay or a Side-door.','Steps',(3,.16))
def steps_at(b):
    b.block('LakeStone',.152,2.848,-.624,0,0,.066)
    b.block('Cobble',.152,2.848,-.316,0,.066,.146)
    for z,y in ((.066,-.47),(.146,-.158)):
        for j in range(5):
            b.box('Limestone' if j!=3 else 'Calcite',.422+.539*j,y,z,.537,.308,.028,-.004)
