"""Miniature wooden clicks, fabric, shore wash and a collar bell. No sample files."""
from pathlib import Path
import os,math,wave,json,hashlib
import numpy as np
from math import pi,cos,sin
base=Path(os.environ['EDIR']);work=Path(os.environ['EWORK'])
kit=base/'One-More-Turn'
folder=kit/'Sound';folder.mkdir(exist_ok=True)
FS=48000;FPS=24;N=FS*9
T=np.arange(N)/FS
rng=np.random.default_rng(11108)
noise=rng.standard_normal
tracks={label:np.zeros((N,2),float) for label in ['Cove','Wood-and-Wheel','Bell-and-Cloth']}
notes=[]
def secs(frame):return (frame-1)/FPS
def rms(x):return np.sqrt(np.mean(np.square(x)))
def band(n,lo,hi):
    # Periodic filtered field, including its final sample in the loop.
    f=np.fft.rfftfreq(n,1./FS)
    g=np.clip(f/max(1,lo),0.,1.)**3/np.sqrt(1+(f/max(1,hi))**8)
    r=np.fft.irfft(np.fft.rfft(noise(n))*g,n=n)
    return r/max(1e-8,rms(r))
def add(label,frame,mono,amp,pan,what):
    buf=tracks[label]
    start=int(round(secs(frame)*FS))
    k=np.arange(len(mono))
    mono=mono*amp
    angle=(pan+1)*pi/4.
    buf[(start+k)%N,0]+=mono*cos(angle)
    buf[(start+k+round(10*pan))%N,1]+=mono*sin(angle)
    if what:notes.append(dict(cue=what,track=label,frame=round(frame,4),seconds=round(start/FS,6)))
def tone(hz,amount=.1,decay=.14,duration=None,attack=.001):
    t=np.arange(round((duration or decay*9)*FS))/FS
    return np.sin(2*pi*hz*t)*amount*np.exp(-t/decay)*(1-np.exp(-t/attack))
def wood(frame,pitch,amp,pan=0,kind=''):
    # A short impact followed by three small, inharmonic resonances.
    for r,x,y in [(1,.93,.022),(2.291,.28,.018),(3.96,.18,.012),(6.19,.11,.011)]:
        scale=.69 if pitch<261 else 1.
        add('Wood-and-Wheel',frame,tone(pitch*r,x,y*scale),amp,pan,kind if r==1 else None)
    n=round(FS*.052);t=np.arange(n)/FS
    v=band(n,735,5361)*np.exp(-t/.0068)*(1-np.exp(-t/.00039))
    add('Wood-and-Wheel',frame,v,amp*(.39 if pitch<261 else .285),pan,None)
def bell(frame,hz,amp):
    # Small, damped brass bell on a textile collar.
    for j,(part,h,q) in enumerate([(1.,.55,.098),(1.04,.39,.085),(1.73,.50,.119),(2.3,.34,.048),(3.81,.23,.036),(4.316,.11,.027)]):
        pitch=hz*part*(.82+.013*cos(.58*frame))
        add('Bell-and-Cloth',frame,tone(pitch,h,q,attack=.00065),amp*.94,-.22,'Collar' if not j else None)
        if frame<140 and j!=1:add('Bell-and-Cloth',frame+1.49+.26*cos(frame),tone(pitch*1.014,h*.35,q*.67),amp,-.216,None)
    air(frame-.23,2.4,1584,5902,amp*.184,-.203,'Bell-and-Cloth',None)
def air(frame,nframes,lo,hi,amp,pan,label,kind):
    length=round(FS*nframes/FPS);u=np.arange(length)/length
    air=band(length,lo,hi)
    env=np.sin(pi*u)**2
    add(label,frame,air*env*(.85+.13*np.sin(17*u)+.11*np.cos(31*u)),amp,pan,kind)
