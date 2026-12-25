"""Envelope kit in metres. Every primary shell has the same room-centre datum."""
from iris import *
kitpieces=Set('Kit')
def putkit(name,kind,note,fn,*args,**opts):return kitpieces.piece(name,kind,note,fn,None,*args,**opts)
ROOM_ANCHOR='Room centre at finished floor'
ROOF_ANCHOR='Room centre at wall top | Z 3.08 m'
DOOR=1.817
JAMB=.626
def doorwall(b,j):
    wall,m,t,linen,wood,label,accent=SCHEMES[j]
    left,right=DOOR-JAMB,DOOR+JAMB
    x0=-2.362-.079*(j%3)
    x1=.581-.107*(j%4)
    z0=[.562,1.709,1.824,1.353,1.231,1.041,1.863,1.759][j]
    z1=2.623
    mid=(x0+x1)/2
    # The privacy band and door head have genuine openings, with a clear path through.
    with b.section('Entry wall'):
        for a,r,z,h in [(-3,x0,0,WALLH),(x1,left,0,WALLH),(x0,x1,0,z0),(x0,x1,z1,WALLH),
                       (left,right,2.794,WALLH),(right,3,0,WALLH)]:
            b.block(wall,a,r,-3,-2.82,z,h)
        for k,q in enumerate((left,right)):
            c=q+(.021 if k==0 else -.021)
            b.box(wood,c,-2.908,1.385,.068,.178,2.77)
            b.box(t,c,-3.023,1.382,.114,.056,2.764,-.009)
            b.box('Brass',c,-3.046,.133,.122,.023,.266,-.004)
        b.box(t,DOOR,-2.933,2.327,JAMB*2+.041,.218,.098,-.006)
        b.box(t,DOOR,-2.923,2.764,JAMB*2+.094,.224,.093,-.006)
        for u in (-1,0,1):b.box(wood,DOOR+u*.281,-2.933,2.541,.031,.064,.376)
        if j in (0,3,5):
            arch(b,'Ivory',DOOR,2.397,.563,.31,.028,-2.986,.042,19)
            for u in (-1,1):b.rod('Ivory',(DOOR,-2.975,2.386),(DOOR+u*.33,-2.975,2.643),.011)
        # Joinery on the public side of the wall stays inside the bay width.
        for u in (-1,1):
            x=2.896*u
            b.box(t,x,-3.016,1.526,.159,.046,3.043,-.009)
            for z in (.183,2.878):b.box(wood,x,-3.044,z,.184,.061,.192,-.007)
        w=x1-x0
        for x in (x0,x1):b.box(wood,x,-2.928,(z0+z1)*.5,.114,.221,z1-z0+.139,-.007)
        for z in (z0,z1):
            b.box(wood,mid,-2.931,z,w+.125,.221,.099,-.006)
        num=[5,3,4,5,3,6,4,2][j]
        for q in range(1,num):
            b.box(m,mid+w*(q/num-.5),-2.923,(z0+z1)*.5,.053,.159,z1-z0)
        if j in (0,3,4,5):
            b.box(m,mid,-2.942,z1-.37,w,.147,.047)
        if j in (1,2,6,7):
            for q in range(num):
                rx=w/num
                arch(b,m,x0+rx*(q+.5),z0+.076,rx*.452,z1-z0-.167,.029,-2.967,.061,15)
        b.box('Teak',mid,-3.015,z0-.012,w+.297,.128,.051,-.009)
        for a,l in [((-2.917+left)/2,left+2.917),((right+2.918)/2,2.918-right)]:
            h=min(z0-.142,.751)
            b.box(t,a,-3.008,h/2,l,.027,h)
            n=max(1,int(l/.517))
            for i in range(n):
                x=a+l*((i+.5)/n-.5)
                b.box(m,x,-3.026,h/2,(l/n)-.047,.024,h-.126,-.008)
                if j%3==1:b.box(t,x,-3.044,h/2,(l/n)-.117,.016,h-.202,-.006)
            for z in (.069,h):b.box(wood,a,-3.035,z,l,.064,.064,-.006)
        b.box(t,0,-3.014,3.009,5.989,.129,.129,-.008)
        b.box(wood,0,-3.059,2.926,5.971,.061,.048,-.003)
        for k in range(14):
            x=(k-6.5)*.406
            if j in (1,3,5,6):b.box(t,x,-3.06,2.864,.067,.084,.119,-.01)
    with b.section('Transom panes'):
        b.box('Clear',DOOR,-2.922,2.542,1.193,.017,.374)
        b.box('Pane' if j==0 else 'SmokedGlass',mid,-2.914,(z0+z1)*.5,w-.079,.019,z1-z0-.071)
        if j:
            for l in range(4):
                b.box('SmokedGlass',mid,-2.955,z0+.133+l*.082,w-.081,.011,.055)
    with b.section('Room sign'):
        h=.289
        x=-.783 if j==0 else -.941
        z=1.473 if j==0 else z0-.288 if j in (1,2,6,7) else 2.808
        # Hanging sign on the door side and a small bay number.
        if j==0:
            b.box(m,x,-3.048,z,1.644,.076,h,-.011)
            b.rod('Brass',(x-.453,-3.049,z+.117),(x-.453,-3.049,z1),.009)
            b.rod('Brass',(x+.453,-3.049,z+.117),(x+.453,-3.049,z1),.009)
            letters(b,'WELCOME',x,-3.091,z,.162,'Tusk')
        elif j in (1,2,6,7):
            b.box(t,x,-3.04,z,1.358,.083,h,-.017)
            letters(b,label,x,-3.085,z,.135,'Ivory',.78,.068,.43)
        else:
            b.box(wood,x,-3.065,z,1.339,.076,.224,-.014)
            letters(b,label,x,-3.104,z,.124,'Tusk')
        q=left-.197
        angled_disc(b,t,(q,-2.995,1.341),.148,.067,24)
        letters(b,'0'+str(j+1),q,-3.065,1.341,.105,'Tusk')
        angled_disc(b,'Brass',(q,-2.996,1.041),.046,.052,21)
        angled_disc(b,'Lamp',(q,-3.046,1.041),.021,.009,16)
