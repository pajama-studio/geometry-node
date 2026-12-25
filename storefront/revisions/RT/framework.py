"""Six metre room boxes. Finished floor at zero. North is +Y."""
from furniture import *
SCHEMES=[
 ('CreamWall','OldPine','Cypress','Cameo','Oak','WELCOME','Cypress'),
 ('TeaWall','Cypress','SofaSage','Tusk','Walnut','ELM','Bottle'),
 ('BlushWall','Rosewood','Madras','Tusk','Teak','MAPLE','Madras'),
 ('RyeWall','LakeBlue','Canal','CornSilk','Beech','ROBIN','Lapis'),
 ('PaleWillow','Fennel','Cypress','CornSilk','Teak','NEST','Vine'),
 ('CreamWall','DenimWash','Storm','Tusk','Cherrywood','ATELIER','Pimento'),
 ('BlueWall','Petrol','Canal','Cameo','Walnut','CIRCLE','CopperRoof'),
 ('LilacWall','FadedFig','Fig','Tusk','Walnut','IRIS','Damson')]
BOXES=['Foyer-Box','Elm-Box','Maple-Box','Robin-Box','Nest-Box','Atelier-Box','Circle-Box','Iris-Box']
CLOSURES=['Welcome-Front','Elm-Front','Maple-Front','Robin-Front','Nest-Front','Atelier-Front','Circle-Front','Iris-Front']
TOPS=['Porch-Lantern-Roof','Elm-Skylight','Maple-Gable','Robin-Butterfly','Nest-Cupola','Atelier-Northlight','Circle-Clerestory','Iris-Flat-Roof']
WALLH=3.08
def paneling(b,length,c,trim,kind=0,cy=0):
    h=(.752,.822,.734,.675,.612,.852,.811,1.018)[kind]
    b.box(c,0,cy-.013,h/2,length,.026,h)
    pitch=length/(8 if kind in (1,6) else 12 if kind%2 else 10)
    for i in range(round(length/pitch)):
        x=pitch*(i+.5)-length/2
        b.box(trim,x-pitch*.5+.024,cy-.036,h/2,.043,.024,h-.022,-.003)
        if kind in (1,4,7):
            for side in (-1,1):
                b.box(trim,x+.021,cy-.03,h*.5+side*(h/2-.149),pitch-.157,.009,.014)
                b.box(trim,x+.021+side*(pitch-.17)/2,cy-.03,h*.5,.014,.01,h-.292)
    b.box(trim,0,cy-.036,.05,length,.069,.1,-.006)
    b.box(trim,0,cy-.031,h-.03,length,.067,.041,-.005)
    b.box(c,0,cy-.047,h+.012,length,.088,.03,-.004)
def flooring(b,j):
    b.box('WalnutShade',0,0,-.141,5.976,5.976,.158,.041)
    b.box('WoodWax',0,0,-.063,5.99,5.99,.034,.011)
    b.box('Walnut',0,0,-.037,5.984,5.984,.018,.007)
    b.box('WalnutShade',0,0,-.016,6,6,.025)
    grain=['Maple','Birch','Rattan','Beech','Maple','Ash','Birch','Rattan']
    if j in (0,4,5):
        # Check and basketweave floors.
        for i in range(12):
            for k in range(12):
                if j==0:
                    c='Tusk' if (i+k)%2 else 'Twill'
                    b.box(c,(i-5.5)*.5,(k-5.5)*.5,-.006,.497,.497,.012,.053)
                    if 1<=i<11 and 1<=k<11:
                        with b.at((i-6)*.5,(k-6)*.5,0,az=pi/4):
                            b.box('Cypress',0,0,-.0025,.075,.075,.005,.006)
                else:
                    with b.at((i-5.5)*.5,(k-5.5)*.5,0,az=pi/2*((i+k)%2)):
                        for m in range(3):
                            b.box(grain[(3*i+2*k+m+j)%7],(m-1)/6,0,-.005,1/6-.0018,.498,.01,.002)
    else:
        n=[0,28,25,26,0,0,30,24][j]
        for i in range(n):
            x=-3+6*(i+.5)/n
            y=-3
            q=0
            while y<2.999:
                L=1.541+.29*sin(i*5.1+j+q) if q else .51+.46*((i*3+j)%4)
                if y+L>2.56:L=3-y
                b.box(grain[(2*i+3*q+j*3)%8],x,y+L/2,-.006,6/n-.002,L-.0025,.012,.002)
                y+=L;q+=1
    for sign in (-1,1):
        b.box('Teak',0,sign*2.991,-.094,5.955,.018,.042)
        b.box('Teak',sign*2.991,0,-.094,.018,5.955,.042)
