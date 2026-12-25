"""Measure possible greetings. Values in centimetres."""
from story_stage import *
def sample():
 st=Studio('Distance',96)
 r,adult=st.play(58,1,-32,-4,0,70)
 q,kit=st.play(9,5,21,-5,.88,-71,at=3,speed=.952)
 print('dims',list(adult))
 for t in range(0,97,6):
    st.s.frame_set(t+1)
    for sg,act in ((1,adult),(-1,kit)):
        out=[]
        for nm in ['Muzzle','Head','Whiskers','Torso','Tail']:
            v=data_world(act[nm]);u=v[np.argmax(v[:,0]*sg)]
            if nm=='Muzzle':out.append([nm,*np.round(v[81],2).tolist()])
            else:out.append([nm,*np.round(u,2).tolist()])
        print(t,sg,' '.join(str(q[0])+':'+','.join('%.2f'%e for e in q[1:])for q in out))
if __name__=='__main__':sample()