def eastwall(b):
    b.box('CreamWall',2.91,0,1.54,.18,5.64,3.08)
    b.box('Walnut',2.803,0,.071,.044,5.637,.142,-.006)
    b.box('Teak',2.803,-.087,2.971,.042,5.46,.142,-.006)
    b.box('Tweed',2.767,-.087,3.027,.099,5.46,.087,-.006)
def doorleaf(b):
    b.box('Cypress',0,0,1.125,1.128,.065,2.25,-.008)
    for s in [-1,1]:
        for z,h in [(.483,.777),(1.591,1.06)]:
            b.box('OldPine',0,.038*s,z,.974,.017,h,-.004)
            b.box('Cypress',0,.05*s,z,.891,.017,h-.086,-.005)
        b.rod('Brass',(.432,s*.029,1.038),(.432,s*.092,1.038),.026)
        b.rod('Brass',(.303,s*.092,1.038),(.447,s*.092,1.038),.017)
        b.box('Brass',0,.039*s,.075,1.062,.012,.101,-.004)
def rim(b,w,d,z,h,t,m,ox=0,oy=0):
    for s in [-1,1]:
        b.box(m,ox+(w-t)*s/2,oy,z+h/2,t,d,h)
        b.box(m,ox,oy+(d-t)*s/2,z+h/2,w-2*t,t,h)
def roofbase(b,m,w=0,d=0):
    if w:rim_slab(b,'CreamWall',5.996,5.996,w,d,0,.115)
    else:b.box('CreamWall',0,0,.0575,5.996,5.996,.115)
    rim(b,5.995,5.995,.111,.109,.092,m)
    rim(b,5.997,5.997,.041,.045,.032,'Walnut')