def curtains(b,x,w,z,t,c):
    # Two weighted pleated hems. The centre stays transparent.
    for s in (-1,1):
        rows=[]
        for a,f in [(0,.215),(.023,.217),(.28,.173),(.55,.168),(.91,.211),(.981,.219),(1,.216)]:
            row=[]
            for i in range(29):
                u=i/28
                row.append((x+s*(w*.552-w*f*u),2.58+.038*cos(i*TAU/7)+.008*sin(a*13+u),z+(t-z)*a+.007*cos(i*.91)*(1-a)))
            rows.append(row+[(a,b+.012,d) for a,b,d in row[::-1]])
        b.loft(c,rows,True)
        for k in range(5):
            xx=x+s*(w*.552-.211*w*k/4)
            with b.at(xx,2.591,t+.021,rx=pi/2):b.band('Brass',0,0,0,.039,.007,14)
        with b.at(x+s*w*.461,2.576,z+.41*(t-z)):
            ell(b,'SiennaGold',0,0,0,.092*w,.071,.047)
            b.pipe('Honey',[(0,-.057,.022),(-s*.115,-.097,-.041),(-s*.122,-.109,-.185)],.007)
            b.turn('Honey',-s*.122,-.109,[(-.248,.026),(-.203,.013),(-.177,.011)],10)
    b.rod('Brass',(x-w*.608,2.594,t+.031),(x+w*.608,2.594,t+.031),.017,12)
    for sign in (-1,1):
        b.rod('Brass',(x+sign*w*.572,2.578,t+.031),(x+sign*w*.572,2.829,t+.031),.015)
        b.oval('Walnut',x+sign*w*.615,2.594,t+.031,.045,.036,.036)
def north_window(b,j,x,w,z,t,n):
    wall,paint,trim,linen,wood,title,accent=SCHEMES[j]
    lo=x-w/2;hi=x+w/2
    with b.section('North wall'):
        for a,h0,c0,h1 in [(-3,0,lo,WALLH),(hi,0,3,WALLH),(lo,0,hi,z),(lo,t,hi,WALLH)]:
            b.block(wall,a,c0,2.82,2.978,h0,h1)
        with b.at(y=2.82):
            with b.at(x=-.002):paneling(b,5.523,paint,trim,j)
        for side in (-1,1):
            a=x+side*(w/2-.035)
            b.box('Ivory',a,2.892,(z+t)/2,.088,.208,t-z+.096,-.008)
            b.box(wood,a+side*.094,2.797,(z+t)/2,.112,.049,t-z+.171,-.01)
        for h in (z+.04,t-.04):
            b.box('Ivory',x,2.901,h,w-.122,.192,.081,-.003)
        b.box(wood,x,2.811,z-.019,w+.367,.368,.063,-.012)
        b.box('Tusk',x,2.757,z-.058,w+.234,.114,.036,-.003)
        b.box(wood,x,2.833,t+.067,w+.33,.133,.134,-.013)
        width=(w-.156)/n
        level=t-[.411,.484,.471,.379,.544,.465,.552,.375][j]
        b.box('Ivory',x,2.893,level,w-.132,.132,.062,-.006)
        for i in range(n):
            q=lo+.078+width*(i+.5)
            if i:b.box('Ivory',q-width/2,2.902,(z+t)/2,.072,.157,t-z-.137,-.005)
            if j in (0,1,4,6):
                b.box('Ivory',q,2.897,(level+t)/2,.021,.056,t-level-.079)
                b.box('Ivory',q,2.895,z+.517,width-.035,.089,.034)
            if j in (2,3,7):
                with b.at(q,2.872,level+.026):
                    arch(b,trim,0,0,width*.456,t-level-.132,.03,0,.04,17)
            if i in (0,n-1):
                small_button(b,'Brass',q,2.897,z+.141,.018)
            with b.section('Window glazing'):
                b.box('Pane',q,2.903,(z+t)/2,width-.006,.015,t-z-.12)
                if j in (2,3,6,7):
                    b.box('SmokedGlass',q,2.934,z+.228,width-.028,.009,.308)
    with b.section('Window textiles'):
        if j in (1,2,4,6):curtains(b,x,w,z-.247,t+.102,linen if j!=2 else 'BuffRose')
        else:
            b.box(wood,x,2.726,t+.041,w+.174,.115,.081,-.011)
            H=[.39,.35,.35,.32,.4,.235,.6,.449][j]
            for k in range(6):
                b.box(linen,x,2.732-.012*k,t-H*(k+.5)/6,w+.033,.048,H/6+.026,-.009)
            for s in (-1,1):
                b.box(wood,x+s*w*.39,2.652,t-H/2,.024,.019,H+.03)
            b.rod('Gold',(x+w*.501,2.701,t),(x+w*.501,2.701,t-H-.32),.005)
            b.oval('Brass',x+w*.501,2.701,t-H-.32,.013,.014,.031)
