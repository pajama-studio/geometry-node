"""Prepare static font instances for the print plates from our OFL sources."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from pathlib import Path
import os
for face,weight in [('nunito',950),('nunito',820),('jetbrains-mono',750)]:
 p=Path(os.environ['LIB'])/'type/node_modules/@fontsource-variable'/face/'files'/(face+'-latin-wght-normal.woff2')
 font=instantiateVariableFont(TTFont(p),{'wght':weight});font.flavor=None
 target=Path(os.environ['W'])/'temp'/(face+'-'+str(weight)+'.ttf');target.parent.mkdir(exist_ok=True,parents=True);font.save(target)
