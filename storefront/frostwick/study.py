from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).parent))
from studio import *
from shells import *
mode=sys.argv[-1]
clean()
def add(key,b,loc=(0,0,0)):
    ms=anchored(b,key)
    qa=Audit(rawdata(ms))
    print('AUDIT',key,qa.issues[:6],len(qa.disconnected),qa.disconnected[:4],flush=True)
    g=col(key)
    o=put(g,key,None,loc)
    put_layers(g,o,key,ms)
    return o
if mode=='carousel':
    add('Rounding',carousel(Builder()))
    studio((0,0,1.77),(4,-14,4.6),6.65)
    render('Rounding',10,width=930,height=730)
elif mode=='cast':
    from crew import *
    add('Wren',actor(Builder(),0),(-.72,0,0));add('Bram',actor(Builder(),1),(.64,0,0))
    add('Seat',stool(Builder()),(.64,0,0))
    for i,view in enumerate(((1.1,-10,2.5),(-3,10,3),(10,.3,1))):
        if i==0:studio((0,-.1,.89),view,3.41)
        elif i==1:camera((0,-.1,.89),view,3.41)
        else:camera((.64,-.19,.79),view,2.27)
        render('Crew'+str(i),7,width=934,height=672)
else:
    from buildings import *
    for i,name in enumerate(SHOPS):
        add(name,building(Builder(),name),((0,-8.2,8.2)[i]-(4.5 if i==0 else 3),0,0))
    studio((0,2,2.8),(6,-30,12),25.15)
    render('Houses',6,width=1240,height=540)
