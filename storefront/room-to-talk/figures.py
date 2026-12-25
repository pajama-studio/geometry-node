from portrait import *
def clothes(b,j):
    name,c,accent,legs,shoe,hair,cut,az,gest,standing,F=CAST[j]
    skin=hue(j)
    h=.279 if standing else 0
    for t in (-1,1):
        step=.052*sin(j+t*1.3)
        fy=(-.038+step if standing else -.503+step*.437)
        x=t*(.133+.019*cos(j*3.157+t*.61))
        with b.at(x,fy,0,az=.123*t):
            pad(b,'WalnutShade' if shoe!='Walnut' else 'Ironwork',0,-.047,.019,.171,.28,.038,.072,.013)
            pad(b,shoe,0,-.047,.061,.165,.277,.082,.071,.035)
            b.oval(shoe,0,-.011,.091,.081,.107,.052,13,7)
            if j%3==0:
                b.box('Brass',0,-.091,.127,.077,.018,.012,-.003)
            else:
                for m in range(3):
                    b.rod('Twill',(-.041,-.104+.022*m,.108+.009*m),(.041,-.104+.022*m,.108+.009*m),.005,6)
        b.rod(accent,(x,fy,.105),(x,fy,.245),.052)
        if standing:
            b.pipe(legs,[(x,fy,.191),(x,fy*.92,.255),(t*.12,fy*.61-.025,.486),(t*.106,.001,.722),(t*.102,.002,.898)],[.078,.079,.091,.098,.105],15)
        else:
            b.pipe(legs,[(x,fy,.176),(x,fy,.28),(t*.113,-.492,.491),(t*.103,-.468,.556)],[.076,.082,.09,.09],14)
            with b.at(t*.102,-.203,.555):
                pad(b,legs,0,0,0,.204,.691,.20,.092,.089)
        disc(b,legs,x,fy,.161 if not standing else .174,.084,.039,16)
    if not standing:pad(b,legs,0,.022,.551,.41,.296,.192,.107,.054)
    with b.at(z=h):
        b.rod(skin,(0,.017,.973),(0,-.021,1.17),.096,17)
        width=.211+.016*sin(j*1.92)
        body(b,c,[(.58,.189,.141,.007),(.611,.214,.164,.003),(.695,width,.151),(.839,width-.012,.147,-.022),(.939,.223,.153,-.026),(.989,.208,.137,-.021),(1.034,.133,.112,-.016),(1.053,.093,.085,-.013)],23)
        rib(b,accent,.628,.211,.158,.008)
        if j in (0,3,6,7,11,16,20,21,22,23):
            b.profile(accent,[(-.104,1.006),(.104,1.006),(.041,.859),(0,.78),(-.041,.859)],-.18,-.108)
            for s in (-1,1):
                b.pipe(c,[(s*.082,-.115,1.026),(s*.127,-.14,.966),(s*.07,-.18,.885),(0,-.174,.765)],[.021,.026,.019,.016],10)
            for i in range(3):
                z=.675+.055*i
                b.rod('Brass',(0,-.14,z),(0,-.164-i*.007,z),.005)
                b.oval('Brass',0,-.164-i*.007,z,.011,.006,.011)
            if j in (3,6,11,22):
                b.pipe('Gold',[(-.091,-.108,1.021),(-.056,-.188,.948),(0,-.19,.909),(.056,-.188,.948),(.091,-.108,1.021)],.004)
                b.oval('Gold',0,-.192,.894,.016,.005,.024)
        elif j==15:
            b.profile('Twill',[(-.094,1.002),(.094,1.002),(.176,.601),(-.176,.601)],-.18,-.127)
            b.box('Maple',0,-.191,.733,.18,.024,.13,-.008)
            for k in range(4):b.oval(('WoolRose','Cypress','Saffron','Storm')[k],.063-.033*k,-.208,.723+.03*sin(k*5),.011,.004,.016)
        elif j in (1,9,17):
            for z in (1.021,1.057):rib(b,accent,z,.143,.146,.027,-.016)
            b.pipe(accent,[(-.102,-.104,1.056),(-.077,-.194,.937),(-.032,-.19,.734)],[.048,.054,.05])
            for i in range(5):b.rod(accent,(-.065+i*.018,-.19,.75),(-.06+i*.018,-.19,.69),.004,6)
        else:
            rib(b,accent,1.033,.121,.11,.019,-.014)
            if j in (4,13,14,18,19):
                for i in range(3 if j!=4 else 1):
                    rib(b,accent,.709+i*.061,width-.001-.003*i,.153,.012,-.009-.007*i)
            if j in (10,12):
                b.oval(c,0,.1,1,.195,.1,.081)
                for s in (-1,1):
                    b.rod(accent,(s*.063,-.144,1.002),(s*.041,-.185,.871+.021*s),.006)
                    b.oval('Brass',s*.041,-.185,.871+.021*s,.009,.009,.015)
    with b.section('Sleeves'):
      for s in (-1,1):
        e,w=map(Vector,POSES[j][(s+1)//2][:2])
        u=(w-e).normalized()
        a=Vector((s*.181,-.003,.946+h))
        b.oval(c,*a,.085,.09,.089,14,8)
        b.pipe(c,[a,a.lerp(e,.25),a.lerp(e,.66),a.lerp(e,.88),e,e+u*.039],[.085,.089,.08,.074,.073,.067],14)
        b.pipe(c,[e-u*.003,e+.039*u,e+.067*u,e+.091*u],[.071,.079,.072,.049],14)
        b.pipe(accent,[e+.044*u,e+.068*u],[.08,.078],14)
        hand(b,j,s,skin)
def held(b,j,s,g):
    e,w,u,n,kind=POSES[j][(s+1)//2]
    y=Vector(u).normalized()
    k=HAND_SIZE[j]
    if g in 'nbm':
        z=(Vector(n)-y*y.dot(Vector(n))).normalized()
        axis=y.cross(z)*(-s)
        if axis.z<0:axis=-axis
        center=Vector(w)+k*(y*.091+z*.031)
        with b.section('Held tool'):
            r=.01252*k
            c={'b':'Maple','n':'Petrol','m':'Iron'}[g]
            b.rod(c,center-axis*.102,center+axis*.129,r,14)
            b.rod('Brass',center+axis*.091,center+axis*.098,r+.001,14)
            if g=='n':
                b.pipe('Birch',[center-axis*.101,center-axis*.124],[r,.002],12)
                b.rod('Ink',center-axis*.123,center-axis*.129,.002)
                b.rod('Terra',center+axis*.12,center+axis*.139,r)
            if g=='b':
                b.pipe('Walnut',[center+axis*.105,center+axis*.141,center+axis*.186],[r,.019,.003],12)
                b.rod('Pewter',center+axis*.098,center+axis*.126,r+.003)
            if g=='m':
                b.oval('Inkwood',*(center+axis*.159),.05,.05,.068,16,9)
                b.rod('Pewter',center+axis*.091,center+axis*.106,r+.012)
    if g in 'tp':
        p=Vector(w)+y*(.093*k)
        inv=b.matrix.inverted()
        coords=[inv@v for v in b.layers['Left hand' if s==1 else 'Right hand'][0]]
        if g=='p' and j==13:
            p.z=max(v.z for v in coords if abs(v.x-p.x)<.039 and abs(v.y-p.y)<.039)-.0019
        elif g=='p':p.z=max(v.z for v in coords if hypot(v.x-p.x,v.y-p.y)<.098)-.001
        else:p.z=max(v.z for v in coords if abs(v.x-p.x+s*.032)<.136 and abs(v.y-p.y)<.089)-.001
        with b.section('Palm prop'),b.at(p.x,p.y,p.z):
            if g=='p' and j!=13:teacup(b,'Ivory' if j==5 else 'Glaze',s,.077,True,'Coffee')
            elif g=='p':
                for i in range(3):
                    b.box(('Pimento','Tusk','Glaze')[i],0,0,.048+i*.091,.103,.102,.092,-.009)
            else:
                c='Cherrywood' if j!=1 else 'Lido'
                b.box(c,-s*.032,0,.008,.279,.184,.016,-.005)
                b.box('Ivory',-s*.032,0,.022,.265,.175,.018,-.003)
                b.box('Brass',-.142*s,0,.033,.02,.085,.007,-.002)
                for i in range(5):
                    with b.at(0,-.052+i*.022,.031):
                        b.rod('Tweed',(-.073,0,0),(.043+.033*cos(i),0,0),.0011,5)
                if j==1:b.box('Lido',-s*.032,0,.036,.28,.181,.006,-.002)

def figure(b,j):
    name,c,accent,legs,shoe,hair,cut,az,gest,standing,F=CAST[j]
    with b.at(matrix=Matrix.Diagonal((F,F,F,1.))):
        with b.section('Wardrobe'):clothes(b,j)
        tilt=(-.018 if j in (4,8,12,14,20) else .098 if j in (1,3,10,13,15,16) else .046)
        with b.section('Portrait'),b.at(0,-.042,1.247+(.279 if standing else 0),az=radians(az),rx=tilt,ry=.057*sin(2.1*j)):
            head(b,j)
        for s in (-1,1):held(b,j,s,gest[(s+1)//2])
def person(s,k,p,detail):
    j=(THEMES.index(s.id))*3+k
    return s.piece(ACTORS[j],'People',detail,figure,p,j,anchor='Feet at floor' if CAST[j][9] else 'Seat centre projected to floor | 455 mm seat')