def room_box(b,j):
    wall,paint,trim,linen,wood,title,accent=SCHEMES[j]
    with b.section('Floor and plinth'):flooring(b,j)
    with b.section('West wall'):
        b.box(wall,-2.91,0,WALLH*.5,.18,5.64,WALLH)
        with b.at(x=-2.82,az=pi*.5):
            paneling(b,5.623,paint,trim,j)
        for s in (-1,1):b.box(wood,-2.902,s*2.785,(WALLH-.018)*.5,.188,.065,WALLH-.018,-.004)
        if j in (0,2,4,6):
            for k in range(8):
                y=-2.58+.094*k
                b.box(wood,-2.79,y,1.92,.063,.036,1.778,-.004)
        if j in (3,5,7):b.box(wood,-2.79,0,2.38,.055,5.602,.046,-.004)
    north_window(b,j,[.29,.25,-.067,.091,-.267,.076,0,.346][j],
                 [2.58,2.684,2.527,2.711,2.381,3.631,3.027,2.476][j],
                 [.971,1.011,.98,.933,.838,.982,1.023,1.248][j],
                 [2.617,2.61,2.591,2.66,2.524,2.639,2.682,2.614][j],
                 [4,3,4,3,3,6,5,3][j])
    # The rear is recessed by 38 mm for timber lintels, jambs and a plinth.
    with b.section('Outside trim'):
        cx=[.29,.25,-.067,.091,-.267,.076,0,.346][j]
        w=[2.58,2.684,2.527,2.711,2.381,3.631,3.027,2.476][j]
        z=[.971,1.011,.98,.933,.838,.982,1.023,1.248][j]
        t=[2.617,2.61,2.591,2.66,2.524,2.639,2.682,2.614][j]
        for s in [-1,1]:
            b.box(wood,cx+s*(w/2+.076),2.988,(z+t)*.5,.124,.023,t-z+.212,-.004)
            b.box(paint,s*2.869,2.986,1.543,.229,.026,3.056,-.005)
            for n in range(9):b.box(wood,s*2.872,2.995,.23+.322*n,.236,.009,.034,-.002)
        for f in [z-.061,t+.054]:b.box(wood,cx,2.986,f,w+.303,.026,.123,-.006)
        for f in [.113,2.98]:b.box(trim,0,2.982,f,5.634,.031,.184,-.008)
    with b.section('Cornice'):
        for t,w,z in [(.084,.047,2.923),(.106,.071,2.977),(.17,.077,3.0415)]:
            b.box(trim if z!=2.977 else wood,0,2.822-t/2,z,5.636,t,w,-.003)
            b.box(trim if z!=2.977 else wood,-2.82+t/2,-t*.5,z,t,5.64-t,w,-.003)
        b.box(wood,-2.766,2.766,1.475,.095,.091,2.911,-.005)

