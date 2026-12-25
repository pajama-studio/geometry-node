import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from timeline import *
def test(label,p):
    if label=='A':
        r=open_roles(4)[1]
        for q in list(ctx.scene.objects):
            if q.type=='MESH' and q.parent!=r:q.hide_render=True
        r.location=(0,0,0);r.rotation_euler=(0,0,0)
    else:
        clean();r=person(p,col(p.code),rigged=True)
        studio((0,-.02,.47),(3.3,4.89,.47),.96,-.0004,'Parchment',1024,822,8.9)
        ctx.scene.objects['Paper floor'].hide_render=True
    ready(r,p)
    act(r,cards[32])
    row=monitor(r,p,True)
    print(label,row['folds'],row['loose'],flush=True)
    for i,vec in enumerate([(3.3,4.89,.47),(4.5,-.81,.28),(1.54,-4.7,1.16)]):
        camera((0,-.03,.452),vec,1.024,1024,822)
        render('Step2-'+label+str(i),10,WORK/'proof')
if __name__=='__main__':
    for l in 'B':test(l,entries[31])

