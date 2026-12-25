from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import *
status=[]
for j in range(8):
    status.append(check(THEMES[j]+' + closure',complete(j,door=True)))
(WORK/'envelopes.json').write_text(json.dumps(status,indent=2))

