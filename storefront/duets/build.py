"""Write the English, file:// duet workbench. No model data is embedded."""
from pathlib import Path
import os,json,hashlib,shutil,math
src=Path(__file__).resolve().parent
orig=Path(os.environ['TW'])/'Readback/Town-at-Work'
report=Path(os.environ['QA'])
output=Path(os.environ['PAIR'])/'Duets'
output.mkdir(exist_ok=True,parents=True)
bounds=json.loads((report/'Envelope.json').read_text())
fields='number person job kit team frame note moment code model sha256'.split()
limits='low high radius height'.split()
actors=[]
for n,(p,e)in enumerate(zip(json.loads((orig/'Catalogue.json').read_text())['roles'],bounds['actors']),1):
    assert p['number']==e['n']==n and p['model']==e['model']
    assert p['sha256']==e['sha256']==hashlib.sha256((orig/p['model']).read_bytes()).hexdigest()
    actors.append(dict(**{k:p[k]for k in fields},**{k:e[k]for k in limits}))
assert len(actors)==100
duets=[
    (13,45,32,24,0,'The last bar','The spoon gives the downbeat. The dancer tries it with one heel, slippers still in hand.'),
    (7,22,2,24,0,'Slow lane','One foot finds an old hopscotch square. A trowel traces a safer route for a snail.'),
    (87,63,34,48,0,'The smallest crossing','A pocket train leaves the platform. The crossing guard gives it the full right of way.'),
    (11,17,-4,24,0,'Mind the duck','A shoe lifts. The waiter makes room with an open palm, keeping the cloche well clear.'),
    (39,2,11,48,0,'Lost and found','The key rack tilts. Someone who was halfway out of the door remembers something.'),
    (1,60,16,48,0,'A beat of silence','The notebook drops a little. Wait for the other hand to fall as the joke catches up.'),
    (59,66,19,24,4,'After you','Blocks and a coil of hose meet at a narrow corner. One person waits for the other to go first.'),
    (26,64,28,0,0,'The last leaf','A seed seller feels the air change. A leaf slips out from under the broom.'),
    (90,72,28,24,25,'Across the water','A hat tips from the shore. On the next beat, a hand answers from the ferry.'),
    (96,29,10,24,0,'Listen closely','A recorder follows a cricket under the steps. A call from behind distracts the ranger.'),
    (42,46,15,48,0,'One more bow','The violin is packed away. A last cheer and a softened stop signal bring the player back.'),
    (62,67,4,24,0,'Last stop','The driver bends a knee to brace for a jolt. A passenger too short to see over the rail has a question.'),
    (41,43,-24,48,0,'A better light','A photographer sidesteps out of the sun. The painter takes another look at the sitter.'),
    (92,19,10,0,2,'When the wind drops','One open hand goes still. Something at shoulder height has other plans for the honey.'),
    (71,79,10,24,0,'A useful wave','A small hull tries out a wave in midair. The coach shows where to pause between strokes.'),
    (100,50,23,48,0,'On the air','A raised hand counts in the room. The singer offers the last word to the crowd.'),
]
scenes=[]
for a,b,delay,angle,extra,title,story in duets:
    assert 1<=a<=100 and 1<=b<=100 and a!=b and abs(delay)<=36 and angle in (0,24,48)
    assert 1<=actors[b-1]['frame']+delay<=96
    scenes.append(dict(left=a,right=b,delay=delay,angle=angle,extra=extra,title=title,story=story))
def js(d):return json.dumps(d,ensure_ascii=True,separators=(',',':')).replace('</','<\\/')
(output/'Cast.js').write_text('// Town at Work 1.0.0 directory and measurements. Art data © Pajama Miniatures.\n'+
  'globalThis.Ensemble='+js(actors)+';\nglobalThis.Scenes='+js(scenes)+';\n')
for f in ('Assemble.js','Motion.js','Stage.js','Duets.html','Duets.css','Duets.js','Notes.txt'):
    if (src/f).exists():shutil.copyfile(src/f,output/f)
# Named Blender views share a locked camera and a fixed border in the browser.
views={}
if (report/'Native.json').is_file():
    records=json.loads((report/'Native.json').read_text())['scenes']
    layouts=json.loads((report/'Exports.json').read_text())['cases'][:len(scenes)]
    assert len(records)==len(scenes)==len(layouts)
    for rec,setup in zip(records,layouts):
        assert rec['glb']==setup['name']
        if 'size' not in rec:continue
        key='/'.join(str(x)for x in (setup['left'],setup['right'],setup['angle'],setup['stage']['mm']))
        x,y,z=rec['camera_target']
        views[key]=dict(yaw=math.radians(rec['yaw']),tilt=math.atan2(1.42,9),width=rec['size'][0],height=rec['size'][1],target=[x,z,-y])
stage=(src/'Stage.js').read_text()
assert stage.count('const namedViews={};')==1
(output/'Stage.js').write_text(stage.replace('const namedViews={};','const namedViews='+js(views)+';'))
shutil.copyfile(orig/'Builder/GPL-3.0-or-later.txt',output/'GPL-3.0-or-later.txt')
assert all(not any('\u3400'<=c<='\u9fff'for c in f.read_text())for f in output.iterdir()if f.is_file())
print('DUETS',len(actors),len(scenes),len(list(output.iterdir())))

