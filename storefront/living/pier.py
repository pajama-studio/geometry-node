"""Penny Pier. A mechanical waterfront fair, open until the last ferry."""
from marquee import *
DESCRIPTOR=dict(id='LW05',name='Penny Pier',price=5,tagline='Ride the last round before the ferry.',subtitle='25 animated fairground miniatures',levels=2,step=6.5,groups=['The skyline','The penny arcade','Rides on the water','A game of skill','Along the promenade'])
BOOK="""Eight little sunsets|Eight covered gondolas travel around a brass wheel while each cabin stays upright.
Silver shoal|Painted flying fish rise and fall under a striped carousel canopy.
Milk and two sugars|Tea cups spin on their saucers as the whole tray turns.
The missing tide|A high-sided pirate ship swings from a pair of A-frames.
A cloud too far|A padded bench climbs a tower and drops back onto spring buffers.
Moon catcher|A brass claw slides across a glass case, then lowers its three fingers around a prize.
Lighthouse pinball|A silver ball threads two flippers, a lighthouse and a row of spring-loaded bumpers.
High striker|A hinged mallet launches a brass marker up the scale towards the bell.
Harbour roll|A ball rolls down a rising lane, drops inside a ring and comes back along a side channel.
Ask the owl|A brass-eyed owl opens its wings and presents a fortune card.
After you|Two bumper cars approach a corner together and peel away in different directions.
Round the cape|A tiny coaster runs a bank of hills on a closed steel track.
Air mail|Three enamel rockets rise on their arms and circle a striped beacon.
Follow the ducks|Yellow ducks bob past a fishing rod in a shallow circular race.
Through the whale|A boat glides between waves and a blue whale opens its mouth.
Five in a row|Wooden gulls tip down one at a time along a boardwalk range.
Keep it spinning|A circus seal rocks and balances a spinning ball on its nose.
Double take|A pair of dancers turn in opposite directions in a miniature music hall.
Photo finish|Three racing sloops take turns in the lead before returning for the next race.
One more penny|A sliding shelf nudges the front coin onto a tilted collection ramp.
Two tickets|A ticket strip inches out of a booth as the gate advances one place.
Fresh popcorn|A suspended kettle tips a load of popcorn into the display.
Sugar cloud|A spun-sugar cone turns above an enamel basin as the floss builds up.
Lemon drop|A brass lever closes a citrus press over half a lemon.
Goodnight pier|Two seahorses nod above a gate as the swinging barriers part."""
STORIES=[tuple(s.split('|'))for s in BOOK.splitlines()]
INDEX=[(i+1,i//5,s)for i,s in enumerate(STORIES)]
def build(i,story,level):
 from importlib import import_module
 b=Ride('Pier'+str(i).zfill(3),level,clip=slug(story[0]))
 mod=import_module(['skyline','arcade','waterway','skills','promenade'][(i-1)//5])
 mod.assemble(b,(i-1)%5)
 return b

