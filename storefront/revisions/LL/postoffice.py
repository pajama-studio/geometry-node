"""Parcel Post. Quoined postal hall and service objects."""
from joinery import *
PALETTE.update(PostRed='C63829',PostScarlet='E14333',RoyalMail='932C22',LetterBlue='364B68',
    Envelope='F4DABB',RoseStamp='D78170',AirMail='5B8594',DoveGrey='838890',PostCap='253C49')
def mansard(b,w,d,z,h,inset=1.07,top=.324,wall='Slate',seam='Ridge'):
    # Lower pitch and two diagonal rolls finish at the same circular corner.
    s=.214
    with b.section('Roof'):
        b.box(seam,w/2,d/2,z-.065,w-.382,d-.382,.158,.026)
        for x,y,a,l in sides(w,d):
            with b.at(x,y,0,a):
                pts=[(s,s,z),(l-s,s,z),(l-inset,inset,z+h),(inset,inset,z+h)]
                b.loft(wall,[[(u,v,k+shift) for u,v,k in pts] for shift in (-.121,.0)])
                b.rod(seam,pts[0],pts[3],.076,9)
                b.rod('Zinc',pts[2],pts[3],.079,10)
                num=round((l-2*s)/.539)
                for j in range(1,num):
                    u=s+(l-2*s)*j/num
                    stop=min((u-s)/(inset-s),(l-s-u)/(inset-s),1)
                    b.rod(seam,(u,s,z),(u,s+(inset-s)*stop,z+h*stop),.023,7)
                for j in range(1,6):
                    v=s+(inset-s)*j/6
                    b.box('Shingle',l*.5,v,z+h*j/6,l-2*v,.049,.027)
        with b.at(inset-.062,inset-.062,z+h-.038):
            ww=w-2*inset+.124;dd=d-2*inset+.124
            cap(b,ww,dd,.052,.052+top,'Zinc','Pitch',.029,ridge=min(ww*.431,dd*.459))
def roof_roundel(b,x,y,z,width,angle=0):
    with b.at(x,y,z,angle):
        with b.at(0,0,0,rx=pi/2):
            r=width*.5
            b.turn('Pitch',0,0,[(-.577,r*.963),(-.044,r),(.011,r*.954)],20)
            b.turn('Soot',0,0,[(0,r*.87),(.065,r*.87)],20)
            b.band('BathStone',0,0,.015,r*.95,.058,21,6)
            b.band('Brass',0,0,.056,r*.865,.027,21,6)
        for i in range(-3,4):
            dz=i*r*.204
            b.box('Mint',0,-.069,dz,2*sqrt((r*.856)**2-dz**2),.037,.032)
        b.box('Cornice',0,.147,-r-.041,width*1.23,.52,.092,-.012)
def envelope_face(b,x,y,z,w=.43,h=.291,body='Envelope',line='Bronze',stamp=True):
    b.box(body,x,y+.009,z,w,.048,h,.005)
    for s in (-1,1):
        b.beam(line,(x+s*w*.489,y-.016,z+h*.458),(x,y-.016,z-h*.135),.017,.014)
        b.beam(line,(x+s*w*.489,y-.016,z-h*.452),(x+s*w*.093,y-.016,z-h*.033),.013,.013)
    if stamp:b.box('RoseStamp',x+w*.346,y-.018,z+h*.233,w*.149,.016,h*.245)
@postal('Parcel-Post','Building','Sorting hall with a rolled mansard, louvred roundels, a stone portico and glazed parcel entrance.',(9,9),
        ((2.478,3.488,2.959,183),(6.515,3.479,2.959,181),(4.497,6.44,3.021,244)))
