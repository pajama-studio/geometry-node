"""Workday vignettes. Distances are millimetres. Short rotations are degrees."""
from dataclasses import dataclass
from pathlib import Path
@dataclass
class Cue:
    n:int
    title:str
    note:str
    timing:str
    hips:tuple       # X, Y and downward weight shift
    torso:tuple      # pitch, sideways lean, yaw about Z
    eyes:tuple       # pitch, tip and yaw from the supplied gaze
    cargo:tuple      # XYZ, pitch, roll and extra swivel
    gesture:tuple    # reach, swing open, fold, wrist turn and curl
    step:tuple       # stepping leg, X Y Z in the air

cards={}
def cue(n,title,note,timing,hips,torso,eyes,cargo,gesture=(0,0,0,0,0),step=(0,0,0,0)):
    assert n not in cards
    cards[n]=Cue(n,title,note,timing,hips,torso,eyes,cargo,gesture,step)

cue(1,'Leave a beat','The journal drops out of the way to give someone space to finish a thought.','listen',
    (57,-20,43),(9,4,13),(9,12,14),(-36,16,-72,11,-12,-9),(-14,5,-3,31,9))
cue(11,'Save the crust','A duck darts past. The tray comes in and the nearest shoe lifts to let it through.','skip',
    (59,26,65),(-10,2,20),(34,-9,-31),(7,-28,58,-6,1,-5),step=(-1,-68,65,91))
cue(21,'The bent stem','A sideways glance catches a drooping tulip. The free fingers rise to check it.','study',
    (-48,-15,53),(4,1,7),(21,-9,11),(-52,-50,7,7,17,-5),(4,-9,-27,23,3))
cue(38,'After you','The pole moves to the curb as its owner shuffles sideways to let somebody pass.','yield',
    (-55,32,57),(-3,-8,-23),(5,11,24),(-72,37,26,0,-8,0),(-12,30,-19,22,-2),(1,128,49,59))


# Care. The beat before someone speaks, and the seconds between appointments.
cue(2,'Forgot the keys','A half step out, then a sudden glance back at the door.','double',
    (-67,4,42),(2,-2,-24),(-1,10,-31),(46,-8,14,4,-6,-7),(-17,9,-7,17,4),(1,43,-63,39))
cue(3,'Over the threshold','A raised sill catches a shoe. The bandages stay level through the recovery.','rock',
    (71,14,48),(4,1,12),(21,-8,-7),(22,-8,57,-3,1,-7),step=(-1,-18,-88,69))
cue(4,'A wandering sunspot','An idle turn of the mirror sends a fleck of light up the wall.','glide',
    (46,-21,35),(-6,7,18),(-19,-11,13),(51,-33,72,-19,32,17),(26,13,24,22,8))
cue(5,'Read the tiny print','A raised hand sinks slowly while the smallest line comes into focus.','wait',
    (-46,-27,18),(9,-6,-15),(7,11,-12),(39,-7,-38,5,2,19),(-26,15,-47,-34,6))
cue(6,'Too much momentum','The bag swings past the stopping point and a palm opens to steady the landing.','catch',
    (78,-28,65),(8,3,24),(2,-9,28),(41,-42,46,19,-8,-11),(18,32,-17,-14,-9),(-1,-103,52,77))
cue(7,'Hopscotch','An old chalk square is still there on the pavement. One foot finds it.','skip',
    (-73,-22,58),(4,-5,-16),(19,16,-28),(-44,7,29,2,-11,8),step=(1,58,112,104))
cue(8,'Heavy eyelids','A sleepy nod gives way to a little start, careful of the folded cloth.','listen',
    (36,9,59),(8,4,15),(16,12,5),(-38,16,41,11,-11,-15),(-6,4,3,25,2))
cue(9,'Find the rattle','A soft rocking turn to listen for a loose pestle.','echo',
    (39,-2,37),(-5,6,-13),(19,-15,-9),(-58,-14,56,-7,6,23),(14,10,39,-26,7))
cue(10,'Cat on the inside','A rustle in the carrier interrupts a conversation mid-gesture.','peek',
    (-46,8,48),(9,5,14),(25,-13,23),(61,-21,71,3,1,-8),(-19,11,4,28,9))

