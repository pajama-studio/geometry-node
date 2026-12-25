"""Canal Town. Each lock changes the level of both water and towpaths by exactly 420 mm."""
from waterways import *
DESCRIPTOR=dict(id='LW07',name='Canal Town',price=5,tagline='Build a waterway, one lock at a time.',subtitle='25 animated canal miniatures',levels=2,step=6.02,groups=['Crossings and levels','Life afloat','Working boats','Houses by the water','The towpath'])
BOOK="""Three steps up|Two lift gates take turns as a skiff rises and falls with the chamber water.
Twin balance|Two short wooden leaves lift towards their own counterweights.
The turning span|A painted footbridge pivots through a quarter turn around its central pier.
A bridge in the sky|Four corner lift cables draw the lattice deck up between the towers.
Roll out the planks|A sliding gangway pulls into its banks in telescoping sections.
The floating bakery|The serving window folds upwards over a tray of fresh bread.
Petals by post|A pair of glasshouse vents opens above the flower barge.
Sunday laundry|A line of clothes travels from wheel to wheel over a narrowboat.
Coffee on the cut|The striped shade rolls out from a floating coffee kiosk.
A letter from home|A hatch opens and a canvas sack rises from the roof of the post boat.
Across with a bicycle|A chain ferry carries a little bicycle between two landings.
Coal and steam|The connecting rod of a small tug follows its spinning flywheel.
The silt boat|A two-jaw bucket descends over the side and rises with the jaws together.
The rear paddle|Buckets on a stern wheel push through the surface.
A seat on the water|A waterbus slows for its stop and parts two glazed sliding doors.
Three bells|The clock keeper’s bell swings in the open cupola above the house.
The waterside mill|A tiled mill turns its broad wooden wheel.
The net loft|Two timber doors slide back to reveal fishing nets and floats.
A table by the canal|A roof terrace parasol opens above a small canalside café.
The lock keeper|A little figure leans out of an open upstairs window to watch the water.
The luggage crane|A curved hook lifts a travel trunk off a low pallet.
The heron|A long-necked heron unfolds its neck and dips towards a glint of silver.
The night watch|A brass lamp turns between two ribbed storm shutters.
A message upstream|Two semaphore arms spell a short signal beside the towpath.
Down to the water|A hinged canoe rack lowers a red canoe towards the landing."""
INDEX=[(j+1,j//5,tuple(line.split('|')))for j,line in enumerate(BOOK.splitlines())]
def build(i,story,level):
 from importlib import import_module
 b=Canal('Canal'+str(i).zfill(3),level,clip=slug(story[0]))
 module=import_module(['crossings','afloat','riverboats','quayhouses','towpath'][(i-1)//5])
 module.assemble(b,(i-1)%5)
 return b
