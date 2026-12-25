"""Cycles portraits of individual library entries."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
ICONS=WORK/'icons'
def fit(roots,k):
    cloud=np.concatenate([v for pieces in Measured(roots).parts.values() for v,t in pieces])
    eye=Vector((.515,-1.35,.752))
    if k in BIKES:eye=Vector((.311,-1.44,.484))
    if k in ACTORS:eye=Vector((-.61 if k==MAE else 1.03,-1.47,.422))
    if k in (*SURFACES,'Bike-stencil','Finish-line','Loop-pair','Cycle-lane','Loop-end','Repair-mat'):eye=Vector((.459,-1.179,2.106))
    if k in ('Pliers','Spanner','Screwdriver','Hex-keys','Socket-ratchet','Tube-pack','Ledger','Puncture-tin','Desk-bell'):eye=Vector((.799,-.801,1.353))
    rot=np.array((-eye).to_track_quat('-Z','Y').to_matrix())
    view=cloud@rot
    centre=((view.min(0)+view.max(0))*.5)@rot.T
    span=float((view.max(0)-view.min(0))[:2].max()*1.152)
    return centre,eye*(span*1.27),span,float(cloud[:,2].min()-.0003)
def main(keys):
    ICONS.mkdir(exist_ok=True)
    for code in keys or PARTS:
        if not keys and os.environ.get('WH_FORCE')!='1' and (ICONS/(code+'.png')).is_file():continue
        clean()
        roots=batch([rec(code)])
        studio(*fit(roots,code),paper='Paper',w=480,h=480)
        render(code,9,ICONS)
if __name__=='__main__':
    main(sys.argv[sys.argv.index('--')+1:])