# Breakfast, somebody else's birthday, an unexpected change of plans.
cue(12,'Mind the foam','A full cup passes underneath an imaginary sleeve. The gaze follows the rim.','pass',
    (38,-19,58),(2,4,22),(16,7,-26),(17,-45,-33,-3,1,-17),(-17,20,-24,18,-4))
cue(13,'One more bar','A wooden spoon conducts the last notes of a tune coming through an open window.','flourish',
    (-69,22,39),(-6,-2,-17),(-12,10,21),(-89,-32,89,-29,-22,30),(29,22,-28,27,3),(1,78,50,55))
cue(14,'Through the revolving door','A sideways slide to protect an especially tall cake.','yield',
    (65,17,46),(1,-5,-23),(11,-8,21),(29,-39,34,2,-1,16),(23,22,34,-17,3),(-1,-108,31,57))
cue(15,'Your change','Someone calls from behind. A raised hand goes back toward the counter.','double',
    (45,-6,38),(5,4,24),(4,-4,29),(-30,12,2,5,11,-16),(-27,14,-42,33,6))
cue(16,'A good weight','The wheel comes up twice, just enough to guess its weight.','double',
    (-39,16,63),(-4,-5,13),(18,11,-16),(-37,-20,92,2,-3,-13))
cue(17,'Narrow squeeze','An open palm marks a gap while the cloche slips sideways through it.','glide',
    (68,12,39),(4,2,23),(1,-14,7),(71,-13,57,2,2,14),(12,7,-23,33,9),(-1,-73,71,58))
cue(18,'The hidden label','A tin turns toward the light and the free hand tips in silent judgment.','study',
    (-54,-16,33),(8,-9,11),(20,14,26),(-66,-9,53,-5,-6,41),(-8,21,3,-29,4))
cue(19,'Not so fast','A visitor at shoulder height is tracked without spilling the honey.','watch',
    (-56,14,33),(-8,-8,23),(-7,-12,21),(26,6,18,-2,3,-11),(38,24,32,16,-3))
cue(20,'Only one left','The box tips to show a particular chocolate, then hesitates and comes back.','offer',
    (53,-31,33),(10,3,-19),(14,6,28),(-31,-54,2,7,-3,7))


# A detour through the allotments.
cue(22,'Snail crossing','A trowel draws a little detour in the air over a very slow pedestrian.','tiptoe',
    (76,-23,52),(13,1,-21),(22,-8,17),(-46,-34,-59,41,-18,-9),(14,28,-14,33,6),(-1,-106,-53,71))
cue(23,'The rolling apple','A quick adjustment of the crate traps a loose apple in the corner.','catch',
    (-44,-24,57),(3,-4,16),(21,11,-20),(56,-42,25,7,7,-4))
cue(24,'Sides reversed','The fern is nearly symmetrical. A long turn reveals one missing frond.','watch',
    (14,-29,42),(7,-7,21),(19,12,14),(-31,-61,49,14,7,-31),(13,-5,-23,24,8))
cue(25,'Low eaves','A quick duck under the edge of the shed, then a look to see how close it was.','dodge',
    (-43,-31,74),(12,-8,-14),(-19,13,-30),(71,-35,2,-3,4,6),(2,17,-26,22,3))
cue(26,'Testing the wind','The empty palm turns to feel which way the seeds would blow.','float',
    (-25,3,27),(-7,-4,22),(-7,11,32),(26,15,-41,4,9,-12),(21,14,-24,-34,-7))
cue(27,'Missed a leaf','Already heading home, a glance comes back down to one last leaf.','double',
    (66,25,44),(-4,-3,-22),(32,14,-24),(-31,-29,39,9,-8,21),(35,18,15,25,8),(-1,-45,79,61))
cue(28,'Smallest first','The tray dips to the height of a much shorter visitor.','bow',
    (31,-34,66),(13,2,11),(16,9,-8),(16,-12,-48,5,-2,6))
cue(29,'Over in the reeds','A bird calls from behind before the binoculars are ready.','peek',
    (-63,-8,38),(-3,-8,22),(-16,4,29),(-38,-17,71,-11,-7,-24),(31,29,27,26,6),(1,39,37,44))
