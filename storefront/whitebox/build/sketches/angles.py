from motion import *
reset()
a=Animator(*build(1))
for name,(length,v,loop) in CLIPS.items():
 rows=[]
 for i in range(length+1):
    loc,delta=a.state(name,i/length)
    for n in ('Left','Right'):
        d=delta[n+'Leg'].rotation_difference(delta[n+'UpLeg']).angle*180/pi
        an=delta[n+'Leg'].rotation_difference(delta[n+'Foot']).angle*180/pi
        rows.append(tuple(round(x,2) for x in [d,an,i*1./length,loc.z+.96]))
 print(name,max(rows),max(rows,key=lambda x:x[1]),min(rows,key=lambda x:x[-1]))
