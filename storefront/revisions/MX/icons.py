"""Render genuine thumbnails for the Blender collection assets."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import *
icons=WORK/'icons'
icons.mkdir(exist_ok=True)
chosen=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for index,code in enumerate(PARTS):
    if chosen and code not in chosen:continue
    if not chosen and os.environ.get('MD_FORCE')!='1' and (icons/(code+'.png')).is_file():continue
    clean()
    roots=create([rec(code)])
    measured=Measured(roots)
    point_cloud=np.concatenate([v for v,t in measured.parts[0]])
    eye=Vector((.55,-1.179,.729 if code not in SURFACES else 1.638))
    q=(-eye).to_track_quat('-Z','Y')
    rot=np.array(q.to_matrix())
    view=point_cloud@rot
    centre=((view.min(0)+view.max(0))*.5)@rot.T
    span=float((view.max(0)-view.min(0))[:2].max()*1.157)
    studio(centre,eye*(span*1.187),span,base=float(point_cloud[:,2].min()-.001),paper='Paper',w=320,h=320)
    render(code,10 if code in BUILDINGS+PEOPLE else 7,icons)
    print('Icon',index+1,'of',len(PARTS),code,flush=True)