def rim_slab(b,m,X,Y,w,d,z,h):
    for s in (-1,1):
        b.box(m,s*(X+w)/4,0,z+h/2,(X-w)/2,Y,h)
        b.box(m,0,s*(Y+d)/4,z+h/2,w,(Y-d)/2,h)
def slope(b,m,x0,z0,x1,z1,y0,y1,thick=.058,ticks=True):
    b.profile(m,[(x0,z0),(x1,z1),(x1,z1+thick),(x0,z0+thick)],y0,y1)
    if ticks:
        n=max(2,round((y1-y0)/.415))
        for i in range(n):
            y=y0+(i+.5)*(y1-y0)/n
            b.beam(m,(x0,y,z0+thick),(x1,y,z1+thick),.029,.037,.006)
def lid(b,j):
    m=['Cypress','Patina','Rosewood','Lido','Fennel','Storm','Canal','Fig'][j]
    tiles=['CopperRoof','SlateGreen','Terra','DenimWash','Pimento','Slate','Glaze','Damson'][j]
    if j in (0,1,4,6):
        w,d=[(4.376,1.586),(2.566,2.785),(1.397,1.395),(3.211,3.228)][[0,1,4,6].index(j)]
        roofbase(b,m,w,d)
        rim_slab(b,tiles,5.873,5.873,w,d,.115,.076)
        rim(b,w+.137,d+.137,.174,.169,.07,m)
        for n in range(14):
            x=(n-6.5)*.408
            t=d/2+.09 if abs(x)<w/2+.11 else 0
            for s in (-1,1):b.box(m,x,s*(2.92+t)/2,.207,.027,2.914-t,.032,-.004)
        if j in (0,1):
            if j==0:
                with b.at(az=pi/2):
                    for s in [-1,1]:
                        slope(b,'RoofGlass',s*(d/2+.066),.338,0,.758,-w/2-.068,w/2+.068,.02,False)
                        for k in range(10):
                            y=(-.5+k/9)*(w+.104)
                            b.beam(m,(s*(d/2+.07),y,.352),(0,y,.778),.064,.057,.004)
                    b.rod('Brass',(0,-w*.5-.054,.777),(0,w*.5+.054,.777),.033,11)
                    for s in [-1,1]:
                        b.profile('SmokedGlass',[(-d/2,.337),(d/2,.337),(0,.75)],s*w/2-.02,s*w/2+.02)
            else:
                b.box('RoofGlass',0,0,.354,w+.08,d+.08,.025)
                for i in range(5):b.box(m,(i/4-.5)*(w+.061),0,.365,.046,d+.11,.066)
                for s in [-1,1]:
                    b.box(m,0,s*(d+.057)*.5,.365,w+.12,.066,.067)
                b.box('Brass',0,0,.369,w+.1,.027,.057)
        else:
            f=.788 if j==4 else .614
            rim(b,w+.122,d+.122,.332,f-.326,.029,'RoofGlass')
            for u in [-1,1]:
                for q in range(5):
                    a=(q/4-.5)*(w+.068)
                    b.box(m,a,u*(d/2+.037),(.331+f)/2,.063,.083,f-.305)
                    b.box(m,u*(w/2+.037),a,(.331+f)/2,.082,.062,f-.305)
            if j==4:
                b.box('Walnut',0,0,f+.021,w+.31,w+.31,.077,-.016)
                with b.at(az=pi/4):
                    b.turn(tiles,0,0,[(f+.042,(w+.368)*.707),(f+.702,.052)],4)
                    b.oval('Brass',0,0,f+.754,.081,.081,.086)
            else:
                for x in (-.923,0,.923):
                    for s in (-1,1):b.box(tiles,x,s*1.541,.681,.038,.26,.151)
                b.box(tiles,0,0,.672,w+.414,d+.414,.124,-.027)
                for k in range(9):b.box(m,(k-4)*.391,0,.737,.034,3.561,.031,-.005)
    elif j in (2,3):
        roofbase(b,m)
        # Ridge running along the lane. The valley roof slopes toward a central drain.
        with b.at(az=pi/2):
            e,r=(.223,1.114) if j==2 else (.741,.263)
            for s in (-1,1):
                slope(b,tiles,s*2.979,e,0,r,-2.989,2.989)
                b.box(m,s*2.946,(0),(.13+e)/2,.075,5.983,e-.106)
                for i in range(5):
                    x=s*2.979*(i+.5)/5
                    if j==2:b.box(m,x,0,e+.058+(r-e)*(1-abs(x)/2.979),.039,5.962,.039,-.005)
                y=s*2.981
                b.profile('Twill',[(-2.96,.113),(2.96,.113),(2.96,e+.012),(0,r+.012),(-2.96,e+.012)],y-.014,y+.014)
            b.rod(m,(0,-2.994,r+.072),(0,2.994,r+.072),.058,12)
    elif j==5:
        roofbase(b,m,5.704,5.724)
        with b.at(az=pi/2):
            for i in range(3):
                x=-2.944+i*1.962
                slope(b,'Slate',x,.206,x+1.546,.876,-2.957,2.957)
                b.box(m,x+.022,0,.174,.053,5.97,.124)
                for s in [-1,1]:b.box(m,x+.97,s*2.933,.164,1.956,.114,.132)
                slope(b,'RoofGlass',x+1.546,.876,x+1.962,.213,-2.955,2.955,.023,False)
                for j in range(10):
                    y=-2.926+j*.65
                    b.beam(m,(x+1.546,y,.893),(x+1.962,y,.228),.052,.052,.006)
                for s in [-1,1]:
                    b.profile('DenimWash',[(x,.081),(x+1.962,.081),(x+1.962,.237),(x+1.546,.904),(x,.226)],2.969*s-.011,2.969*s+.011)
                b.rod(m,(x+1.546,-2.964,.903),(x+1.546,2.964,.903),.038,11)
    else:
        roofbase(b,m)
        b.box('Slate',0,0,.152,5.86,5.86,.073)
        for i in range(11):b.box('Ridge',0,(i-5)*.493,.201,5.831,.044,.035)
        for s in (-1,1):
            with b.at(x=s*1.581):
                b.box('Walnut',0,0,.246,1.866,4.356,.132,-.021)
                for i in range(18):
                    x=.551*cos(i*pi)+.07*sin(i*.7)
                    y=(i//2-4)*.463+.092*(i%2)
                    b.oval(('Vine','Fennel','Lichen','Agave')[i%4],x,y,.34,.338,.281,.142,10,5)
                for i in range(7):b.oval(('Dill','Vine')[i%2],0,(i-3)*.562,.358,.378,.39,.203,11,6)


for j in range(8):
    putkit(CLOSURES[j],'Front','South wall for '+TITLES[j+1]+'. The clear door opening faces the aisle.',doorwall,j,anchor=ROOM_ANCHOR,lot=(6,6))
    putkit(TOPS[j],'Roof','Removable roof for '+TITLES[j+1]+'. Also fits every other room.',lid,j,anchor=ROOF_ANCHOR,lot=(6,6))
EAST=putkit('East-Closure','Wing','Plain full-height east wall with a skirting board and a cornice.',eastwall,anchor=ROOM_ANCHOR,lot=(6,6))
LEAF=putkit('Quiet-Door','Door','Optional closed door with handles. Fits all eight room fronts.',doorleaf,anchor='Door centre on floor | X 1.817, Y -2.91')
def complete(j,rows=True,roof=True,door=False):
    scene=list(RECORDS[THEMES[j]]) if rows else [rec(BOXES[j])]
    scene.extend([rec(EAST),rec(CLOSURES[j])])
    if roof:scene.append(rec(TOPS[j],z=WALLH))
    if door:scene.append(rec(LEAF,DOOR,-2.91))
    return scene