cue(30,'A good place to stop','Partway past a promising patch the basket goes still and the free palm opens.','listen',
    (-58,-12,61),(11,-5,-15),(23,-12,-21),(28,-5,23,-4,9,-22),(-18,21,13,26,3))

# Side streets and the repair yard.
cue(31,'Does it sit flat','The plane is sighted along its edge, with a small sideways shift of the head.','study',
    (27,-27,64),(8,8,-15),(16,14,18),(-35,-14,74,-5,-8,22),(-17,12,-23,18,7))
cue(32,'The last stair','A deliberate step up, then a slow settle under the load.','wait',
    (-73,-16,61),(8,-2,-9),(15,-7,18),(21,-22,42,2,3,5),step=(1,36,-94,102))
cue(33,'Faint hum','A noise just off to one side brings a head tilt and a pause in the conversation.','listen',
    (-49,17,27),(-4,-7,18),(5,-13,-24),(-63,12,-54,24,-23,8),(-14,4,-14,37,9))
cue(34,'A tiny leak','A hand turns palm up to see whether the next drop will land in it.','tap',
    (51,-27,60),(9,-8,-22),(18,9,-15),(4,5,-32,24,13,-19),(46,19,37,-31,-6))
cue(35,'Paint on my shoe','The heel hovers for a second look at a new spot of colour.','peek',
    (75,-16,54),(8,3,-17),(26,-12,14),(-57,-15,13,-3,-9,5),(6,31,-9,33,7),(-1,-46,-95,91))
cue(36,'Where is the edge','Fingertips feel for the invisible edge of a clean pane.','glide',
    (-34,-26,38),(6,4,-17),(6,-14,-18),(36,14,32,9,-12,16),(22,13,-24,40,-8))
cue(37,'A wheel out of true','An eye comes down level with the rim as the wheel tilts a fraction.','study',
    (39,-18,55),(9,4,12),(18,-13,-8),(-17,-51,47,14,9,11))
cue(39,'Which key rang','The key rack tilts one way. An ear dips the other way.','double',
    (51,17,31),(-5,3,-22),(16,-16,-18),(-3,-31,67,11,-19,22),(26,13,32,-29,11))
cue(40,'Still on','Halfway through a turn home, the lamp gets a last look.','yield',
    (-75,9,48),(8,4,-18),(26,13,36),(46,-36,72,9,17,-14),(-21,17,-13,23,4),(1,83,58,47))


# Backstage and out on the square.
cue(41,'Someone just moved','The brush pauses in midair. A small shift finds the sitter again.','catch',
    (64,14,44),(-2,6,17),(7,14,21),(46,-31,73,15,21,-14),(-8,31,-11,24,9),(-1,-64,29,62))
cue(42,'There is an encore','The case is halfway to the door when a last cheer turns the player around.','echo',
    (-68,-13,44),(8,-4,-24),(-7,9,-32),(47,-24,28,16,13,-14),(-19,8,-31,29,9),(1,64,74,61))
cue(43,'The moving shadow','Instead of raising the camera, a sidestep takes the photographer out of the light.','yield',
    (67,-14,53),(12,6,-13),(21,-9,-12),(-64,-43,18,19,-11,13),(24,24,31,34,5),(-1,-122,5,43))
cue(44,'The thumbprint','A cup turns until the mark left in the clay catches the sun.','float',
    (-33,-28,51),(7,3,18),(16,14,28),(-37,-41,57,-4,11,-32),(-8,13,-14,16,5))
cue(45,'Wrong shoes','The slippers are still in both hands. A tiny heel lift tries the rhythm anyway.','tap',
    (72,17,38),(-7,4,22),(27,-11,-26),(-36,-5,35,4,-2,8),step=(-1,-22,115,104))
cue(46,'Keep the mistake','A stop gesture melts into a signal to carry on.','double',
    (-37,-23,45),(8,-5,24),(6,9,19),(-46,-25,-42,17,-12,-11),(17,28,-25,41,9))
cue(47,'Under the seats','A work lamp lowers. One hand balances against the imagined seat in front.','bow',
    (-55,-31,66),(12,-7,-17),(18,15,-23),(-38,-22,-41,22,-24,17),(47,15,17,-29,-4))
cue(48,'Not my idea','The puppet gives a little shake while its owner looks away with an open palm.','echo',
    (47,5,29),(-3,4,18),(-6,12,-34),(44,-34,59,-11,23,-34),(12,17,-32,39,-6))
