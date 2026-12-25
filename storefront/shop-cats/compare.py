"""Use identical framing for a source cat and an exported edit."""
from samples import *
def direct():
    r,obs=openfile(K/'GLB'/'001-Pip.glb')
    lights(False);paper()
    stage=col('Mug')
    obj=place(stage,'Tea-mug',0,0)
    plan=json.loads((W/'cup'/'001.json').read_text())
    for t in (36,56,94):
      select_move(r,0,t);obj.location=(plan['x'],plan['y'][t],0)
      cam((.01,-.045,.231),(1.06,-1,.46),.942,935,756)
      photo(W/'study'/f'default-cup-0-{t}.png',14)
def scans():
    for label,k,t in [('014-Button-Studio',5,32),('035-Bean-Double-Take',0,85)]:
      r,obs=openfile(W/'observed'/(label+'.glb'))
      print('STUDIO SAMPLE',label,len(r.data.bones),len(bpy.data.actions),flush=True)
      lights(False);paper()
      select_move(r,k,t)
      for j,v in enumerate([(1.12,-1,.27),(.75,1,.31)]):
        cam((0,.001,.222),v,.947,816,667)
        photo(W/'study'/f'edited-{label}-{j}.png',12)
if __name__=='__main__':
 direct();scans()
