"""Six independent channels for weight, sternum, gaze, cargo, fingers and a foot."""
from math import sin,cos,pi
# Time of arrival, reading the moment, release. Last four channels are offsets.
beats={
'listen':(41,64,92,-13,7,2,11),
'skip':(31,50,83,-8,4,-5,12),
'study':(46,58,90,8,-13,6,-3),
'yield':(39,55,91,-17,5,-8,5),
'peek':(37,49,82,-11,9,6,8),
'echo':(26,58,90,-7,-3,8,7),
'float':(51,60,94,-10,4,8,17),
'pass':(38,54,80,-7,-1,-9,9),
'catch':(27,44,73,2,-9,-5,7),
'tap':(31,48,78,-10,0,7,5),
'glide':(43,63,90,6,10,-5,9),
'flourish':(49,55,86,-4,-13,-11,-2),
'wait':(59,70,95,-16,-9,5,-3),
'rock':(32,44,81,11,7,-5,9),
'dodge':(25,32,68,-7,-2,11,-4),
'watch':(47,55,92,-11,3,1,10),
'double':(25,39,73,-7,5,-3,-4),
'offer':(47,58,93,-12,-8,9,5),
'bow':(46,50,84,3,8,1,4),
'tiptoe':(44,48,82,-12,7,-6,5)
}
def ease(a):
    a=max(0,min(1,a))
    return a*a*(3-2*a)
def curve(t,start,full,wait,end):
    return ease((t-start)/max(full-start,1))*ease((end-t)/max(end-wait,1))
def cue_at(card,frame):
    n=card.n
    t=frame-1
    if t<=0 or t>=96:return (0,)*6,(0,)*4
    tempo=card.timing
    arrive,stay,finish,h,g,f,k=beats[tempo]
    shift=n%5-2
    arrive+=shift;stay+=shift
    def phase(first,last=0):
        offset=max(0,first*.48)+2
        a=arrive+first;b=max(a+3,stay+first*.52)
        return curve(t,offset,a,b,min(95,finish+last))
    w=phase(-3,0)
    chest=phase(1,-1)
    head=phase(h,2)
    tool=phase(g,4)
    free=phase(f,5)
    step=curve(t,max(8,arrive-19),arrive+k,stay+min(5,k),min(90,finish-8))
    # A partial reversal before the main move, a smaller look after it.
    early=curve(t,0,7+shift,10+shift,17+shift)
    late=curve(t,stay-2,stay+12,stay+16,min(96,finish+9))
    nod=curve(t,arrive+2,arrive+9,arrive+11,arrive+18)
    echo=.46*curve(t,57,71,77,95)
    follow=sin(pi*2*(t+2)/96.)*sin(pi*t/96.)**2
    read=sin(pi*4*t/96.)*sin(pi*t/96.)**2
    direction=1 if card.eyes[2]<0 else -1
    if tempo in ('tap','double','echo','skip','rock','dodge','catch'):
        amp=.19 if tempo=='double' else .11
        tool*=1.-amp*nod
        free*=1.-1.98*amp*nod
        head*=1.-.18*late
        chest*=1.-.13*nod
        if tempo in ('double','dodge','tap','rock'):
            free=max(free,echo)
            head=max(head,echo)
            tool=max(tool,echo)
    if tempo in ('study','peek','watch','listen','wait'):
        w*=1.-.046*nod
        head*=1.-.13*nod
        tool*=1.-.09*late
    if tempo in ('flourish','glide','tiptoe','pass','offer'):
        free*=1.-.08*nod
        head*=1.-.16*late
        chest*=1.-.09*early
    yaw=direction*(early*4.5+late*10.6+2*follow)
    tilt=(2.4*follow+1.5*late)*direction
    dip=(8.5 if tempo in ('listen','bow','study','tap')else 3.0)*nod-early*3-2.2*read
    flick=((15 if tempo in ('yield','double','flourish','echo') else 6)*read-3*early)*direction
    return (w,chest,head,tool,free,step),(yaw,dip,tilt,flick)
def peak(c):return int(beats[c.timing][0]+c.n%5-2+6)
def keys(c):
    when=beats[c.timing]
    return sorted({1,97,peak(c),*range(5,97,4),*[int(t)+1 for t in when[:3]]})

