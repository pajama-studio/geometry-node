import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from walk_test import *
from inspect_model import inspect
def check(p):
    clean()
    r=person(p,col(p.code),rigged=True)
    soles=floor_patch(r)
    ready(r,p)
    for f in list(range(1,8))+list(range(17,27))+[30,31,32]:
        tick(r,p,soles,f)
        changes()
        m=inspect(r,True)
        s='L'
        other=[k for k in m['contact_pairs'] if ('Equipment' in k and 'hand' not in k)]
        grip=monitor(r,p,False)['ik']
        if m['folds'] or m['loose'] or os.getenv('ALL') or other or max(grip.values())>.15:
            bones=r.pose.bones
            ankle=bones['Foot.'+s]
            shin=bones['Shin.'+s]
            difference=shin.matrix.to_quaternion().inverted()@ankle.matrix.to_quaternion()
            angle=difference.rotation_difference(shin.bone.matrix_local.to_quaternion().inverted()@ankle.bone.matrix_local.to_quaternion()).angle
            print('POSE',p.id+1,p.outfit,f,round(angle*180/math.pi,1),str(m['folds'])[:116],str(m['first_fold'])[:123],str(m['loose'])[:81],other,max(grip.values()),flush=True)
if __name__=='__main__':
    for n in map(int,sys.argv[sys.argv.index('--')+1:]):check(entries[n-1])