cue(49,'Still counting','The baton lowers but the free fingers keep time for another beat.','tap',
    (37,13,39),(4,4,-9),(9,-12,25),(-27,-41,-77,39,-27,14),(-9,17,-16,34,11))
cue(50,'Your turn now','The microphone swings away from the singer toward a voice in the crowd.','pass',
    (-66,-28,52),(7,-3,21),(1,-6,18),(19,-73,71,28,23,-32),(31,32,7,17,-5),(1,74,52,69))

# Books and the people around them.
cue(51,'A familiar spine','A title just above eye level stops the return cart for a second.','peek',
    (51,2,28),(-7,7,-14),(-21,11,23),(-9,8,-21,1,-3,-3))
cue(52,'The other way up','A half turn of the slate invites the back row to get a better look.','offer',
    (49,-21,39),(6,4,-22),(7,4,-29),(-56,-38,51,13,-12,37),(3,28,-21,32,7))
cue(53,'Card out of place','An index drawer is studied from one side, then from the other.','double',
    (-49,-23,49),(10,-5,11),(18,13,-24),(36,-43,56,6,-3,-11))
cue(54,'One short','The pennant settles as the guide turns back to count the group once more.','wait',
    (52,17,33),(-5,8,22),(4,9,33),(-24,-13,-45,16,-12,-19),(-12,19,-14,26,10))
cue(55,'Spin the world','The globe turns toward a remembered place, followed by a look into the distance.','glide',
    (41,-11,36),(3,5,-19),(-9,-14,23),(-37,-47,8,5,-4,-43),(-17,16,-13,29,3))
cue(56,'A wandering fibre','A flick of the brush sends a speck into the air, then the eyes lose it.','flourish',
    (-58,22,31),(-7,-6,24),(-18,8,29),(-74,-34,92,-17,-18,29),(22,13,23,13,11))
cue(57,'Silent rehearsal','The bell stays upright while the other hand marks a difficult entrance.','rock',
    (72,12,49),(9,3,-13),(5,-11,24),(-23,6,-18,3,-2,7),(-35,18,-28,32,6),(-1,-42,-53,59))
cue(58,'Raking light','The cover tips until a blind impression can just be seen.','study',
    (42,-21,59),(8,4,-14),(19,-11,-26),(-23,-42,71,-9,-19,28),(39,5,22,-14,7))
cue(59,'One tower coming through','A tray of blocks passes a corner at a very deliberate pace.','tiptoe',
    (-76,-3,67),(2,-4,-21),(17,9,6),(33,-23,37,1,-2,4),step=(1,89,-59,73))
cue(60,'Wait for the laugh','The open hand comes down a little as a delayed joke lands.','listen',
    (-31,22,56),(-9,-6,18),(-8,-10,22),(33,8,-49,5,7,-12),(-27,11,-28,-21,8))


# A few seconds between stops.
cue(61,'The familiar envelope','Mid-wave, a handwriting style on the top envelope catches the eye.','peek',
    (-38,-7,36),(7,-4,-16),(20,11,-9),(23,-26,58,-8,-7,-17),(-23,7,-31,28,5))
cue(62,'One stop early','A bend of the knees anticipates the jolt before the tram even starts.','rock',
    (-51,31,65),(-8,-3,18),(9,12,-27),(18,-39,26,-17,21,-29),(-14,9,-17,23,5))
cue(63,'One more cyclist','The paddle starts to come down, then a second look holds it there.','double',
    (45,6,38),(3,5,23),(3,-7,32),(-52,-43,-38,16,-13,-11),(-33,17,-19,19,2))
cue(64,'Follow the breeze','A leaf escapes in a gust. The broom and a trailing foot change course.','skip',
    (-71,-21,47),(7,-4,18),(21,8,26),(48,-22,66,9,13,-16),(29,26,19,-9,6),(1,94,4,73))
cue(65,'Whose bottle','An object in the caddy rattles. One palm asks the question before the head turns.','echo',
    (33,7,38),(2,5,-23),(13,13,27),(-51,-41,48,-4,6,12),(14,18,-14,38,-6))
