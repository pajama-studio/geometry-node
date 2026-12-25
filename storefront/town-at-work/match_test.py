"""Switch between FK and IK after posing. Measure the skin, not only the joint heads."""
import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from production import *
from town_at_work import pose_reset,switch_pose
from movement import with_vector
from controls import changes
def switch_all(root,t):
    return max(switch_pose(ctx,root,k,side,t)*1000 for k in ['Leg','Arm'] for side in ['.L','.R'])
def diff(a,b):
    q={k:float(np.max(np.linalg.norm(a[k]-b[k],axis=1)))*1000 for k in a}
    return {'max_mm':max(q.values()),'layer':max(q,key=q.get)}
def do(r):
    record={}
    p=entries[r['tw_number']-1]
    for posture in ('step','other','held','gesture','lift'):
        pose_reset(ctx,r)
        if posture=='gesture':
            rigging.pose_test(r,'step')
            rigging.turn(r,'UpperArm.L',(.2,.29,-.84),11)
            rigging.turn(r,'Forearm.L',(1,.115,.041),21)
            rigging.turn(r,'Hand.L',(0,1,0),21)
            rigging.turn(r,'Head',(0,1,0),-22)
            changes()
        elif posture=='lift':
            switch_all(r,1)
            key='Carry' if p.fit=='B' else 'Hand.IK'+rigging.side(p.hand)
            with_vector(r,key,(.009,.027,.035)if p.fit!='D'else (.002,.016,.034))
            changes()
        elif posture=='held':
            switch_all(r,1)
            with_vector(r,'Hips',(0,.018,-.069))
            changes()
        else:
            rigging.pose_test(r,posture)
            changes()
        init=snapshot(r)
        a=0 if posture in ('held','lift') else 1
        center=switch_all(r,a)
        now=snapshot(r)
        end=switch_all(r,1-a)
        result=snapshot(r)
        record[posture]={'joint_mm':max(center,end),'match':diff(init,now),'return':diff(init,result)}
    pose_reset(ctx,r)
    return record
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for n in list(map(int,args))or list(range(1,11)):
        result={}
        for r in open_roles(n):
            result[r.name]=row=do(r)
            print('MATCH',r.name,[(k,round(x['joint_mm'],5),round(x['match']['max_mm'],5),round(x['return']['max_mm'],5),x['match']['layer'])for k,x in row.items()],flush=True)
        path=CHECK/'Snap'
        path.mkdir(exist_ok=True)
        (path/(team(n)+'.json')).write_text(json.dumps(result,indent=1))

