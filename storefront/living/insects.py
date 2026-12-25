"""Underleaf. A field box of living miniatures. Common names describe the design reference, not species identifications."""
from cuticle import *
DESCRIPTOR=dict(id='LW06',name='Underleaf',price=5,tagline='A hundred small lives beneath the leaves.',subtitle='100 rigged and animated insect miniatures',levels=2,step=.782,view=[.661,.716,1],groups=['Beneath the shell','Butterfly garden','Moths after dark','Pollen carriers','The colony trail','On the wing','Fresh water','Spring legs','Camouflage','Sapsuckers'])
SHELVES=[
"""Seven-spot ladybird|The red covers part and two tucked flight wings open beneath them.
Stag beetle|A pair of forked antlers measures a gap and snaps it shut.
Giraffe weevil|A very long black neck takes a slow look over a scarlet back.
Rhinoceros beetle|A turned horn scoops low before the head lifts.
Tiger beetle|A lean runner pauses after three little bursts of footwork.
Golden tortoise beetle|A pale domed shield rises above a set of tiny gold feet.
Longhorn beetle|Barred feelers reach far past the elytra and sweep outwards.
Acorn weevil|A curved snout taps the ground between two hooked feelers.
Jewel beetle|A pointed iridescent-coloured back parts at the centre and folds shut.
Whirligig beetle|Short front legs steer while flattened paddles sweep behind.""",
"""Swallowtail|Yellow wings with two long streamers open into a broad bow.
Monarch butterfly|The orange sails close over the back and fan out again.
Blue morpho|A flash of blue appears between broad dark borders.
Peacock butterfly|Four large warning eyes tilt towards the light.
Orange tip|Narrow orange corners rise above the pearl hindwings.
Leaf butterfly|A brown folded leaf opens to reveal a brighter upper surface.
Glasswing butterfly|Dark ribs and delicate transparent panels flick out and settle.
Zebra longwing|Long pinstriped forewings brush past each other in slow alternation.
Painted lady|The forewings tremble and the feeding tube curls down.
Chequered skipper|Short checked wings fold to different angles as the front feet shift.""",
"""Luna moth|Long twisting tails trail behind pale green wings.
Rosy maple moth|Pink and butter-yellow fans lift around a woolly collar.
Hummingbird hawk moth|A hovering body leans into a long extended tongue.
Garden tiger moth|A patterned tent spreads to uncover two red lower wings.
Atlas moth|Two hooked tips unfurl above the smaller hindwings.
White plume moth|Slim feather-like lobes spread out to either side of a T-shaped body.
Bee hawk moth|Clear panels flash above a russet and honey striped body.
Elephant hawk moth|Rose-coloured wedges draw together over a pointed tail.
Peppered moth|A mottled pair of broad wings flattens out and shivers.
Silk moth|Two combs of antennae fan open above a thick ivory ruff.""",
"""Honey bee|A loaded worker checks one pollen basket and then the other.
Bumblebee|A heavy furry bee rises slowly on short, beating wings.
Carpenter bee|A smooth dark abdomen swings below violet wing cases.
Blue-banded bee|A quick series of buzzes shakes the striped abdomen.
Orchid bee|Long legs and a folded tongue shift as the green body hovers.
Leafcutter bee|Two strong jaws carry a cut leaf through the air.
Mason bee|A rust-red worker gauges the surface with two short horns.
Wool carder bee|The forelegs comb the air beneath a yellow face.
Mining bee|A pair of broad forefeet rakes backwards in turn.
Cuckoo bee|Patches of pale blue show as the pointed tail dips.""",
"""Leafcutter ant|A leaf nearly twice the height of the worker sways with each stride.
Honeypot ant|A translucent-coloured abdomen swells gently as the antennae check the ground.
Carpenter ant|A brick-red worker follows a trail with two bent feelers.
Trap-jaw ant|Two long jaws wait wide open, close and slowly reset.
Winged ant|Two unequal pairs of wings open over the narrow waist.
Potter wasp|A thin stalk carries a pot-shaped abdomen that swings to one side.
Paper wasp|Long hindlegs tuck under the striped tail during a low pass.
Velvet ant|A wingless, velvet-red wasp scurries and pauses to groom.
Ichneumon wasp|A delicate trailing probe lowers towards the surface.
Cuckoo wasp|A jewel-coloured tail tucks beneath a compact chest.""",
"""Hoverfly|A striped mimic pauses between short sideways flights.
Crane fly|Six very long legs hang below two beating narrow wings.
Bluebottle fly|A metallic blue abdomen rises as the front feet rub together.
Robber fly|A bearded head turns as the spiny forelegs reach forward.
Stalk-eyed fly|Wide eye stalks nod towards different corners of the clearing.
Fruit fly|Ruby eyes face forward as the round, clear wings flick apart.
Mosquito|A narrow body cants up above long stilts and a fine proboscis.
Bee fly|A fluffy round body bobs at the end of a straight feeding tube.
Long-legged fly|An emerald hunter waves a pair of pale flags on its forefeet.
Gall fly|Broad brown window bands make the wing signals easy to see.""",
"""Emperor dragonfly|Two broad pairs of etched wings beat out of time over a blue tail.
Banded demoiselle|Dark wing bands meet above a thread-thin abdomen.
Scarlet darter|A red dragonfly tucks its feet for a short launch.
Mayfly|Upright sails and three thread-like tails rise in a slow dance.
Green lacewing|Two long netted roofs spread above gold eyes.
Antlion adult|Slightly clubbed feelers scan below a pair of speckled sails.
Stonefly|Twin tails wag behind flat folded wings as the feet step.
Caddisfly|Long feelers open to either side of a hairy tent.
Dobsonfly|Arching mandibles move above a pair of smoky patterned wings.
Clubtail dragonfly|A thick yellow tail tip steers a low banking turn.""",
"""Meadow grasshopper|Long folded hindlegs push the body up into a hop.
Leaf katydid|Tall green forewings rub together behind the head.
Field cricket|A bronze pair of ridged wings opens and closes in short bursts.
Mole cricket|Two spade-shaped forelegs dig in opposite strokes.
Conehead|A tall pointed head dips beneath two slender feelers.
Cave cricket|A wingless arch leans back before a high leap.
Painted locust|The two wing covers lift to expose striped fans.
Pygmy grasshopper|A long pointed saddle tips with a tiny skipping stride.
Weta|Heavy thorned legs extend into a deliberate warning kick.
Bush cricket|A curved blade at the tail rocks as the front legs test a step.""",
"""Orchid mantis|Petal-shaped leg flares unfold into a sudden grasp.
Walking stick|A thin branch sways while the front feet search for a foothold.
Leaf insect|Broad flattened legs turn with a veined leaf-shaped abdomen.
Ghost mantis|A torn leaf crest turns above a pair of folded claws.
Spiny stick insect|An armoured abdomen curls up like the tip of a twig.
Earwig|A curved pair of forceps opens behind short leather covers.
Firefly|A lantern at the tip of the abdomen opens and closes in two pulses.
Madagascar hissing cockroach|A ridged back stretches as two long antennae part.
Conehead mantis|Two feathery antennae spread above an angular hood and long arms.
Flower mantis|An eye-spotted fan opens behind the two raised forelegs.""",
"""Green shield bug|A triangular shield tips forward as the feelers cross.
Cicada|Clear roofs lift from a broad ribbed body.
Lanternfly|A spotted cape folds back to show a pair of scarlet fans.
Pea aphid|A round green body tilts between two little tail tubes.
Treehopper|A thorn-shaped helmet tips forward with a short jump.
Water strider|Long middle legs pull back and the rear pair steer.
Assassin bug|A curved beak lowers as two grasping legs reach out.
Cotton stainer|Two crimson patterned covers rise and the black head turns.
Froghopper|A squat wedge launches on two spring-loaded legs.
Lace bug|A filigree hood and two wide lattice panels tilt over a narrow body."""]
assert len(SHELVES)==10 and all(len(s.splitlines())==10 for s in SHELVES)
INDEX=[(10*k+j+1,k,tuple(line.split('|')))for k,ch in enumerate(SHELVES)for j,line in enumerate(ch.splitlines())]
def build(i,story,level):
 from importlib import import_module
 module=import_module(['elytra','parade','mooncloth','nectar','trail','darters','brook','springs','mimics','leaves'][(i-1)//10])
 b=Beetle('Underleaf'+str(i).zfill(3),level,clip=slug(story[0]))
 module.assemble(b,(i-1)%10)
 return b

