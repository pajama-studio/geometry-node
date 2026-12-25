from props import *
def mini(b,j=0,k=.38,hat=True):
    with b.at(matrix=Matrix.Diagonal((k,k,k,1))):robin(b,j,hat)
    return b
def blocktoy(b,j=0):
    # Small wooden delivery wagon. Axle ends pass through both wheels.
    paint=['Cranberry','Holly','Dusk'][j%3]
    b.box('Birch',0,0,.096,.411,.188,.054,-.009)
    b.box(paint,-.127,0,.187,.139,.171,.145,-.016)
    b.box('Cream',-.13,0,.267,.161,.197,.019,-.007)
    b.box('Robin',-.189,0,.206,.029,.137,.066,-.007)
    b.box('Poppy',-.221,0,.115,.073,.172,.074,-.013)
    b.box('Cedar',.076,0,.156,.251,.186,.074,-.007)
    for sign in (-1,1):
        b.box('Dusk',-.132,sign*.085,.211,.08,.016,.061,-.004)
        b.box(paint,.082,.085*sign,.186,.245,.026,.072,-.006)
        b.oval('Gold',-.259,.054*sign,.12,.012,.016,.017,10,6)
        axle(b,'Bronze',.147*sign,.061237,-.127,.127,.014,10)
        for s in (-1,1):
            axle(b,'Iron',.147*sign,.061237,s*.1,s*.134,.062,20)
            axle(b,'Gold',.147*sign,.061237,s*.133,s*.14,.028,12)
    return b
def paintcan(b):
    b.turn('Steel',0,0,[(0,.115),(.01,.125),(.228,.144),(.213,.138)],20)
    b.turn('Petrol',0,0,[(.016,.127),(.183,.142)],20)
    b.turn('Redcoat',0,0,[(.207,.136),(.218,.136)],20)
    b.band('Brass',0,0,.216,.14,.009,20)
    for i in range(3):
        with b.at(az=-.51+.132*i):
            b.pipe('Redcoat',[(0,-.122,.21),(0,-.133,.222),(0,-.148,.221),(0,-.152,.209),(0,-.139,.098+.023*i)],.005,8)
    b.box('Ivory',0,-.128,.1,.143,.042,.083,-.012)
    b.oval('Redcoat',0,-.15,.102,.044,.006,.024)
    return b
def ribbon(b,w=.46,d=.384,h=.32,paper='Cranberry',trim='Gold'):
    b.box(paper,0,0,h/2,w,d,h,-.014)
    b.box(paper,0,0,h-.043,w+.024,d+.024,.071,-.008)
    b.box(trim,0,0,h/2+.003,.071,d+.031,h+.005,-.004)
    b.box(trim,0,0,h/2+.005,w+.029,.069,h+.009,-.004)
    for s in (-1,1):
        with b.at(.063*s,.021,h+.061,ry=-s*.352):
            b.oval(trim,0,0,0,.074,.037,.021,10,6)
            b.oval(trim,0,0,-.022,.068,.034,.013,10,6)
    b.oval(trim,0,0,h+.038,.035,.029,.036)
    return b