def post_hall(b):
    w,d,h=9,9,4.385
    west=[win(2.103,1.503,1.215,2.931,.248),door(4.489,1.659,2.72,.425,True),win(6.911,1.506,1.215,2.931,.248)]
    front=[win(2.075,1.693,.937,2.659,.568,3),door(4.503,1.989,2.652,.592),win(6.925,1.693,.937,2.659,.568,3)]
    east=[win(j,1.185,1.254,2.902,.166) for j in (1.662,3.521,5.456,7.338)]
    rear=[win(1.883,1.37,1.482,2.95,.252),gap(4.205,2.27,2.805,.259),win(6.816,2.056,1.293,2.872,.297,3)]
    shell(b,w,d,h,[front,east,rear,west],('Mortar','clinker','LetterBlue','BathStone'),'green')
    with b.section('Front'):
        for u in (1.005,7.995):
            drain(b,u,h,'Zinc')
        for u in (3.197,5.803):
            b.box('DeepStone',u,.366,.071,.46,.43,.142,-.011)
            b.box('Portland',u,.366,.402,.412,.39,.564,.023)
            b.box('Cornice',u,.366,.659,.425,.417,.102,-.012)
            b.turn('BathStone',u,.366,[(.656,.178),(.778,.176),(.86,.139),(3.163,.113),(3.243,.157),(3.287,.163)],12)
            b.band('Cornice',u,.366,.822,.153,.026,14)
            b.box('Cornice',u,.366,3.297,.375,.401,.129,.009)
            b.box('BathStone',u,.366,3.393,.456,.48,.077,.014)
        b.box('BathStone',4.5,.355,3.496,3.326,.515,.136,.016)
        b.profile('Cornice',[(2.842,3.556),(6.158,3.556),(4.5,4.525)],.111,.532)
        b.profile('RoyalMail',[(3.217,3.649),(5.783,3.649),(4.5,4.378)],.084,.229)
        for s in (-1,1):
            b.beam('Portland',(4.5+s*1.653,.121,3.598),(4.5,.121,4.552),.116,.17)
            for j in range(3):
                b.box('LeafGold',4.5+s*(.554-.062*j),.06,3.805+.085*j,.336-.086*j,.067,.035,.004)
        envelope_face(b,4.5,.058,3.924,.671,.412,'LeafGold','RoyalMail',False)
        for x,t in [(1.951,'PARCEL'),(7.069,'POST')]:
            sash_sign(b,t,x,1.728,3.735,'LetterBlue','Cream','LeafGold',.371,.513)
            lamp_on_wall(b,x+.735 if x<4.5 else x-.735,3.078,'Iron')
        with b.at(9,9,0,pi):
            for x in (2.804,5.596):lamp_on_wall(b,x,2.66,'Pitch')
            glass_marquee(b,4.222,3.269,3.273,.118,.58,(2.869,5.595),'LetterBlue')
            sash_sign(b,'SORTING',4.232,2.3,3.802,'LetterBlue','Bone','Brass')
        for x,y,a,l in sides(w,d)[1:2]+sides(w,d)[3:]:
            with b.at(x,y,0,a):
                for u in (1.019,7.981):drain(b,u,h,'Zinc')
                for j in range(17):b.box('Cornice',1.014+.436*j,.428,4.098,.117,.171,.149,.006)
    z=h+.083
    mansard(b,w,d,z,1.834,1.011,.515)
    with b.section('Roof'):
        for x,y,a,l in sides(w,d):
            with b.at(x,y,0,a):
                for u in (1.962,4.5,7.038) if x<.3 and y<.3 else (2.613,6.387):
                    roof_roundel(b,u,.256,z+.84,.782)
        for x in (1.016,7.984):
            for y in (1.016,7.984):spire(b,x,y,z+1.803)
        for x,y in [(2.242,6.421),(6.748,6.421)]:
            b.box('Russet',x,y,z+2.293,.864,.684,1.186,.02)
            b.box('BathStone',x,y,z+2.803,.998,.791,.176,-.019)
            for s in (-1,1):
                b.turn('RedClay',x+s*.195,y,[(z+2.866,.172),(z+3.121,.13),(z+3.162,.157),(z+3.241,.157)],10)
                b.turn('Soot',x+s*.195,y,[(z+3.227,.102),(z+3.245,.103)],10)
@postal('Letter-Pillar','Street','Cast pillar box with a collection plate, envelope crest and brass lock.')
def red_post(b):
    b.turn('Iron',0,0,[(0,.315),(.055,.315),(.112,.289),(.299,.281),(.342,.299),(.364,.297)],20)
    b.turn('PostRed',0,0,[(.333,.277),(.423,.278),(1.195,.269),(1.267,.296),(1.332,.295)],20)
    b.turn('PostScarlet',0,0,[(1.297,.305),(1.334,.367),(1.411,.37),(1.447,.332),(1.496,.239),(1.535,.062)],20)
    b.band('RoyalMail',0,0,.41,.278,.019,18)
    b.band('LeafGold',0,0,1.259,.292,.009,20)
    b.box('RoyalMail',0,-.26,.866,.306,.067,.702,-.026)
    b.box('PostRed',0,-.292,.847,.274,.026,.607,-.01)
    b.box('Ink',0,-.301,1.123,.323,.038,.075,.007)
    b.box('PostScarlet',0,-.302,1.178,.385,.144,.045,-.014)
    label_plate(b,'POST',0,-.314,.926,.233,.099,'Cream','Ink',.511)
    envelope_face(b,0,-.309,.791,.145,.091,'LeafGold','RoyalMail',False)
    b.box('Brass',0,-.315,.641,.041,.03,.056,.003)
    b.box('Ink',0,-.331,.64,.012,.008,.014)
