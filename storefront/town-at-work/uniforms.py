"""Fitted miniature work clothes and a family of standard shoulder and ankle connections."""
from core import *
import tailoring as cut
from directory import dyes
PALETTE.update(MarineBlue='2B4F65',DarkLinen='494439',Sunset='E5A647',Russet='9D4424',
    ReedGold='DBBD6C',ApronString='EDD3AD',Laces='F6EBD5',Embroidery='F6E9C7',DuckEgg='ACCCC3',
    Rubber='30393A',PeachTrim='E48C68',Buff='D0B28E',Ribbon='BD5351',Clean='F6F5E7',MossThread='53774C')
def profile_at(seq,z):
    for a,c in zip(seq,seq[1:]):
        if z<=c[0]:
            f=min(1,max(0,(z-a[0])/(c[0]-a[0])))
            return tuple(x+(y-x)*f for x,y in zip(a[1:],c[1:]))
    return seq[-1][1:]
def foot(b,x,y,s,shoe,trim,kind,seed):
    with b.at(x,y,0,az=s*(.106+.041*sin(seed))):
        # An asymmetric shoe last with a gently turned-up toe.
        def rim(z,w,d,cy,turn):
            result=[]
            for i in range(20):
                t=i*TAU/20
                u=cut.sc(cos(t),.838)
                v=cut.sc(sin(t),.817)
                fit=w*(.951-.104*v)
                result.append((u*fit-s*.009*max(0,-v),cy+v*d,z+turn*max(0,-v)**4))
            return result
        sole='Tusk' if kind=='sneaker' else 'Rubber'
        b.loft(sole,[rim(*r) for r in [(0,.078,.139,-.039,.011),(.006,.086,.144,-.039,.013),(.023,.089,.148,-.039,.014),(.032,.087,.145,-.039,.015),(.034,.082,.144,-.039,.016)]],True)
        upper=[rim(*r) for r in [(.024,.085,.143,-.039,.014),(.04,.087,.144,-.039,.013),(.069,.084,.139,-.039,.012),(.09,.079,.124,-.033,.009),(.105,.074,.105,-.024,.0)]]
        if kind in ('boot','deck'):
            for z,w,d,cy in [(.116,.073,.089,-.01),(.126,.072,.078,-.003),(.142,.069,.073,0),(.174,.066,.074,0),(.19,.063,.068,0)]:
                upper.append([(w*u,cy+d*v,z) for u,v in ring(20)])
        else:upper.extend(rim(*r) for r in [(.124,.068,.077,-.009,.0),(.137,.065,.068,0,0),(.147,.059,.060,0,0)])
        b.loft(shoe,upper,True)
        if kind in ('boot','deck'):
            rib(b,'Leather' if kind=='boot' else trim,.136,.069,.075,.006)
            if kind=='boot':
                for t in (-1,1):b.oval('Brass',.071*t,-.024,.118,.006,.007,.008,9,5)
        elif kind=='loafer':
            b.pipe(shoe,[(-.061,-.076,.092),(-.049,-.089,.103),(0,-.093,.12),(.049,-.089,.103),(.061,-.076,.092)],.011,9)
            b.box('Brass',0,-.096,.124,.046,.022,.008,-.0025)
        else:
            for i in range(3):
                u=.038-.002*i;v=-.115+.018*i;h=.094+.008*i
                b.pipe('Laces',[(-u,v,h-.004),(-u*.55,v+.005,h+.012),(u*.56,v-.004,h+.013),(u,v,h-.004)],.0048,6)
        body(b,trim,[(.117,.052,.051),(.14,.059,.056),(.182,.056,.057),(.225,.049,.049)],14)
def legwear(b,p):
    coat,lining,trim,trousers,shoe=dyes[p.palette]
    mode='boot' if p.outfit in ('utility','ranger','overalls','rescue','peacoat') else 'deck' if p.outfit in ('bib','apron','sailor') else 'loafer' if p.outfit in ('cardigan','jacket','uniform','waistcoat') else 'sneaker'
    with b.section('Trousers'):cut.trousers(b,trousers,p.id,True)
    with b.section('Shoes'):
        for s in (-1,1):foot(b,*cut.stirrup(p.id,s,True),s,shoe,lining,mode,p.id)
