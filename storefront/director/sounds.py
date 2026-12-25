"""Sixteen four-second sound miniatures. All textures made from modal oscillators and shaped noise.
The footfalls use crossings of the animated soles measured in score_points.py.
"""
from pathlib import Path
from math import pi,sin,cos,exp,log10
import numpy as np
import os,json,hashlib,wave,sys
root=Path(os.environ['ARENA'])
work=Path(os.environ['SW'])/'two'
qa=Path(os.environ['SQA'])
dest=root/'In-Motion/Sound';dest.mkdir(exist_ok=True)
points=json.loads((qa/'Score-points.json').read_text())
assert points['source']==hashlib.sha256((root/'Duets/Duets.blend').read_bytes()).hexdigest()
FS=48000;FPS=24;S=FS//FPS;N=S*96
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rms(x):return float(np.sqrt(np.mean(x*x)))
def db(x):return round(20*log10(max(1e-10,x)),3)
def tgrid(length):return np.arange(int(round(FS*length)))/FS
def band(n,lo,hi):
    # Noise is filtered before shaping. No recording or external sample is used.
    freq=np.fft.rfftfreq(n,d=1./FS)
    mask=np.minimum(freq/lo,1.)**3/np.sqrt(1.+(freq/hi)**8)
    raw=np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*mask,n)
    return raw/max(1e-8,rms(raw))
def envelope(t,attack,release):
    return (1.-np.exp(-t/attack))*np.exp(-t/release)
def note(frame,waveform,amp,pan,kind=None):
    u=(pan+1)*pi*.25
    offset=int(round((frame-1)*S))
    ii=(np.arange(len(waveform))+offset)%N
    x=waveform*amp
    track[ii,0]+=x*cos(u)
    track[(ii+int(round(-pan*11)))%N,1]+=x*sin(u)
    if kind:log.append({'event':kind,'frame':round(float((frame-1)%96+1),4),'sample':offset%N})
def air(frame,dur,lo,hi,amp,pan,kind=None,flutter=0.):
    n=int(round(S*dur));u=np.arange(n)/n
    base=band(n,lo,hi)
    shape=np.sin(pi*u)**1.7*(1+.14*np.sin(15*u+.1)+.11*np.cos(27*u))
    if flutter:shape*=.58+.42*np.cos(2*pi*u*flutter+.4*np.sin(9*u))
    note(frame,base*shape,amp,pan,kind)
def hit(frame,hz,vol,pan,kind=None,tail=.056,metal=False):
    if metal:weights=[(1.,1.,1.),(1.014,.4,.95),(1.578,.31,.72),(2.713,.23,.46),(3.73,.155,.58),(4.214,.10,.45)]
    else:weights=[(1.,1.,1.),(1.546,.21,.48),(2.761,.29,.61),(4.39,.11,.36),(6.722,.076,.25)]
    t=tgrid(min(1.6,8*tail));res=np.zeros_like(t)
    for r,p,d in weights:
        if hz*r<12400:res+=np.sin(2*pi*hz*r*t)*p*envelope(t,.00065,d*tail)
    tint=4120 if metal else 2470
    res+=band(len(t),max(92,min(hz*1.35,744)),tint)*envelope(t,.00052,.006)*(.18 if metal else .33)
    note(frame,res,vol,pan,kind)
def pluck(frame,hz,vol,pan,kind=None,tail=.16,touch=.41):
    # The pluck position changes the balance between the harmonics.
    t=tgrid(min(2.8,tail*9));x=np.zeros_like(t)
    for n in range(1,10):
        shape=np.sin(pi*n*touch)/n**1.35
        interval=n*(1.+n*n*.000043)
        x+=shape*np.cos(2*pi*hz*interval*t)*envelope(t,.0019,tail*n**(-.44))
    x+=band(len(t),400,3400)*.064*envelope(t,.0011,.013)
    note(frame,x,vol,pan,kind)
def whistle(frame,hz,end,frames,amp,pan,kind=None,vibrato=.005,flute=.14):
    n=int(S*frames);t=np.arange(n)/FS;u=np.arange(n)/n
    gliss=hz+(end-hz)*(.5-.5*np.cos(pi*u))
    phase=np.cumsum(gliss*(1.+vibrato*np.sin(2*pi*5.2*t)))*(2*pi/FS)
    sig=np.sin(phase)+flute*np.sin(2*phase+.4)+.05*np.sin(3*phase)
    sig+=band(n,300,1700)*.079
    env=np.sin(pi*u)**.74*(1.+.047*np.sin(2*pi*3*t))
    note(frame,sig*env,amp,pan,kind)
