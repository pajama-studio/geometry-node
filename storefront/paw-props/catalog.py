from tree import tree
KITS={'ScratchTree':tree}
LAYOUT={'ScratchTree':(0,0,0)}
from wharf import slide,post
KITS.update(SlidePad=slide,RopePost=post)
LAYOUT.update(SlidePad=(2.03,.526,0),RopePost=(2.489,2.681,0))
from rest import cot,teeter
KITS.update(Hammock=cot,SpringBoard=teeter)
LAYOUT.update(Hammock=(-2.364,.32,0),SpringBoard=(-2.493,2.22,0))
import series01
import series02
import series03
import series04
import series05
import series06
import series07
import series08
import series09

import series10
