from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).parent))
from buildings import *
from shells import *
clean()
g=col('Plots')
for k,x in zip(SHOPS,[0,-6.12,9.12]):
    m=anchored(building(Builder(),k),k)
    a=Audit(rawdata(m))
    print(k,a.bounds,a.issues,len(a.disconnected),a.disconnected[:8],flush=True)
    put_layers(g,put(g,k,None,(x,0,0)),k,m)
studio((4.5,2.8,2.487),(6,-22,8),23.7,w=1260,h=530)
render('houses',7)
for o in g.objects:
    if 'Roof' in o.name:o.hide_render=True
camera((4.5,2.8,.811),(-2,-8,19),23.7,1280,570)
render('inside',7)