def rattle(frame,duration,pan,amp=1.,key='Seeds',count=11):
    for i,p in enumerate(sorted(rng.uniform(-duration/2,duration/2,count*3))):
        hz=rng.uniform(285,1730)
        hit(frame+p,hz,amp*rng.uniform(.006,.019),pan+rng.uniform(-.052,.052),key if i==0 else None,.0036)
    air(frame-duration*.54,duration,1660,5208,.009*amp,pan,None,4.5)
def breeze(frame,dur,pan,level=1.):
    air(frame,dur,77,531,.024*level,pan,'Breeze')
    air(frame+.5,dur*.89,212,1296,.012*level,pan-.04,None,2)
def cloth(frame,pan,vol=1.,duration=14.):
    duration*=rng.uniform(.69,1.28)
    air(frame-duration*.55,duration,125,rng.uniform(650,1300),.0075*vol,pan,'Cloth',rng.uniform(.24,1.78))
    air(frame-duration*.42,duration*.83,655,2370,.0034*vol,pan,None,rng.uniform(2.03,4.14))
def bell(frame,hz,vol,pan,title='Bell'):
    hit(frame,hz,vol,pan,title,.264,True)
    hit(frame+.75,hz*1.045,vol*.42,pan,None,.194,True)
def step(frame,pan,amp,side):
    # Dark rubber heels, light leather soles and work boots have quite different attacks.
    role=int(side.split('-')[0])
    if role in (7,45,50,64,66):f0,tail,thud,edge,scuff=105,.018,.059,.018,.016
    elif role in (17,22,29,43):f0,tail,thud,edge,scuff=147,.019,.068,.052,.009
    else:f0,tail,thud,edge,scuff=122,.022,.074,.039,.014
    f0*=rng.uniform(.88,1.14)
    hit(frame,f0,thud*amp,pan,side+' shoe down',tail)
    hit(frame+rng.uniform(.4,1.23),f0*rng.uniform(1.9,3.3),edge*amp,pan,None,.016)
    air(frame-.27,1.86,84,591,.026*amp,pan)
    air(frame-rng.uniform(.85,1.42),rng.uniform(2.96,5.5),311,1572,scuff*amp,pan)
def shore(frame,amp=1.):
    air(frame,31,80,620,.018*amp,-.13,'Wave')
    air(frame+4,27,270,2163,.011*amp,.23,None,4.)
    for k in range(12):
        f=frame+rng.uniform(5,24);h=rng.uniform(420,1380)
        t=tgrid(.14)
        note(f,np.sin(2*pi*h*(t+1.37*t*t))*np.exp(-t/.026)*(1-np.exp(-t/.003)),rng.uniform(.009,.026)*amp,rng.uniform(-.39,.37))