cue(66,'The firehouse cat','A sleeping cat blocks the step. The coil shifts sideways for a quiet detour.','tiptoe',
    (-68,3,53),(4,-5,-14),(18,8,-19),(28,-36,26,2,-3,-8),step=(1,91,-48,85))
cue(67,'A fare in buttons','The head tips toward a very small passenger and a surprising offer.','listen',
    (51,-28,62),(12,5,-12),(16,12,18),(25,-27,-56,6,8,16),(-17,16,-34,-8,4))
cue(68,'Behind the parcel','A sideways peek past the boxes checks the number on a door.','peek',
    (54,-26,44),(5,8,-21),(-9,10,-14),(-49,-41,31,6,2,9))
cue(69,'A theatrical pause','The stamp rises. The person on the other side has one more thing to say.','wait',
    (-43,8,32),(-4,-5,13),(5,-7,27),(-26,-11,84,18,-17,31),(-11,23,-13,28,7))
cue(70,'No need to ring','The bell stays quiet. A small acknowledgement reaches across the room first.','bow',
    (24,-21,46),(12,7,21),(8,5,13),(24,-23,-28,1,4,-17),(42,29,24,-27,5))

# Along the lake.
cue(71,'First float','A tiny hull rides an imaginary wave before it goes near the water.','rock',
    (42,-5,45),(5,-5,-12),(21,-8,11),(-39,-57,42,5,9,4))
cue(72,'Who waved first','The flag stays low as a bare hand answers someone on a distant balcony.','echo',
    (-45,17,26),(-7,-4,-19),(-17,7,-17),(33,-28,-41,17,18,-8),(38,31,-14,41,-6))
cue(73,'Rolling deck','The rope stays tucked in while the free arm goes wide for balance.','glide',
    (-66,12,51),(-4,-7,14),(14,9,-22),(-19,4,36,-7,11,-13),(52,42,13,-22,5),(1,105,28,57))
cue(74,'A lively one','A sudden jolt in the catch brings the two palms up together.','catch',
    (61,25,65),(-9,4,-13),(31,9,19),(27,-39,68,3,-6,-11))
cue(75,'Between flashes','The lantern stays down at hip level. The gaze searches far above it.','watch',
    (-63,13,36),(-8,-8,17),(-14,-11,26),(63,-37,18,-3,-8,-12),(13,22,-24,18,3),(1,46,29,42))
cue(76,'Just around the bend','The tube traces the bend of a channel while a foot finds the next plank.','pass',
    (74,-14,49),(7,4,19),(11,8,19),(51,-45,15,34,23,-16),(18,19,24,22,7),(-1,-49,-87,67))
cue(77,'Follow the thread','A stray end must be out there somewhere. The open hand searches further away.','float',
    (-44,-7,39),(7,-4,-23),(13,11,-26),(22,-23,42,-5,14,19),(29,39,-19,24,10))
cue(78,'Dragonfly landing','The test kit is held steady as the free palm rises to meet a visitor.','wait',
    (-35,-21,57),(11,2,17),(13,7,33),(-21,-14,-31,4,7,-19),(14,18,-17,36,-11))
cue(79,'Hold that beat','One hand marks the pause after an imaginary stroke. The paddle drifts forward.','tap',
    (47,-17,38),(7,4,-16),(4,-12,-26),(48,-33,42,18,12,-14),(-27,18,-19,-33,4))
cue(80,'Low bridge','The head ducks first. The mooring buoy follows a moment later.','dodge',
    (58,-24,72),(12,8,-22),(-4,-13,-21),(-43,-32,-38,9,-14,23),(-12,13,-27,21,8))


# Things made, mended and given away.
cue(81,'Same silhouette','The little dress form leans one way. Its maker tries the opposite angle.','echo',
    (-49,-16,45),(7,-7,-13),(19,14,11),(58,-31,35,13,17,-14),(-13,15,-27,23,9))
cue(82,'A matching pair','One shoe comes forward for a quick comparison with the one in hand.','study',
    (69,-21,51),(9,2,-12),(26,11,-9),(-37,-36,-18,12,-13,-22),(26,19,33,-29,4),(-1,-39,-103,71))
cue(83,'The long second','An ear dips in, waits, and pulls back at the sound of a tick.','wait',
    (48,-12,48),(6,7,-11),(18,14,8),(-23,-49,46,4,2,6))
