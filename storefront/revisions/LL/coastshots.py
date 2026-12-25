"""Photograph the actual morning and evening scenes and the saved camera views."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from press import *
from promenade import *
def coast():
    load(HARBOUR)
    for time,keys in [(EVENING,['Harbour-Evening','Harbour-Twilight','Harbour-Music','Harbour-Night-Station']),
                      (DAY,['Set-Harbour-Walk','Harbour-Quay','Harbour-Festival','Harbour-Station','Harbour-Plan'])]:
        s=bpy.data.scenes[time]
        ctx.window.scene=s
        for i,label in enumerate(keys):
            if requested(time,'coast',label) and need(label):
                s.camera=s.objects[VIEWS[i]]
                s.render.resolution_x=2640 if not i else 2072
                s.render.resolution_y=1880 if not i else 1476
                shot(label,s=39 if time==EVENING else 31,exposure=.794 if time==EVENING else -.025)
if __name__=='__main__':coast()
