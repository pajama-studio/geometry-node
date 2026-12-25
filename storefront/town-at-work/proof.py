import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from maker import *
def proof():
    clean()
    args=sys.argv[sys.argv.index('--')+1:]
    ids=[int(a)-1 for a in args]
    name=os.getenv('FRAME','Sample')
    rig=os.getenv('RIG','0')=='1'
    people=[]
    for i,j in enumerate(ids):
        p=entries[j]
        root=person(p,col(p.code),((i-(len(ids)-1)/2)*1.107,.093*cos(3*i),0),radians([15,-17,4,-14,16][i%5]),rigged=rig,gear=not os.getenv('BARE'))
        print('MADE',p.code,len(root.children))
        people.append(root)
    if os.getenv('MOVE'):
        import rigging
        for root in people:rigging.pose_test(root)
    ctx.view_layer.update()
    n=max(2,len(ids))
    width=528*n
    studio((0,-.12,.899),(0,-7.38,1.91),n*1.108,-.0007,'Parchment',width,1060,5.9)
    if os.getenv('SAVE'):
        from library import presentation
        presentation(people)
    if os.getenv('SAVE'):bpy.ops.wm.save_as_mainfile(filepath=str(WORK/'proof'/(name+'.blend')),compress=True)
    if not os.getenv('NORENDER'):render(name,int(os.getenv('SAMPLES','9')),WORK/'proof')
    if os.getenv('CLOSE'):
        for i,root in enumerate(people):
            gear=next((o for o in root.children if o.get('tw_layer')=='Equipment'),None)
            if not gear:continue
            center=root.matrix_world@Vector((-.084,0,1.06)) if i==-1 else root.matrix_world@(sum((v.co for v in gear.data.vertices),Vector())/len(gear.data.vertices))
            center.z=min(max(center.z,.924),1.192)
            camera(center,(-1.92,-4.21,2.04),.826,1104,901)
            render(name+'-'+str(ids[i]+1),14,WORK/'proof')
proof()