def mix():
    # Quiet shore. Slow swells and small rising bubbles rather than a repeating beat.
    swell1=np.sin(2*pi*4*T/9+.5);swell2=np.sin(2*pi*7*T/9+1.884)
    wash=(.46+.37*swell1+.16*swell2)
    mono=.00243*band(N,112,650)*(.71+.313*wash)+.00051*band(N,398,2372)*(.73+.388*wash)
    for j in range(2):
        tracks['Cove'][:,j]+=mono+.00135*band(N,117,1043)*(.8+.232*np.roll(swell2,2600*j))
    for s,length,pan in [(2,31,-.53),(71,28,.61),(141,48,-.44),(195,27,.65)]:
        air(s,length,124,971,.0044,pan,'Cove','Wash')
        for _ in range(9):
            f=s+rng.uniform(2,length*.77)
            dur=rng.uniform(.074,.165)
            t=np.arange(round(FS*dur))/FS
            k=rng.uniform(398,1532)
            v=np.sin(2*pi*k*(t+.017*t*t*t/(dur*dur)))*np.exp(-5*t/dur)*np.sin(pi*t/dur)
            add('Cove',f,v,rng.uniform(.008,.021),pan+rng.uniform(-.216,.216),None)
    air(10,18,280,2420,.0061,-.28,'Bell-and-Cloth','Reach')
    bell(19.4,1772,.020)
    bell(20.74,1788,.009)
    # The two taps follow the actual solved angle tracks. A spoke passes the catch every eighth turn.
    takes=[(40,45,93,4.),(122,125,191,4*pi-4.)]
    alpha=0
    for idx,(a,b,c,travel) in enumerate(takes):
        rate=travel/(b-a-.5+.5*(c-b))
        wood(a+.07,372.3,.072+.023*idx,-.07,'Touch')
        wood(a+.71,677,.029,-.072)
        def phase(f):
            if f<a:return 0.
            if f<a+1:return rate*.5*(f-a)**2
            if f<=b:return rate*(f-a-.5)
            if f<=c:return travel-.5*rate*(c-f)**2/(c-b)
            return travel
        grid=np.arange(a,c+1/240,1/240)
        tr=np.array([phase(x) for x in grid])
        for j,angle in enumerate(np.arange(.31,4*pi,.25*pi)):
            if not(alpha<=angle<=alpha+travel):continue
            when=float(np.interp(angle-alpha,tr,grid))
            velocity=1 if when<=b else (c-when)/(c-b)
            pp=480+18*cos(.5*pi*j)+13*sin(1.7*j)
            wood(when,pp,.015*(.41+.99*velocity)*(1.15 if j%4==0 else 1),-.085,'Spoke')
        n=(c-a)*FS//FPS;t=np.arange(n)/FS
        fall=np.sqrt(np.maximum(0,1-t/t[-1]))*(1-np.exp(-t/.04))
        v=band(n,510,2269)*fall
        add('Wood-and-Wheel',a,v,.0036+.00081*idx,-.084,'Axle')
        alpha+=travel
        air(b+1,16,216,1520,.005,-.27,'Bell-and-Cloth','Sleeve')
    # An off-centre stack shifts against the wooden tray.
    wood(51.9,602,.042,-.43,'Block')
    wood(53.74,411,.037,-.41,'Block')
    wood(54.8,706,.014,-.42,'Block')
    air(61,18,135,1357,.0037,.41,'Bell-and-Cloth','Canvas')
    bell(77.2,1775,.021);bell(78.14,1792,.0084)
    air(94,17,150,1395,.0033,-.221,'Bell-and-Cloth','Anticipation')
    bell(111.17,1787,.0118)
    wood(129.2,568,.037,-.41,'Block');wood(130.49,379,.021,-.41,'Block')
    air(125,19,128,1216,.0086,.405,'Bell-and-Cloth','Boot lifts')
    bell(147.51,1781,.019);bell(148.239,1773,.008)
    for f,volume in [(165,.078),(181,.057)]:
        wood(f,102.57,volume*.81,.38,'Sole')
        air(f-.24,2.36,118,447,.031*volume/.075,.367,'Bell-and-Cloth',None)
        wood(f+.545,244.11,volume*.37,.37)
        air(f-1.1,5.6,165,1604,.0098,.353,'Bell-and-Cloth','Heel')
    air(183,17,158,1536,.0037,-.383,'Bell-and-Cloth','Relax')
    bell(190.54,1783,.014)
    gain=.64/max(np.max(abs(sum(tracks.values()))),max(np.max(abs(v)) for v in tracks.values()))
    for k in tracks:tracks[k]*=gain
def save(label,x):
    assert x.shape==(N,2) and np.isfinite(x).all()and abs(x).max()<.94
    path=folder/(label+'.wav')
    y=np.rint(x*32767.).astype('<i2')
    with wave.open(str(path),'wb')as w:
        w.setparams((2,2,FS,0,'NONE','none'))
        w.writeframes(y.tobytes())
    with wave.open(str(path),'rb')as w:
        assert w.getnframes()==N and w.getframerate()==FS
        assert np.array_equal(np.frombuffer(w.readframes(N),dtype='<i2').reshape(-1,2),y)
    return dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),rms_dbfs=round(float(20*np.log10(rms(x))),3),
        peak_dbfs=round(float(20*np.log10(abs(x).max())),3),seam_delta=float(abs(x[0]-x[-1]).max()),max_step=float(abs(x[1:]-x[:-1]).max()))
if __name__=='__main__':
    mix();s=sum(tracks.values())
    records=[save('One-More-Turn',s)]+[save(k,x)for k,x in tracks.items()]
    report=dict(sample_rate=FS,samples=N,length_seconds=9,tracks=records,cues=sorted(notes,key=lambda d:d['frame']))
    (base/'Verification/Foley.json').write_text(json.dumps(report,indent=2))
    print([(k['file'],k['rms_dbfs'],k['peak_dbfs'],k['seam_delta']) for k in records])