def room_set(j):
    s=Set(THEMES[j])
    s.piece(BOXES[j],'Shell','Six metre open room with a finished floor, fitted joinery and a real glazed opening.',room_box,(0,0),j,lot=(6,6),anchor='Room centre at finished floor')
    return s
def wall_art(b,w,h,variant=0,frame='Walnut',ground='Ivory'):
    """Original relief prints. Back plane sits on y = 0, bottom at zero."""
    b.box(frame,0,-.023,h/2,w,.046,h,-.009)
    b.box(ground,0,-.047,h/2,w-.056,.007,h-.056,.005)
    with b.at(0,-.0498,h/2,rx=pi/2):
        W=w-.143;H=h-.143
        if variant%5==0:
            b.box('CloudCover',0,0,.002,W,H,.004)
            disc(b,'Saffron',W*.186,H*.228,.004,min(W,H)*.128,.005,28)
            for j,c in enumerate(('Harbor','Pond','Canal','Inkwood')):
                pts=[(-.5*W,-.5*H),(.5*W,-.5*H)]
                for i in range(17):
                    x=.5-i/16
                    pts.append((W*x,H*(.091-.137*j+.096*sin(6*x+j*1.142+variant)+.028*cos(i*.848))))
                b.slab(c,pts,.003+.006*j,.012+.006*j)
            for s in (-1,1):
                u=(-.236+s*.074)*W;v=H*(.309+.056*s)
                b.pipe('Inkwood',[(u-.043,v+.018,.008),(u,v,.008),(u+.047,v+.012,.008)],.005)
        elif variant%5==1:
            for i,c in enumerate(('Madras','Saffron','Lichen','TeaLeaf','PineNeedle')):
                r=min(W*.472,H*.56)*(1-.172*i)
                with b.at(y=-.12*H,z=.007*i,rx=-pi/2):
                    arch(b,c,0,0,r,r*.96,r*.146,-.012,.014+.007*i,29)
                    for side in [-1,1]:b.box(c,side*r*.927,-.005+.0035*i,-H*.137,r*.146,.014+.007*i,H*.278)
            disc(b,'Honey',W*.266,H*.348,-.001,min(W,H)*.076,.017)
        elif variant%5==2:
            for i,c in enumerate(['Fennel','Terra','Canal']):
                x=(i-1)*W*.22
                b.pipe(c,[(x,-H*.41,.004),(x-W*.056,H*.041,.004),(x+W*.032,H*(.301+.057*cos(i*3)),.004)],.006)
                for j in range(6):
                    s=(-1)**j
                    with b.at(x-.026*W+s*.058*W,H*(-.231+j*.097),.004+j*.00035,az=.61*s):
                        b.oval(c,0,0,0,.092*W,.041*H,.007,14,6)
        elif variant%5==3:
            b.box('ClayPink',0,0,.002,W,H,.004)
            for j,c in enumerate(['Canal','Honey','Pimento','TeaLeaf']):
                x,y=(-.184+.37*(j%2))*W,(.178-.34*(j//2))*H
                with b.at(x,y,.007+j*.003,az=j*pi/2):
                    r=min(W,H)*.167
                    b.slab(c,[(-r,-r),(r,-r)]+[(r*cos(i*pi/18),r*sin(i*pi/18)) for i in range(19)],-.004-j*.003,.003)
        else:
            b.box('Storm',0,0,.002,W,H,.004)
            for j,c in enumerate(['Honey','Tusk','Cameo']):
                ell(b,c,(-.243+j*.243)*W,.122*H,.003,W*.095,H*(.214+.046*sin(j*2)),.007+j*.002)
                b.box('Tusk',(-.238+j*.243)*W,-.116*H,.011,.009,.383*H,.016)
            for i in range(3):b.box('Straw',0,(-.366+i*.038)*H,.007,(.58+.083*i)*W,.009,.009)

