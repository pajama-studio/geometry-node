"""Physical sash, trim, inner lining and brickwork."""
from goods import *
Z=.06
wall=.445
inner=.658
SIDENAMES=('Street','Right','Rear','Left')
def walls(h):
    return [(0,0,0,h.w),(h.w,0,pi/2,h.d),(h.w,h.d,pi,h.w),(0,h.d,-pi/2,h.d)]
def pier(b,h,i,a,d,lo,hi):
    if hi-lo<.006 or d-a<.006:return
    b.block(h.wall,a,d,wall,inner,lo,hi)
    # Inner plaster backing, skirting and kick rail end at the openings.
    b.block('Wash' if h.style!='pier' else 'Plaster',a+.001,d-.001,inner-.008,inner+.009,lo,hi)
    if lo<.15 and hi>.28:
        b.block(h.belt,a,d,.401,.671,.081,.217)
        b.block(h.cill,a,d,.377,.464,.217,.271,.004)
        b.block(h.belt,a,d,.414,.489,.268,.341,.005)
        if h.style=='bond':
            b.block('Garage',a,d,.423,.449,.337,min(.674,hi))
            b.block('Patina',a,d,.406,.448,.636,min(.692,hi))
    if h.style=='lap':
        for j in range(14):
            z=.328+j*.206
            if lo+.01<z<hi-.009:b.block('ClayTile',a+.003,d-.003,.43,.453,z-.009,z+.008)
    if h.style=='panel':
        if lo<.12 and hi>.43:
            b.block('BayGreen',a,d,.415,.448,.318,min(.822,hi))
            for j in range(max(1,int((d-a)/.17))):
                b.box('Rail',a+.068+j*.17,.411,.556,.022,.031,.457,.003)
            b.block('Rail',a,d,.405,.448,.764,.814)
    if h.style=='bond':
        # Stagger the reveals. Only the weather side is dressed in brick.
        for j in range(4,round(h.h/.177)):
            z=.032+j*.177
            lo1=max(lo,z+.004)
            hi1=min(hi,z+.168)
            if hi1-lo1<.051:continue
            for k in range(-1,34):
                left=k*.38+(j%2)*.19
                a1=max(a+.003,left+.006);d1=min(d-.003,left+.374)
                if d1-a1<.048:continue
                if (k+2*j)%7==2 or (k+3*j)%13==1 or j in (4,15,16,17):
                    b.block(('RedBrick','BrownBrick','AshBrick','Paprika','LightBrick')[(j+5*k+i)%5],a1,d1,.432,.45,lo1,hi1,.006)
    if h.style=='pier':
        b.block('Plaster',a,d,.434,.446,lo,hi)
        if lo<.12 and hi>.55:
            b.block('PaintBoard',a,d,.424,.447,.332,min(.877,hi))
            b.block('BlueTile',a,d,.416,.445,.727,.763)
    if d-a>1.12 and lo>.77 and hi>2.89:
        b.block(h.line,a,d,.404,.45,hi-.129,hi-.054)
def window(b,h,x,w,z0,z1,i,cols=2,high=False):
    # Glass sits inside a physical opening. The sash has an interior bead as well.
    hh=z1-z0;mid=(z1+z0)*.5
    with b.section('Glazing'):
        b.box('Pane',x,.535,mid,w-.063,.009,hh-.068)
    with b.section(SIDENAMES[i]+' trim'):
        for s in (-1,1):
            xx=x+s*(w*.5-.036)
            b.box(h.line,xx,.526,mid,.109,.233,hh+.011,.005)
            b.box(h.sash,xx-s*.062,.513,mid,.056,.112,hh-.067,.006)
            b.box(h.line,x+s*(w*.5+.018),.406,mid,.103,.089,hh+.062,.009)
            b.box(h.belt if i else h.cill,xx,.667,mid,.113,.048,hh+.094,.004)
            z=mid+s*(hh*.5-.029)
            b.box(h.line,x,.522,z,w+.051,.193,.093,.006)
            b.box(h.sash,x,.504,z-.048*s,w-.105,.083,.054,.003)
            b.box(h.line,x,.424,z+.046*s,w+.193,.107,.117,.005)
            b.box(h.belt,x,.659,z,w+.139,.062,.139,.007)
        cross=z0+hh*(.682 if not high else .52)
        if hh>1.21:b.box(h.sash,x,.523,cross,w-.113,.077,.044,.003)
        for j in range(1,cols):
            xx=x+w*(j/cols-.5)
            b.box(h.sash,xx,.517,mid,.042 if not high else .037,.082,hh-.11,.004)
        b.box(h.cill,x,.404,z0-.053,w+.294,.321,.095,-.013)
        b.box(h.line,x,.67,z0-.045,w+.197,.144,.085,.005)
        if i==0 or h.style=='bond':
            b.box(h.cill,x,.389,z1+.111,w+.321,.22,.112,-.009)
            if h.style=='bond':
                for s in (-1,1):b.box('Calcite',x+s*(w/2-.07),.385,z0-.159,.159,.119,.165,-.012)
        if i==0 and h.style=='panel':
            for s in (-1,1):
                b.box('Gold',x+s*w*.37,.286,z0-.05,.094,.132,.05,.009)