def record(i,scene):
    global log,rng,track
    log=[];rng=np.random.default_rng(8760+i*703)
    track=np.zeros((N,2),np.float64)
    (one,two)=scene['actors']
    a,b=one['cue'],two['cue']
    # Quiet shared air. Both ends of the four-second window belong to one period.
    u=np.arange(N)/N
    bed=band(N,91,654)*(.00145+.00033*np.cos(u*2*pi+i))
    for j in [0,1]:
        track[:,j]=bed+band(N,159,630)*.0009+band(N,728,2907)*.00027
    L,R=-.38,.38
    for actor,pan in zip((one,two),(L,R)):
        for m in actor['steps']:
            cloth(m['lift'],pan,.66)
            step(m['land'],pan,.66+min(.3,.00295*m['max_mm']),actor['name'])
        cloth(actor['tool']['peak_speed_frame'],pan,.78 if i!=6 else .52)
    if i==1:
        # An off-screen open window. The spoon never hits a pan.
        for f,h,p in [(12,293.6648,.63),(23,369.994,.78),(34,440,.81),(39.5,493.883,.56),(45,440,.65),(a,293.6648,1.),(b,587.33,.89),(78,440,.51)]:
            pluck(f,h,.122*p,L if f<b else R,'Window tune',.21)
        for f,h in [(12,146.8324),(34,110),(a,146.8324),(b,184.997)]:
            pluck(f,h,.128,-.11,'Low string',.28,.38)
        air(a-5,8,442,2710,.011,L,'Spoon through air')
    if i==2:
        for f,h in [(8,1220),(13,1751),(16,1581)]:
            whistle(f,h,h*1.27,2.7,.013,-.26,'Garden bird')
        air(a-7,9,514,2022,.022,L,'Chalk dust',2.8)
        pluck(a,329.627,.095,L,'One square')
        hit(b,719,.064,R,'Trowel',.122,True)
        air(b+2,18,530,2805,.008,R,'Grass',5.4)
        pluck(b+4.2,493.883,.065,R,'Small turn',.205)
    if i==3:
        for k in range(7):
            f=15+4.8*k+.177*k*k
            for add,h in [(0,391),(.94,271)]:
                hit(f+add,h,.046+k*.005,L+.043*k,'Toy rail',.016)
        for h,vol in [(659.26,.072),(830.61,.043)]:whistle(a-4.6,h*.94,h,8.9,vol,L,'Toy whistle',.002)
        bell(b,1093,.073,R,'Crossing bell')
        hit(b+4.2,290,.053,R,'Paddle grip')
    if i==4:
        # Soft duck calls off screen. The actual family is in Duck Crossing.
        for k,(f,h)in enumerate([(12,485),(24,451),(33,742),(43,770),(50,670)]):
            t=tgrid(.142 if k<2 else .093);tt=t/t[-1]
            phase=2*pi*h*(t+(.26/.142)*t*t-7.*t**3)
            x=(np.sin(phase)+.44*np.sin(2*phase)+.32*np.sin(3*phase)+band(len(t),270,2165)*.29)
            note(f,x*np.sin(pi*tt)**1.22,.039 if k<2 else .026,-.42+.21*k,'Duck outside frame')
        hit(a,254,.075,L,'Bread tray',.035);hit(a+1.2,420,.048,L,None,.025)
        hit(b+.5,902,.048,R,'Lid',.115,True)
    if i==5:
        for k,(f,h)in enumerate([(17,1860),(18.4,922),(a-.4,1082),(a+.3,1400),(a+1.4,1612),(a+2.2,922),(a+4.6,2064),(50,1270),(52,1660)]):
            hit(f,h,.046 if k in (3,5) else .025,L,'Keys',.067,True)
        cloth(b-.6,R,1.3,12)
        pluck(b,246.942,.092,R,'Turn back',.25)
        pluck(b+2.2,369.994,.055,R,None,.25)
        hit(69,347,.038,R,'Case latch',.036,True)
    if i==6:
        air(13,16,703,4340,.009,L,'Page',1.7)
        hit(22,428,.049,L,'Paper cover',.034)
        pluck(25,277.183,.054,-.11,'A question',.22)
        air(a-4,6,222,1850,.008,L,'Journal')
        # The answer is intentionally late and soft.
        pluck(b,329.627,.074,R,'Answer',.16)
        pluck(b+5,415.305,.058,R,None,.24)
        cloth(b+1,.21,.9,9)
    if i==7:
        for f,h,v in [(24,519,.082),(25,337,.065),(a,623,.082),(a+1,406,.069),(a+3.3,270,.048),(76,311,.05)]:
            hit(f,h,v,L,'Blocks',.028)
        cloth(43,R,1.36,18)
        hit(b,395,.046,R,'Fitting',.077,True)
        hit(b+1.1,347,.032,R,None,.092,True)
        air(79,13,131,740,.017,R,'Canvas')
    if i==8:
        rattle(27,8,L,1.1)
        breeze(23,47,L,1.22);rattle(a,9,L,.9)
        for f,pan in [(46,-.08),(b-5,.24),(b+9,.46)]:
            air(f,10,411,2746,.025,pan,'Bristles',2.6)
            air(f+.9,9,162,1440,.017,pan,None)
        rattle(b+8,7,R,.65,'Dry leaf',7)
    if i==9:
        shore(1);shore(48,.85)
        for h,v in [(164.81,.057),(247.218,.022)]:whistle(10,h*.988,h,21,v,.035,'Ferry horn',.001,.2)
        cloth(a,L,1.55,10)
        pluck(a,329.627,.048,L,'Hat tip',.17)
        air(b,15,162,1934,.012,R,'Pennant',3.71)
        pluck(b+1.2,493.883,.063,R,'Return wave',.28)
    if i==10:
        for f in [10,27,a-3,74]:
            for j in range(6):
                whistle(f+.75*j,3070+j*12,3235,.48,.012,L,'Cricket',.001,.064)
        hit(20,582,.051,L,'Recorder switch',.02)
        for f,h in [(b-2,1322),(b+3,1625),(b+9,1305)]:
            whistle(f,h,h*1.25,3.21,.032,R,'Reed bird',.012,.11)
        cloth(78,R,1.15,12)
    if i==11:
        pluck(8,391.995,.076,-.12,'Last note',.43)
        hit(15,723,.032,L,'Case clasp',.065,True)
        air(17,34,266,1316,.014,.09,'Small audience',3.)
        for k in range(17):
            f=19+rng.uniform(0,10);pan=rng.uniform(-.63,.63)
            for j in range(rng.integers(2,5)):
                v=rng.uniform(.004,.012)
                air(f,1.06,805,3401,v,pan)
                air(f+.4,3.74,447,1994,v*.73,pan)
                f+=rng.uniform(4.9,8.6)
        cloth(b+.3,R,1.,10)
        pluck(b,587.33,.094,R,'Another bar',.46)
    if i==12:
        air(3,47,62,275,.021,-.17,'Rail')
        for j in range(5):
            hit(8+j*5.1,146-j*3,.053,-.28,'Tram',.032)
        bell(a-4,865,.071,L,'Tram bell')
        hit(a,104,.109,L,'Suspension',.069)
        for f,h in [(b,508),(b+2,751),(b+4,618),(b+4.8,420),(b+11,760)]:
            hit(f,h,.063,R,'Buttons',.024)
    if i==13:
        air(b-5,12,245,1138,.018,R,'Strap')
        hit(b,303,.074,R,'Buckle',.029,True)
        air(a-2,9,532,3411,.014,L,'Brush',3.4)
        pluck(a,391.995,.089,L,'One more look',.31)
        pluck(a+7,329.627,.052,L,None,.21)
        cloth(59,L,.8,13)
    if i==14:
        breeze(1,a-1,-.31,1.27)
        for k in range(8):hit(7+k*3.6+.243*k*k,500+4.2*k,.043-.002*k,L,'Slow vane',.018)
        t=tgrid(1.11);u=t/t[-1];h=237+16*np.sin(2*pi*u-.75)+5*np.cos(51*u)+4.*np.sin(244*u)
        phase=np.cumsum(h)*2*pi/FS
        vol=np.sin(pi*u)**1.54*(.74+.23*np.cos(14*u)+.1*np.sin(67*u))
        bee=sum((.84**abs(k-4))*np.sin(phase*k+sin(4*k))for k in range(1,14))
        note(b-7,bee*vol,.013,.53,'Bee')
        hit(b+.9,455,.057,R,'Jar',.085,True)
    if i==15:
        shore(5,1.1);shore(59,1.)
        hit(a,265,.073,L,'Hull',.048)
        hit(a+1.24,490,.057,L,None,.05)
        pluck(40,293.6648,.058,L,'First wave',.215)
        air(b-5,11,126,1361,.019,R,'Paddle')
        hit(b,188,.111,R,'Stroke',.034)
        pluck(b+7,440,.071,R,'Recovery',.211)
    if i==16:
        hit(13,227,.06,L,'Switch',.031)
        air(13,14,901,5523,.006,-.15,'Room tone')
        for k,h in enumerate([220,277.183,329.627]):
            pluck(a-(2-k)*11,h,.085,L,'Count in',.24)
        cloth(b-.7,R,1.28,14)
        pluck(b,440,.093,R,'Open microphone',.31)
        pluck(b+5,554.365,.061,.13,'Answer',.34)
        pluck(b+11,659.255,.071,.06,'Last note',.36)
    # Low early reflections support the scale, with one short diffuse tail.
    direct=track.copy()
    for ms,g,reverse in [(7.4,.086,0),(14.8,.057,1),(22.6,.053,0),(38.9,.046,1),(55.1,.037,0),(89.4,.028,1),(122.3,.019,0),(149,.010,1)]:
        track+=np.roll(direct[:,::-1] if reverse else direct,int(ms*FS/1000.),axis=0)*g
    # Fade between locations. Keep the late footsteps in the last tenth of a second.
    u=np.arange(N)
    edges=np.sin(np.minimum(np.minimum(u,N-1-u)/960.,1.)*pi/2)**2
    track*=edges[:,None]
    vol=.047 if i!=6 else .03
    track*=min(vol/rms(track),.72/abs(track).max(),6.5)
    path=dest/('Scene-%02d.wav'%i)
    assert np.isfinite(track).all()and np.max(abs(track))<.85
    z=np.round(track*32767.).astype('<i2')
    with wave.open(str(path),'wb')as w:
        w.setparams((2,2,FS,0,'NONE','none'));w.writeframes(z.tobytes())
    with wave.open(str(path),'rb')as w:
        assert w.getnframes()==N and w.getnchannels()==2 and w.getframerate()==48000
        assert np.array_equal(z,np.frombuffer(w.readframes(N),'<i2').reshape(-1,2))
    assert np.max(abs(z[[0,-1],:]))==0
    floor=sorted(int(j['land'])for r in scene['actors']for j in r['steps'])
    assert sorted(int(k['frame'])for k in log if k['event'].endswith('shoe down'))==floor
    print('SOUND',i,scene['name'],a,b,'RMS',db(rms(track)),'peak',db(abs(track).max()),'soles',floor,flush=True)
    return dict(name=scene['name'],file=path.name,hash=sha(path),seconds=4,stereo=True,samples=N,rms_dbfs=db(rms(track)),
                peak_dbfs=db(abs(track).max()),markers=[a,b],footfalls=floor,notes=sorted(log,key=lambda e:e['frame']))
if __name__=='__main__':
    rows=[record(i,scene)for i,scene in enumerate(points['scenes'],1)]
    assert len({a['hash']for a in rows})==16
    (qa/'Duet-sound.json').write_text(json.dumps(dict(source=points['source'],fps=FPS,sample_rate=FS,scenes=rows),indent=1))
