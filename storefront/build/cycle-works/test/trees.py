from pathlib import Path
import sys,os
sys.path.insert(0,os.environ['T'])
from outside import *
import shells
g=shells.Audit(shells.rawdata(anchored(tree(Builder()),'tree')))
for k,items in g.groups.items():
 print(len(items),[g.desc(g.locators[h]) for h in items[:5]])
