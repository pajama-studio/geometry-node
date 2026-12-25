from pathlib import Path
import sys,os,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from production import *
from town_at_work import pose_reset,switch_pose
from movement import with_vector
from controls import changes
from mathutils import Quaternion
def study(r,p,kind,s):
    pose_reset(ctx,r)
    rigging.pose_test(r,p)
    changes()
    labels=('UpperArm','Forearm','Hand','Elbow') if kind=='Arm' else ('Thigh','Shin','Foot','Knee')
    a,b,c=[r.pose.bones[k+s]for k in labels[:3]]
    goal=r.pose.bones[labels[2]+'.IK'+s];pole=r.pose.bones[labels[-1]+'.pole'+s]
    ref=[k.matrix.copy() for k in (a,b,c)]
    refH=[o.head.copy()for o in (a,b,c)]
    x,y,z=refH
    axis=(z-x).normalized()
    desired=(y-x)-(y-x).dot(axis)*axis
    print(r.name,p,kind,s,'IK flags',a.lock_ik_y,b.lock_ik_x,'pole',round(b.constraints[0].pole_angle,5))
    switch_pose(ctx,r,kind,s,1)
    for j in range(4):
        hh=[round((k.head-h).length*1000,4)for k,h in zip((a,b,c),refH)]
        angle=[round(math.degrees(k.matrix.to_quaternion().rotation_difference(mat.to_quaternion()).angle),4)for k,mat in zip((a,b,c),ref)]
        observed=(b.head-x)-(b.head-x).dot(axis)*axis
        error=math.atan2(axis.dot(observed.cross(desired)),observed.dot(desired))
        print(j,hh,angle,'goal',round((goal.head-z).length*1000,5),'pole degrees',round(math.degrees(error),5))
        m=pole.matrix.copy();m.translation=x+Quaternion(axis,error)@(pole.head-x);pole.matrix=m
        changes()
if __name__=='__main__':
    r=open_roles(1)[0]
    for k in [('step','Leg','.L'),('other','Leg','.R'),('step','Arm','.L'),('other','Arm','.R')]:study(r,*k)

