"""Conservative floor and clearance test. It is not a real-world accessibility assessment."""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *
def walk(key,radius=.30):
    clean()
    rows=plans(key)
    roots=create(rows,lighting=False)
    t=Measured(roots)
    step=.05
    lo=np.round(t.low.min(0)[:2],4)
    hi=np.round(t.high.max(0)[:2],4)
    width,height=np.round((hi-lo)/step).astype('int')+1
    size=(height,width)
    def cell(x,y):
        i,j=np.round((np.array([x,y])-lo)/step).astype('int')
        return int(j),int(i)
    def real(c):
        j,i=c
        return [round(float(r),4) for r in (lo+[i*step,j*step])]
    # All floor rectangles are measured from the actual exported meshes.
    ground=np.zeros(size,dtype=bool)
    blocks=np.zeros((height+1,width+1),dtype=np.int32)
    for i,r in enumerate(rows):
        typ=PARTS[r.code].kind
        if typ in ['Shell','Ground']:
            j,x=cell(*t.low[i,:2])
            k,y=cell(*t.high[i,:2])
            ground[j:k+1,x:y+1]=True
        for v,tri in t.parts[i]:
            verts=v[tri]
            top=verts[:,:,2].max(1)
            bottom=verts[:,:,2].min(1)
            valid=(top>.044)&(bottom<1.871)
            if not np.any(valid):continue
            a=verts[valid,:,:2]
            lower=np.floor((a.min(1)-lo-radius)/step).astype(int).clip(0,[width-1,height-1])
            upper=np.ceil((a.max(1)-lo+radius)/step).astype(int).clip(0,[width-1,height-1])+1
            for dx,dy,delta in [(lower,lower,1),(lower,upper,-1),(upper,lower,-1),(upper,upper,1)]:
                np.add.at(blocks,(dy[:,1],dx[:,0]),delta)
    free=(blocks.cumsum(0).cumsum(1)[:height,:width]==0)&ground
    # Keep the centre away from an exposed base edge, including both corners of a turn.
    R=round(radius/step)
    padded=np.pad(ground,R)
    for dx,dy in [(R,0),(-R,0),(0,R),(0,-R),(R,R),(R,-R),(-R,R),(-R,-R)]:
        free&=padded[R+dy:R+dy+height,R+dx:R+dx+width]
    if key==MASTER:entry=(-17.351,0);exit_at=(17.351,0)
    elif key==ALTERNATE:entry=(-6,-18.851);exit_at=(6,18.851)
    else:entry=(0,-5.4);exit_at=(4,-5.4)
    start=cell(*entry)
    assert free[start],(key,'start',start)
    todo=deque([start]);origin={start:None}
    while todo:
        c=todo.popleft()
        r,h=c
        for q in ((r,h+1),(r,h-1),(r+1,h),(r-1,h)):
            if q not in origin and free[q]:
                origin[q]=c;todo.append(q)
    def path_to(pos,d=0):
        j,i=cell(*pos)
        dest=None
        if not d:dest=(j,i) if (j,i) in origin else None
        else:
            options=sorted((a*a+b*b,a,b) for a in range(-d,d+1) for b in range(-d,d+1) if a*a+b*b<=d*d)
            dest=next(((j+a,i+b) for _,a,b in options if (j+a,i+b) in origin),None)
        if dest is None:return None
        full=[]
        while dest:
            full.append(dest);dest=origin[dest]
        route=[real(full[0])]
        for i in range(1,len(full)-1):
            a=full[i-1];b=full[i+1]
            if a[0]!=b[0] and a[1]!=b[1]:route.append(real(full[i]))
        route.append(real(full[-1]))
        return dict(length_m=round(step*(len(full)-1),2),polyline=route[::-1])
    result={}
    result['Exit']=path_to(exit_at)
    for p,room in PLOTS[key].items():
        local=lambda x,y:turned(rec('target',x,y),room['x'],room['y'],room['deg'])
        gate=local(DOOR,-2.91)
        centre=local(1.19,-1.33)
        result[room['theme']]=dict(threshold=path_to((gate.x,gate.y)),
                                     inside=path_to((centre.x,centre.y),21))
    return dict(name=key,entry=entry,paths=result,clear_width_m=radius*2,step_m=step,height_m=1.871,ignored_below_m=.044,
             check='XY bounding boxes of triangles that intersect the height band, expanded on both axes. Continuous finished floor under the centre of each step. Steps are 50 mm on four axes. Decorative thresholds below 44 mm are allowed.',
             exit_connected=bool(result['Exit']),rooms_reached=sum(1 for k,t in result.items() if k!='Exit' and t['threshold'] and t['inside']))
if __name__=='__main__':
    tests=[]
    for key in (MASTER,ALTERNATE):
        res=walk(key)
        print(key,'exit',res['exit_connected'],'rooms',res['rooms_reached'],flush=True)
        for k,t in res['paths'].items():
            if k=='Exit':continue
            print(k,[(n,d['length_m'] if d else False) for n,d in t.items()],flush=True)
        tests.append(res)
    dump(tests,'Circulation')

