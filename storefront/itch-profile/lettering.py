"""Instantiate Nunito for the masthead. The output is an internal render input only."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from pathlib import Path
import sys
f=TTFont(sys.argv[1]);print([a.axisTag for a in f['fvar'].axes])
f=instantiateVariableFont(f,dict(wght=975))
for rec in f['name'].names:
 if rec.nameID in (1,2,4,6,16,17):
  rec.string=('Regular' if rec.nameID in (2,17) else 'Lakeletter').encode(rec.getEncoding())
f.flavor=None
f.save(str(Path(sys.argv[2])/'letter.ttf'))