def uniform(b,p):
    c,lining,thread,legs,shoe=dyes[p.palette]
    j=p.id;style=p.outfit
    apron=style in ('bib','apron','overalls')
    long=style in ('lab','smock','peacoat','tunic','cardigan')
    structured=style in ('uniform','jacket','peacoat','waistcoat','chef','ranger','lab')
    lower=.728 if style in ('peacoat','lab') else .78 if long else .834
    width=.207+.008*sin(j*.87)
    hem=.233 if long else .223
    seq=[(lower,.192,.14,0),(lower+.009,hem-.005,.163,0),(lower+.026,hem,.165,0),(lower+.052,hem-.001,.164,0),
        (.942,width+.003,.155,-.002),(1.044,width,.151,-.011),(1.159,.22,.149,-.019),(1.217,.23,.15,-.022),
        (1.247,.214,.147,-.023),(1.286,.173,.122,-.019),(1.311,.117,.108,-.013),(1.321,.088,.088,-.01)]
    bands=[(lower+.018,lower+.044,lining if style in ('smock','sailor','track','utility','tunic','ranger','waistcoat') else c)]
    if style=='rescue':
        bands+=[(.919,.948,'Ivory'),(.948,.96,thread),(1.127,1.14,thread),(1.14,1.166,'Ivory')]
    elif style=='sailor':bands+=[(.92+i*.055,.942+i*.055,lining) for i in range(6)]
    elif style=='track':bands+=[(1.128,1.171,lining),(1.175,1.195,thread)]
    elif style=='tunic':bands+=[(.89,.903,thread),(.917,.929,lining)]
    elif style=='smock':bands+=[(.867,.881,thread)]
    elif style=='overalls':bands+=[(.904,.933,thread)]
    elif style=='cardigan':bands+=[(lower+.012,lower+.048,lining)]
    knots=sorted(set([a[0] for a in seq]+[z for a,d,m in bands for z in (a,d)]))
    f=cut.Fabric()
    previous=None
    for index,z in enumerate(knots):
        rx,ry,cy=profile_at(seq,z)
        ring0=[]
        for i in range(28):
            t=TAU*i/28
            ripple=(.0031 if not structured else .0016)*sin(5*t+.42*j)*max(0.,1-(z-lower)/.252)
            ring0.append(((rx+ripple)*cut.sc(cos(t),.961),cy+(ry+ripple)*cut.sc(sin(t),.955),z+.0038*sin(3*t+.6*j)*max(0.,1-(z-lower)/.19)))
        row=f.row(ring0)
        if previous is None:f.patch(row,c)
        else:
            test=(knots[index-1]+z)*.5
            colour=next((mat for a,d,mat in bands if a<=test<=d),c)
            f.bridge(previous,row,colour)
        previous=row
    f.patch(previous,c)
    f.finish(b)
    def front(x,z,extra=0):
        a,d,y=profile_at(seq,z)
        if apron and z<.98:
            t=max(0.,min(1.,(.979-z)/.074))
            a=(1-t)*a+t*.239
            d=(1-t)*d+t*.172
            y=(1-t)*y-t*.002
        return x,y-d*max(.025,1-(min(1,abs(x/a)))**2.081)**.483-extra,z
    def strip(m,rows,height=.009,offset=.003,n=9):
        # Matched quads and end strips. Back of a patch sits in the cloth.
        points=[];faces=[]
        for z,left,right in rows:
            for layer in (offset+height,offset-.006):
                for i in range(n):points.append(front(left+(right-left)*i/(n-1),z,layer))
        def at(a,s,i):return a*n*2+s*n+i
        for a in range(len(rows)-1):
            for i in range(n-1):
                for s in (0,1):
                    q=[at(a,s,i),at(a,s,i+1),at(a+1,s,i+1),at(a+1,s,i)]
                    faces.append(q if s==0 else q[::-1])
            for i in (0,n-1):
                q=[at(a,0,i),at(a+1,0,i),at(a+1,1,i),at(a,1,i)]
                faces.append(q if i==0 else q[::-1])
        for a in (0,len(rows)-1):
            for i in range(n-1):
                q=[at(a,0,i),at(a,1,i),at(a,1,i+1),at(a,0,i+1)]
                faces.append(q if a==0 else q[::-1])
        b.geometry(m,points,faces,True)
    def piping(m,coords,sz,off=0):
        b.pipe(m,[front(x,z,off) for x,z in coords],sz,8)
    def snap(x,z,m,off=.006,r=.009):
        b.rod(m,front(x,z,-.007),front(x,z,off),r*.45,7)
        b.oval(m,*front(x,z,off),r,.008,r,10,6)
    def patch_pocket(x,z,width,h,paint,off=.001,flap=False):
        a=x-width*.5;d=x+width*.5
        strip(paint,[(z,a+.015,d-.015),(z+.015,a,d),(z+h-.012,a,d),(z+h,a+.001,d-.001)],.006,off,6)
        if flap:
            strip(lining,[(z+h-.033,a+.018,d-.018),(z+h-.019,a,d),(z+h+.003,a,d)],.007,off+.006,6)
            snap(x,z+h-.013,'Brass',off+.013,.006)
        else:piping(thread,[(a+.006+(width-.012)*i/6,z+h-.01) for i in range(7)],.0035,off+.007)
    def collar(b,mat,z,rx,ry,r,cy):
        body(b,mat,[(z-.018,rx+.002,ry-.002,cy),(z-.009,rx+.012,ry+.008,cy),
           (z+.004,rx+.011,ry+.007,cy),(z+.014,rx+.004,ry+.002,cy),
           (z+.019,rx-.005,ry-.004,cy),(z+.019,.081,.079,cy),
           (z+.015,.074,.072,cy),(z+.002,.072,.071,cy)],28)
    if apron:
        work=thread if style=='bib' else c if style=='overalls' else lining
        z0=.776 if style=='overalls' else .673 if style=='apron' else .733
        a=.183 if style=='overalls' else .199
        # The apron has a free flared hem below the shirt.
        strip(work,[(z0,-a+.011,a-.011),(z0+.023,-a,a),(.83,-a+.003,a-.003),(.883,-.19,.19),(.905,-.184,.184),(.94,-.174,.174),
              (.977,-.152,.152),(1.036,-.132,.132),(1.177,-.106,.106),(1.212,-.106,.106)],.013,.011,16)
        # Fit the entire strap to the curved back and attach it to a woven waist band.
        # The visible ends meet reinforced tabs, even on the widest shirt.
        belt_z=.997
        waistband=[]
        for i in range(39):
            t=-.968+(pi+1.936)*i/38
            row=[]
            for dz,extra in [(-.017,-.003),(-.017,.012),(-.012,.016),(.012,.016),(.017,.012),(.017,-.003)]:
                rx,ry,cy=profile_at(seq,belt_z+dz)
                row.append(((rx+extra)*cut.sc(cos(t),.961),cy+(ry+extra)*cut.sc(sin(t),.955),belt_z+dz))
            waistband.append(row)
        b.loft(work,waistband,True)
        strap='Leather' if style=='bib' else lining
        for s in (-1,1):
            b.pipe(strap,[(s*.089,-.177,1.182),(s*.114,-.138,1.244),(s*.137,-.087,1.282),(s*.141,-.009,1.302),
                    (s*.134,.067,1.271),(s*.103,.115,1.207),(s*.047,.135,1.135),
                    (s*.012,.149+(s+1)*.004,1.089),(-s*.043,.149,1.045),(-s*.088,.137,belt_z)],.015,10)
            with b.at(-s*.088,.137,belt_z,az=.328*s):
                b.box(strap,0,0,.006,.042,.022,.044,-.006)
                b.rod('Brass',(0,.004,.001),(0,.017,.001),.008,11)
            snap(s*.088,1.191,'Brass',.024,.012)
        patch_pocket(.005,.861,.213,.138,work,.024)
        piping('ApronString',[(.032,.881),(.032,.91),(.032,.946),(.032,.976),(.032,.989)],.0031,.031)
        if style=='bib':
            piping('OchreTool',[(.067,.974),(.061,1.027),(.058,1.052)],.008,.028)
            snap(.058,1.05,'Petra',.028,.0082)
        if style=='overalls':patch_pocket(.0,1.069,.143,.10,work,.023,True)
        if style=='apron':
            b.oval('ApronString',0,.166,belt_z,.016,.015,.013,11,7)
            for s in (-1,1):
                closed(b,'ApronString',[(0,.165,belt_z),(.032*s,.175,1.019),(.054*s,.168,1.012),(.05*s,.17,.993),(.026*s,.18,.992)],.0051,8)
                b.pipe('ApronString',[(0,.166,belt_z),(.016*s,.179,.973),(.019*s,.177,.948),(.033*s,.172,.912+.018*s)],.006,7)
        collar(b,lining,1.31,.111,.107,.015,-.013)
    elif structured or style=='cardigan':
        if style=='chef':
            strip(lining,[(.871,-.099,.099),(.956,-.1,.102),(1.122,-.11,.11),(1.232,-.098,.098),(1.273,-.069,.069)],.007,.0)
            for s in (-1,1):
                for i in range(4):snap(s*.071,.948+i*.078,'WalnutShade',.009,.0105)
            collar(b,thread,1.309,.116,.106,.018,-.013)
        else:
            twin=style in ('peacoat','uniform')
            deep=style in ('cardigan','waistcoat')
            v=1.071 if deep else 1.138
            strip(lining,[(v,-.006,.006),(v+.049,-.034,.034),(1.235,-.076,.076),(1.28,-.096,.096),(1.313,-.076,.076)],.009,0)
            for s in (-1,1):
                if style=='cardigan':
                    piping(lining,[(.013*s,.823),(.013*s,.952),(.013*s,1.062),(.049*s,1.16),(.093*s,1.26),(.091*s,1.303)],.013,.001)
                else:
                    lapel=[(v,.004,.018),(v+.068,.041,.104),(1.225,.057,.144),(1.239,.071,.115),(1.254,.078,.142),(1.286,.071,.113),(1.303,.064,.083)]
                    strip(c if style in ('lab','peacoat','jacket') else thread,[(z,min(s*a,s*d),max(s*a,s*d)) for z,a,d in lapel],.012,.006,6)
            if style not in ('lab','cardigan'):
                strip(thread,[(v+.036,-.006,.006),(1.176 if deep else 1.198,-.021,.021),(1.265,-.012,.012),(1.294,-.021,.021)],.009,.011,4)
            for z in [.903,.972,1.041]+([1.11] if twin else []):
                for x in ((-.062,.062) if twin else (0,)):snap(x,z,'Brass' if style!='lab' else 'Glaze',.008,.011 if twin else .009)
            if style in ('lab','cardigan','waistcoat','peacoat'):
                for s in (-1,1):patch_pocket(s*.111,.842 if long else .886,.103,.083,c,.002)
            if style in ('lab','jacket','uniform','ranger'):
                patch_pocket(.119,1.083,.085,.088,c,.003,style in ('uniform','ranger'))
                if style=='lab':
                    piping('Lido',[(.121,1.141),(.117,1.197)],.006,.012)
                    piping('Pimento',[(.105,1.134),(.102,1.179)],.005,.011)
            if style in ('ranger','uniform'):
                for s in (-1,1):snap(.171*s,1.247,'Gold',.006,.01)
    else:
        collar(b,lining,1.306,.117,.109,.018,-.013)
        if style in ('scrubs','tunic'):
            strip(lining,[(1.172,-.004,.004),(1.228,-.044,.044),(1.28,-.08,.08),(1.309,-.079,.079)],.006,.001)
            for s in (-1,1):piping(thread,[(s*.001,1.173),(s*.044,1.232),(s*.078,1.283),(s*.079,1.304)],.008,.008)
        if style in ('rescue','utility','track'):
            piping(lining,[(0,.860),(0,.945),(0,1.043),(0,1.157),(0,1.218),(0,1.249),(0,1.281),(0,1.303)],.007,.003)
            snap(0,1.254,'Brass',.011,.009)
        if style in ('smock','scrubs','rescue','utility','tunic'):
            for s in (-1,1):patch_pocket(s*.108,.876,.107,.119,c,.002,style in ('rescue','utility'))
        if style in ('rescue','utility','scrubs'):
            strip('Ivory',[(1.051,.037,.137),(1.082,.037,.137),(1.11,.037,.137)],.005,.002,6)
            strip(thread,[(1.057,.046,.068),(1.1,.046,.068)],.004,.008,4)
            for z in (1.074,1.092):piping('Storm',[(.079,z),(.123,z)],.0028,.007)
    if p.role in ('Family Doctor','Nurse','Veterinarian'):
        stetho='Maroon' if p.role=='Family Doctor' else 'Inkwood'
        def cord(m,points,r):
            pts=list(map(Vector,points))
            path=[pts[0]]
            for i in range(len(pts)-1):
                a,u,v,d=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(len(pts)-1,i+2)]
                for t in (.333333,.666667,1):
                    path.append((u*2+(v-a)*t+(a*2-u*5+v*4-d)*t*t+(u*3-a-v*3+d)*t*t*t)*.5)
            b.pipe(m,path,r,9)
        for s in (-1,1):
            cord('Tin',[(s*.043,.128,1.248),(s*.063,.114,1.25),(s*.094,.087,1.285),(s*.126,.035,1.313),(s*.132,-.022,1.317),(s*.145,-.109,1.269)],.0065)
            b.oval(stetho,s*.043,.128,1.248,.013,.011,.011,11)
            cord(stetho,[(s*.145,-.107,1.27),(s*.149,-.154,1.225),(s*.144,-.166,1.181),(s*.09,-.185,1.095),(s*.023,-.192,1.053),(0,-.193,1.052)],.008)
            b.rod('Gold',(s*.145,-.112,1.265),(s*.146,-.124,1.255),.0094,9)
        b.oval(stetho,0,-.193,1.052,.016,.011,.016,11)
        cord(stetho,[(0,-.193,1.052),(-.009,-.191,1.014),(-.062,-.183,.995),(-.103,-.162,1.022),(-.112,-.153,1.077)],.008)
        angled_disc(b,'Pewter',(-.112,-.146,1.077),.027,.017,20)
        angled_disc(b,'Ivory',(-.112,-.161,1.077),.021,.007,20)
    if style in ('sailor','ranger','tunic'):
        for s in (-1,1):b.pipe(thread,[(s*.085,.064,1.297),(s*.138,.0,1.299),(s*.128,-.109,1.266),(s*.069,-.168,1.216),(.018*s,-.188,1.186)],.023,9)
        b.oval(thread,0,-.188,1.179,.027,.019,.029)
        for s in (-1,1):piping(thread,[(s*.012,1.17),(s*.027,1.142),(s*.057,1.091)],.014,.024)
    if style=='smock':
        for i in range(3):snap(-.025,1.081+i*.051,'Brass',.006,.009)
    if style=='track':
        b.oval(c,0,.092,1.243,.181,.103,.088,16,8)
        for s in (-1,1):b.pipe('Oatmilk',[(s*.062,-.098,1.308),(s*.051,-.17,1.24),(s*.039,-.193,1.171)],.005,7)
