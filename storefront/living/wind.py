"""Windward. The breeze travels from the headland to the steps of the paper shop."""
from sailcloth import *
DESCRIPTOR=dict(id='LW10',name='Windward',price=3,tagline='Send a breeze through Bellwater.',subtitle='25 animated wind miniatures',levels=2,step=5.85,first=6,groups=['On the headland','Signal flags','Washday','Wind chimes','The news stand'])
BOOK="""The red cap mill|Four lattice sails pick up speed above the stone steps.
Wind pump|A steel fan turns a crank and lifts a brass plunger.
Cup anemometer|Three scoops turn above a small direction needle.
Pinwheel box|Two folded pinwheels turn at different rates over the flowers.
The woodpecker|The wind turns a propeller and a little bird pecks the post.
Post boat ensign|A ripple travels from the brass rings to both tips of a swallowtail.
Airfield sock|A striped fabric cone nods at its swivel and bends towards the tail.
Carp day|A pair of flying fish stream from a festival pole.
Signal yard|Small flags pick up a travelling wave between two bollards.
The paper kite|The kite banks against its tether and its two tails curl after it.
Laundry before noon|A dress and a pair of socks lift above the washing basket.
The captain’s scarf|A knitted scarf streams from a sea coat on its hook.
Open the curtains|A draught parts two loose curtains in a sash window.
Strawberry picnic|The edge of a checked cloth lifts under a plate of fruit.
The dress form|An apron and its sash billow in the doorway of a tailor’s shop.
The copper pipes|A wooden sail pulls a striker beneath a circle of copper pipes.
The glass bell|A folded poem tugs the clapper inside a painted bell.
Little regatta|Three boats and their balance arms drift on a hanging mobile.
The shell curtain|Scallop shells sway in three strings on a beachcomber’s stand.
The ferry bell|A brass bell swings under the lintel. Its rope follows the clapper.
Late edition|A clipped sheet lifts on a newspaper rack.
The bandstand|A page on a music stand curls up under its clip.
Lost on the quay|A map tries to escape from under a parcel on a waterside bench.
Gull post|A gull stretches its wings on a moving weathercock above the mail slot.
The little inn|A hanging inn sign rocks on two pins above a chalkboard."""
INDEX=[(i+1,i//5,tuple(row.split('|')))for i,row in enumerate(BOOK.splitlines())]
assert len(INDEX)==25
def build(i,story,level):
 from importlib import import_module
 b=Wind('Windward'+id3(i),level,clip=slug(story[0]))
 b.id=i
 mod=import_module('headland signals clothes chimes paperstand'.split()[(i-1)//5])
 with b.group('Frame',Z,note='Anchor at the ground plane'):
  mod.assemble(b,(i-1)%5)
 assert len(b.paths) and not b.root in b.layers
 if b.weights:assert len(b.nodes)>6
 return b
