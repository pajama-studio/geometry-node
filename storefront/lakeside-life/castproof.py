"""Review four residents at a time and inspect each grasp."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lots import *
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for j in range(len(NAMES)//4):
    if args and str(j) not in args:continue
    clean()
    pieces=[rec(NAMES[j*4+i],1.506*(i-1.5),.011*i,(-17,17,-12,9)[i]) for i in range(4)]
    roots=create(pieces)
    studio_for(roots,(.074,-1.881,.525),1792,804,1.095)
    render('Town-Cast-'+str(j),12,WORK/'studies')
