"""Thirty-four more two-person stories. Each of the 100 leads has one scene partner."""
from pathlib import Path
import os,json,hashlib,shutil
# A, B, desired interval between marks, inward turn, additional centimetres.
# Each pairing uses one observable action to suggest a response from the partner.
tales=[
(4,91,9,24,5,'A pocket comet','Ravi tilts his mirror. Ellie is a moment too late to catch the little sunspot with her telescope.'),
(48,10,10,48,0,'Who said that?','Mira looks away as the rabbit gives a shake. Something in Zuri’s carrier seems to answer.'),
(8,70,12,24,0,'Please do not ring','Moira catches herself nodding off. Hazel gets the message and greets the next arrival in silence.'),
(49,83,17,24,0,'The late tick','Alf cuts off the orchestra. Kit leans closer to the only player still going.'),
(38,14,8,24,0,'Mind the top tier','Jamie gives up a sliver of pavement. Faye takes it sideways, cherries first.'),
(3,32,13,0,3,'Step number three','A little bump under Tess’s tray. Lars takes the same stair as though it might bite.'),
(6,89,9,24,7,'Two swinging bags','Asha brakes. Ivy tries the same trick a fraction later. Both bags have other plans.'),
(65,9,7,24,0,'The house band','First a rattle in Una’s caddy. Then the pestle. A second shake turns the noise into a tune.'),
(52,5,15,48,0,'The back row','Owen turns the slate towards Dara. She lowers a hand as the smallest word comes into focus.'),
(73,12,8,24,0,'Dry land','Bea takes one last sea leg on the pavement. Ren watches the wave reach the coffee.'),
(15,54,18,24,15,'One more for the tour','Bo waves from the back. Jacob turns round to count the group again.'),
(37,16,-11,48,0,'A spare wheel','Elsa offers the roundest cheese in the shop. Toni checks the rim of the original wheel again.'),
(18,88,11,24,0,'A good nose','Noor turns the tea tin without giving away the label. Sunny compares it to a new pair of tapers.'),
(20,69,12,48,0,'An official decision','Willa offers the last chocolate, then thinks better of it. Omar has his stamp in the air.'),
(81,21,14,24,0,'A fitting for a flower','Mina leans away from the little dress form. Poppy tilts a tulip to see if the flower would fit.'),
(23,97,9,24,5,'False start','June stops a rolling apple in its tracks. Lina checks which little wheel would have won.'),
(56,24,12,24,0,'The missing frond','A fleck leaves Esmé’s brush. Evan turns the fern to see if anything else is missing.'),
(25,93,14,24,0,'Higher, please','Sol ducks under a low beam. Tali turns the model house to inspect the door.'),
(27,30,14,48,0,'Leave that leaf','Will spots a last leaf. Mai holds a palm out. Something small is growing under it.'),
(80,28,11,24,0,'Down here','Drew ducks to see past the buoy. Rosa obliges by lowering an entire garden to eye level.'),
(31,95,12,0,0,'Is the floor level?','Mika sights along a plane. Maya checks the waterline in the sample rack before answering.'),
(98,33,9,24,0,'The quiet corner','Ash inches the computer towards the window. Ria hears a little hum follow it.'),
(34,94,11,24,7,'A new lake','Benji tests for a second drop. Noah is already picking a route around the puddle.'),
(35,82,9,24,0,'A colour match','Frida finds paint on one heel. Sal offers a shoe for comparison. The other heel is still clean.'),
(36,85,10,48,0,'The customer in the glass','Hugo traces the edge of a spotless pane. Robin spots a familiar face waiting on the other side.'),
(40,75,12,24,12,'The little beacon','Dev checks the lamp before heading home. Pip looks up for an answer from across the lake.'),
(47,44,12,48,0,'An accidental signature','Vik lowers the lamp. Etta turns the pot until a thumbprint steals the show.'),
(68,51,11,24,0,'Top shelf','Lula peers round a parcel to find the number. Leila looks up. This address is a shelf.'),
(53,61,12,24,0,'Return address','Nia finds a card out of order. Jasper’s wave stops halfway as he recognises the handwriting.'),
(55,99,13,24,8,'Where we used to live','Paz turns the globe towards home. Indy tips a much smaller patch of land into view.'),
(57,74,7,48,0,'The soloist','Suri marks the entrance with a free hand. The fish jumps before Yuri can take a bow.'),
(84,58,15,24,0,'The secret title','Amal catches the light in the ring box. Remy borrows it to make a hidden title appear.'),
(76,78,17,24,0,'A shorter crossing','Eden traces a careful route round the bend. A dragonfly takes a shortcut to Ruth’s hand.'),
(77,86,10,24,0,'At the other end','Zane searches for the loose end of a thread. Mae follows a knot all the way to the edge of the loom.')]
def records(people):
    table=[]
    for i,(a,b,beat,angle,extra,title,story)in enumerate(tales,17):
        off=beat+people[a-1]['frame']-people[b-1]['frame']
        assert abs(off)<=36 and angle in (0,24,48)and 0<=extra<=80,(i,off)
        assert 1<=off+people[b-1]['frame']<=96
        table.append(dict(left=a,right=b,delay=off,angle=angle,extra=extra,title=title,story=story))
    return table
def write():
    sw=Path(os.environ['SW'])/'stories'
    record=Path(os.environ['SQA'])/'Stories'
    initial=Path(os.environ['QA'])
    incoming=initial.parent/'Duet-Examples'
    lib=sw/'interface/Duets'
    for d in [sw,record,lib,sw/'tests',sw/'previews']:d.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(initial/'Envelope.json',record/'Envelope.json')
    js=(initial.parent/'Duet-Examples/Cast.js').read_text()
    items=json.loads(js.split('globalThis.Ensemble=')[1].split(';\n')[0])
    old=json.loads(js.split('globalThis.Scenes=')[1].split(';\n')[0])
    current=records(items)
    parts=old+current
    assert len(parts)==len({a['title']for a in parts})==50
    assert sorted(a[k]for a in parts for k in ('left','right'))==list(range(1,101))
    (record/'Sequence.json').write_text(json.dumps(parts,indent=1))
    print('ROLES',len(items),'SETS',len(parts))
    more=json.dumps(parts,separators=(',',':'),ensure_ascii=True)
    (lib/'Cast.js').write_text(js.split('globalThis.Scenes=')[0]+'globalThis.Scenes='+more+';\n')
    shutil.copyfile(incoming/'Assemble.js',lib/'Assemble.js')
if __name__=='__main__':write()