cue(84,'There it is','A tiny change in the angle of the box brings the stone to life.','double',
    (-39,4,32),(6,-4,17),(16,-9,11),(-51,-36,66,7,13,-16),(17,21,-13,34,8))
cue(85,'A passing reflection','A reflected face appears in the window. The pole follows a half beat late.','peek',
    (61,18,42),(-5,6,21),(-3,-11,18),(-54,-31,17,14,-7,-19),(-8,15,-17,31,6))
cue(86,'Where the knot went','The small loom turns edge on to trace a lost end.','study',
    (-54,-16,51),(8,-4,12),(17,-13,-11),(26,-49,37,8,12,-9))
cue(87,'All aboard','An open palm marks the departure of a train still small enough to hold.','flourish',
    (71,8,37),(-6,5,-19),(16,11,-22),(-64,-39,33,1,3,-13),(-21,34,-36,-31,5),(-1,-57,108,75))
cue(88,'Straight enough','The tapers tip to one side for inspection, and the other hand gives its verdict.','watch',
    (26,-15,42),(4,7,13),(9,14,17),(27,-34,52,6,-21,14),(-14,21,-4,37,9))
cue(89,'Not used to the weight','The satchel gathers momentum on a turn, pulling the empty arm out for balance.','rock',
    (71,-13,48),(4,3,17),(19,-14,-22),(-59,-39,45,9,-13,16),(36,39,14,22,6),(-1,-89,43,77))
cue(90,'In lieu of a bow','The hat tips toward a friend on the other side of the street.','bow',
    (39,-23,61),(11,5,17),(9,-6,15),(26,-43,37,17,12,-22),(-19,11,-21,14,3))

# Night shift and the weather report.
cue(91,'Already gone','The telescope lags behind an unexpectedly quick shooting star.','dodge',
    (-44,18,29),(-8,-4,23),(-19,-6,31),(-26,-37,53,-8,-9,21),(16,27,-8,34,-3))
cue(92,'A sudden lull','A raised hand pauses at the precise instant the wind drops.','float',
    (44,-12,29),(1,6,-21),(-7,13,23),(54,-18,47,12,15,22),(7,25,-19,17,3))
cue(93,'The view from the kitchen','The model house turns to check which window faces the lake.','glide',
    (38,-24,59),(8,4,-13),(17,11,-19),(-31,-48,43,4,-2,13))
cue(94,'Skip the puddle','A wet patch calls for a careful change of footing and a much higher hammer.','tiptoe',
    (72,8,57),(8,3,14),(26,-12,-28),(-61,-41,77,23,-12,7),(41,27,24,19,8),(-1,-77,-92,89))
cue(95,'Last drop','A sideways dip puts the liquid at eye level without tipping the rack.','wait',
    (28,-26,73),(11,6,12),(18,-12,19),(16,-33,66,1,1,-23),(-15,13,9,-21,8))
cue(96,'The shyest sound','The recorder leads the way to the faint sound of a cricket under a step.','listen',
    (-52,-29,61),(12,-7,-17),(16,-14,-22),(-43,-24,-21,13,-11,17),(-16,8,-12,29,11))
cue(97,'One wheel sticks','A slow rock of the little rover to see which wheel touches down first.','rock',
    (-46,3,43),(4,-6,17),(18,11,16),(28,-49,47,6,13,-8))
cue(98,'Where did the signal go','A speculative sideways step carries the laptop closer to the open window.','yield',
    (-76,-15,47),(4,-3,-16),(-7,11,28),(22,-37,22,4,7,19),(34,29,28,16,7),(1,96,26,65))
cue(99,'The missing hill','The terrain tips into view. A glance toward the horizon checks the outline.','watch',
    (45,-4,33),(-4,6,-18),(-11,13,19),(-24,-57,48,9,-5,4))
cue(100,'A moment of dead air','An outstretched hand counts an extra beat before the microphone comes back.','offer',
    (-42,-19,41),(5,-6,19),(1,-13,17),(-55,-53,64,17,12,-17),(27,29,-9,33,8))

assert set(cards)==set(range(1,101))
assert len({x.title for x in cards.values()})==len({x.note for x in cards.values()})==100

