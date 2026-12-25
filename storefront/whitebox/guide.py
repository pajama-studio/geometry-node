"""Build the complete offline handbook. Every image is a product render or a captured frame."""
from pathlib import Path
import csv, html, json, os, shutil
from PIL import Image
D=Path(__file__).resolve().parent
K=Path(os.environ['K']); O=Path(os.environ['O']); W=Path(os.environ['W'])
M=O/'Listing'/'Media'; H=K/'Guide'; V=H/'Views'
V.mkdir(exist_ok=True, parents=True)
for name in ('ART-LICENCE.txt','SOFTWARE.txt','README.txt'):
    shutil.copyfile(D/name,K/name)
for name in ('review.js','guide.css','parts.js'):
    shutil.copyfile(D/'web'/name,H/name)
for name in ('first_play_transfer.py','GPL-3.0-or-later.txt','TakeCheck.gd','TakeCheck.tscn'):
    (K/'Transfer').mkdir(exist_ok=True)
    shutil.copyfile(D/name,K/'Transfer'/name)
esc=html.escape
def a(href,name,cls='',attr=''):
    style=f' class="{cls}"' if cls else ''
    return f'<a href="{esc(href)}"{style}{attr}>{name}</a>'
def button(href,name,primary=False):
    return a(href,name,'button primary' if primary else 'button')
def shot(n,caption,alt='',front=False,initial=False):
    f,=M.glob('%02d-*.jpg'%n)
    shutil.copyfile(f,V/f.name)
    with Image.open(f) as im:w,h=im.size
    path=('Guide/' if front else '')+'Views/'+f.name
    img=f'<img src="{path}" width="{w}" height="{h}" alt="{esc(alt or caption)}" loading="{"eager" if initial else "lazy"}">'
    return f'<figure class="shot">{a(path,img)}<figcaption>{esc(caption)}</figcaption></figure>'
def row(l,r):return f'<div class="row"><div>{l}</div><div>{r}</div></div>'
def table(cols,body):
    head=''.join(f'<th scope="col">{col}</th>' for col in cols)
    items=''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{v}</td>' for v in r[1:])+'</tr>' for r in body)
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{items}</tbody></table></div>'
def links(lst):return '<div class="linkrow">'+''.join(a(url,name) for url,name in lst)+'</div>'
def keys(names):return ' '.join(f'<kbd>{k}</kbd>' for k in names.split())
paths={'Start':'START.html','Courses':'Guide/Courses.html','Parts':'Guide/Parts.html','Rigs':'Guide/Runners.html','Review':'Guide/Review.html'}
def page(name,title,contents,script=None):
    front=name=='Start';prefix='' if front else '../';u='Guide/' if front else ''
    nav=''.join(a(prefix+p,label,'',' aria-current="page"' if label==name else '') for label,p in paths.items())
    js=(f'<script defer src="{script}.js"></script>' if script else '')
    document=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light"><meta name="referrer" content="no-referrer">
<title>{esc(title)} · First Play</title>
<link rel="icon" href="{prefix}Godot/mark.svg"><link rel="stylesheet" href="{u}guide.css">{js}</head>
<body><header><a class="brand" href="{prefix}START.html"><img src="{prefix}Godot/mark.svg" width="32" height="32" alt="">First Play</a>
<nav aria-label="Handbook">{nav}</nav></header>
<main>{contents}</main><footer><span>Pajama Miniatures &nbsp; / &nbsp; First Play &nbsp; 1.0.0</span>
{a(prefix+'FILES.csv','File list')}{a(prefix+'ART-LICENCE.txt','Art licence')}{a(prefix+'SOFTWARE.txt','Software')}{a(prefix+'Transfer/GPL-3.0-or-later.txt','Add-on GPL')}</footer></body></html>
"""
    (K/paths[name]).write_text(document,encoding='utf-8')
def start():
    b=f"""<div class="hero"><div><div class="tag">Third-person whitebox kit</div>
    <h1>First Play</h1><p class="lead">Would you try that jump again?</p>
    <p>Start with a white course and a single grey runner. Move the landing by one metre. Replay the same inputs and watch what changes.</p>
    <div class="actions">{button('#run','Run the course',True)}{button('Guide/Parts.html','Browse 121 parts')}</div></div>
    {shot(1,'The fork · 2.50 m gap','A grey runner crossing a white gap, with the detour behind.',True,True)}</div>
    <section id="run"><div class="tag">01 &nbsp; / &nbsp; First minute</div><h2>Try the full route.</h2>"""
    b+=row("""<ol><li>Extract the entire ZIP. In <strong>Godot 4.7.1</strong>, choose <strong>Import</strong> and select <code>Godot/project.godot</code>. Wait for the first mesh import to finish.</li>
    <li>Choose <strong>Run Project</strong> or press <kbd>F5</kbd>. Click the game window. Course <strong>7</strong> opens on a 60 m route with Pace, the 1.80 m runner.</li>
    <li>Run with <kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd>. Jump with <kbd>Space</kbd> just before the edge or take the beam on the left. Climb the stairs, descend the ramp and weave past the cover.</li>
    <li>Hold <kbd>C</kbd> for the low opening. Cross the finish on the ground. Press <kbd>R</kbd> to retry, then <kbd>Q</kbd> to lower the last gate.</li></ol>
    <p class="fine">Use a desktop keyboard and mouse. The included controller, lights, camera and collisions are already wired into Play.tscn. Blender and the transfer add-on are optional.</p>""",
    shot(27,'The starting view in Godot. Press H for a clear screen.','View behind the single-colour runner at the start of the course.',True))
    b+='</section><section id="test"><div class="tag">02 &nbsp; / &nbsp; Change one thing</div><h2>One metre. Same takeoff.</h2>'
    b+=row(shot(19,'A · Press P and let the example finish. The landing is 2.50 m away.','Example run at the short gap.',True),shot(20,'B · Press E after the example. The same jump now falls short at 3.50 m.','Replay of the same inputs with a more distant landing.',True))
    b+="""<div class="outline"><p><strong>Now play B yourself.</strong> Press <kbd>R</kbd>. Keep running straight and jump a fraction later, closer to the lip. Can you clear it twice? Try the left ramp, then ask someone else to choose a route without a hint.</p></div>
    <p><kbd>P</kbd> loads the default Pace example on course 1A and replaces the last replay. <kbd>E</kbd> runs the last stored inputs on the opposite version with matching settings. The example and its replays do not set personal records. Try your own run before starting another example.</p>
    <div class="actions">"""+button('Guide/Courses.html','See all seven tests')+button('Guide/Review.html','Review your trials')+'</div></section>'
    controls=[
        ('W A S D','Move relative to the camera. Hold Shift to walk. Up and Down also move forward and back.'),
        ('Space','Jump. There is a short grace period after leaving a ledge and a small input buffer before landing.'),
        ('C Ctrl','Hold either key to crouch or move low. You stay low until there is space to stand.'),
        ('← → Home','Turn left or right. Right-drag to turn and tilt. Home resets the view.'),
        ('R Q','Retry or switch between A and B. Switching restarts the run.'),
        ('1–7 T','Pick a course or switch runner. A number key loads A with the default tuning.'),
        ('P E','Run the gap example or replay the most recent saved inputs on the other version. R stops playback.'),
        ('G','Toggle the best-run ghost. It prefers the opposite version and falls back to the current one.'),
        ('H M','Hide the interface or toggle extra measurements.'),
        ('B V','Show the collision capsule or switch the optional floor markings on and off. Changing paint resets the run.'),
        ('F','Stand still in open space and raise one hand to check reach.'),
        ('Tab Esc','Pause and show controls. Use the on-screen controls to tune run speed, jump velocity, gravity and camera reach. Z restores the defaults in this panel.'),
        ('K','Write a new local CSV of completed or interrupted attempts in this session. Save before closing the game.')]
    b+='<section id="keys"><h2>Controls</h2>'+table(['Keys','During play'],[(keys(k),v) for k,v in controls])
    b+=row(shot(28,'Tuning resets your run. Change a single variable at a time.','The monochrome tuning panel.',True),shot(29,'The capsule defines clearance. The arms and feet can reach beyond it.','Collision guide around the runner.',True))
    b+='''<p class="fine">Timing starts on the first move or jump. Live falls restart automatically. Replays and ghost traces stay in memory for this session. Keep a run under three minutes to record its inputs and trace. The most recent eligible finish or fall replaces the replay. If the recording ends early on a longer route, the replay stops there. Results may vary across hardware, physics settings and engine versions.</p></section>'''
    b+='<section id="files"><h2>Choose a starting point.</h2>'
    b+=table(['Use','Open','What you get'],[
        ('Run a test',a('Godot/project.godot','Godot/project.godot'),'Desktop project for Godot 4.7.1, GL Compatibility renderer, GodotPhysics3D at 60 ticks per second.'),
        ('Build a route',a('Guide/Parts.html','Part browser'),'121 items with dimensions, pivots, GLB, FBX and Godot scene links.'),
        ('Edit geometry',a('Blender/Parts.blend','Blender/Parts.blend'),'Blender 5.0.1 catalogue with asset previews. Append a mesh from Object or browse the Current File library.'),
        ('Use another editor',a('GLB/Parts.glb','Complete GLB')+' · '+a('FBX/Parts.fbx','FBX'),'Static meshes and neutral materials. Rebuild physics using '+a('Data/Modules.json','the shape data')+'.'),
        ('Compare layouts',a('Guide/Courses.html','Course browser'),'Ten layouts in each format. Four tests change controller settings on shared geometry.'),
        ('Animate a runner',a('Guide/Runners.html','Rigs and transfer'),'Three sizes with 52 skinned joints each, separate T-poses, nine shared actions and a Blender transfer tool.'),
        ('Collect feedback',a('Guide/Review.html','Session review'),'Open one local CSV, compare matching A/B attempts and save your notes.')])
    b+='''<details><summary>Opening the project for the first time</summary>
    <p>Keep the folder names intact and extract into a writable directory. If a preview opens without a player, run the project, not a single part or course. If Godot asks for a main scene, choose <code>Play.tscn</code>. Let the editor finish importing GLB files before running. Try opening the project again after the import.</p>
    <p>The tests use the supplied desktop controller. No engine binaries, console or mobile builds, gamepad layout, combat, vaulting, automatic cover system or terrain foot placement are included. Use a recent desktop browser with JavaScript for filters and session review. All guide pages work offline.</p></details>
    <details><summary>What can I use in my own game?</summary><p>Use and adapt the models and animation in personal and commercial finished projects, including private prototypes. Do not resell the standalone assets or share the source files. The controller and guide code use the MIT licence. The optional Blender add-on is licensed separately under GPL-3.0-or-later. See the full terms below.</p></details></section>'''
    page('Start','Quick start',b)

def courses():
    info=json.loads((K/'Data'/'Courses.json').read_text())
    tasks=[
        "Take the direct jump, then the ramp to the left. The takeoff stays fixed. The opposite lip moves from 13 to 14 metres down the course. Watch whether players wait longer to jump or take the detour.",
        "Choose a flight from left to right. Each has ten steps with a 10, 15, 20 or 25 cm rise. Walk straight up the 20 cm flight without jumping, then try B. Return by the slope. Each tread has a separate collider.",
        "Try the headroom row at 1.30, 1.45, 1.65, 1.85 and 2.10 m, followed by 0.55, 0.65, 0.75, 0.90 and 1.20 m openings. Switch runner with T. B increases capsule radius by 5 cm, so diameter grows by 10 cm. Use C in the low tunnels.",
        "Turn past the first wall. Try standing and crouching at the same corner. The camera retracts around obstacles. Compare the requested reach with the actual distance shown by M. These shapes test visibility and movement around cover.",
        "The six lanes span 1.50 to 4.00 m in 0.50 m steps from left to right. Keep the same run-up. Change jump velocity with Q, then try the next gap. A single lucky landing is a reason to run another trial.",
        "Compare the left and centre positions of the same 1.40 m barrier. How early does the player commit to a side? Use the edit below to make a third position in your own copy.",
        "Combine the 2.50 m jump or 2 m wide beam, the 15 cm steps, a 1.50 m descent and the cover turn. Duck through the last gate. Pace clears A upright. B requires a lower stance for Pace. Try Pip and Rook too."]
    b="""<div class="tag">Layouts &nbsp; / &nbsp; 01–07</div><h1>Seven ways to test a route.</h1>
    <p class="lead">Choose a number in the game. Use Q to change one variable. Pick the route before you start comparing times.</p><div class="linkrow">"""
    b+=''.join(a('#c'+str(i+1),str(i+1)+' '+r['title']) for i,r in enumerate(info))+a('#edit','Edit a pair')+'</div>'
    for i,(r,task) in enumerate(zip(info,tasks)):
        k=r['key']; n=i+1; a1,a2=r['choices']; geo=any(p['mode']=='B' for p in r['parts'])
        x0,x1,y0,y1=r['bounds']
        body=f"""<div class="tag">{n:02d} &nbsp; / &nbsp; {x1-x0:g} × {y1-y0:g} m plan</div><h2>{r['title']}</h2>
        <div class="spec">{r['experiment']} &nbsp; A &nbsp;{a1} &nbsp; / &nbsp; B &nbsp;{a2}</div>
        <p><strong>{r['question']}</strong></p><p>{task}</p>"""
        for ext,suffix in ([('A',''),('B','-B')] if geo else [('Both','')]):
            body+='<div class="linkrow"><span class="muted">'+ext+'</span>'+''.join(a('../'+folder+'/Courses/'+k+suffix+'.'+kind,folder) for folder,kind in (('Godot','tscn'),('Blender','blend'),('GLB','glb'),('FBX','fbx')))+'</div>'
        extra='A and B have separate scene files.' if geo else 'A and B share the mesh layout. Godot changes the test setting.'
        b+=f'<section class="course" id="c{n}"><div class="row">{shot(i+11,extra,"Overhead view of "+r["title"].lower()+".",initial=i==0)}<div>{body}</div></div></section>'
    b+='''<section id="edit"><h2>Move a single wall.</h2>
    <p class="lead">Make a copy of the Godot folder and work there. Preserve A as the baseline.</p>
    <ol><li>In the Godot editor, open <code>Courses/06-Workshop-B.tscn</code>. Select the instance <code>Cover-140_08</code>. Its origin is at the middle of the base.</li>
    <li>Under <strong>Transform → Position</strong>, change X from 0 to <strong>1.75</strong> m. Keep Y at 0 and Z at −9. Save the scene. The matching piece in A sits at X = −1.75.</li>
    <li>In <code>experiments.gd</code> change the choice <code>"Centre"</code> to <code>"Right"</code> in the 06-Workshop entry. Save. This updates the experiment label in the HUD and CSV. The separate route field still reports the side taken by the player.</li>
    <li>Run the project. Press <kbd>6</kbd> to try A. Press <kbd>Q</kbd> for B. Take a run past the barrier and press <kbd>K</kbd>. Load that CSV on the review page. Keep saves for different layouts separate.</li></ol>'''
    b+=row(shot(24,'Look through the opening and check when the next obstacle becomes visible.'),shot(25,'Check the exit before and after lowering the camera with the crouch.'))
    b+='''<h3 class="buffer">Build your own version.</h3>
    <p>Drop collision scenes from <code>Godot/Parts</code> into the workshop in the copied project. Keep <code>Spawn</code> and <code>Goal</code> as direct children. Move the start and finish markings to match. Keep travel toward negative Z and walkable surfaces above the fall threshold of −1.60 m. The finish checks that the runner is grounded, at or past the Goal Z value and within the Goal’s <code>half_width</code> in X.</p>
    <p>For larger changes, adapt <code>track_route()</code> in <code>play.gd</code>. It samples known lane positions in the supplied scenes. These estimates are aids for observing play, not route enforcement. Your own geometry will not automatically update the lane labels.</p>
    <p>Only the Godot project runs the tests. The Blender, GLB and FBX layouts are static. The source placements, including optional A/B parts, are in <a href="../Data/Courses.json">Courses.json</a>.</p></section>'''
    page('Courses','Seven tests',b)
def parts():
    with (K/'Data'/'Modules.csv').open() as f: entries=list(csv.DictReader(f))
    assert len(entries)==121 and len(set(r['ID'] for r in entries))==121
    families=sorted(set(r['Family'] for r in entries))
    opts=''.join(f'<option>{esc(f)}</option>' for f in families)
    b=f"""<div class="tag">Metric library &nbsp; / &nbsp; 109 solid · 12 paint</div>
    <h1>121 parts</h1><p class="lead">Read width × depth × height in metres. Each entry links to the same piece in three formats.</p>
    <details><summary>Snapping, collision and a five-piece stair test</summary>
    <p>Blender uses X right, Y forward and Z up. For Godot, use <code>(X, Z, −Y)</code>. Grid-snap deck centres in metres. Use 0.05 m increments or type exact values for small offsets. Point the high end of stairs and ramps along +Y in Blender, or −Z in Godot. Use a 180° turn for a descent.</p>
    <p><strong>Top</strong> locates the centre of a deck or beam on its upper walking plane. <strong>Base</strong> is the footprint centre at floor height. <strong>Paint</strong> sits on the floor, with a small built-in lift and no collision. Keep at most one marking in the same spot.</p>
    <p>In an empty scene, set X and Godot Y to zero for these five pieces. Keep all scales at one. The centre positions below join the top edges at 0, 4, 10, 14, 20 and 24 m down the lane.</p>
    {table(['Part','Godot Z','Y rotation'],[('Deck-4-4','−2','0°'),('Rise-15','−7','0°'),('Table-150','−12','0°'),('Fall-150','−17','180°'),('Deck-4-4','−22','0°')])}
    <p>Use Godot scene instances to keep the supplied collision shapes. GLB and FBX supply mesh geometry. Create matching bodies in another engine. Avoid non-uniform scale on colliders. Measure a Cube-1 after importing to confirm a one-metre edge.</p>
    <p>Values on the cards are design dimensions. Small markings can extend beyond them. See {a('../Data/Modules.csv','Modules.csv')} for exact local mesh bounds and {a('../Data/Modules.json','Modules.json')} for the Blender-space box centres, box sizes and convex vertices.</p></details>
    <div class="filters"><label><span>Find a part</span><input type="search" id="search" placeholder="Try Rise, beam or 1.45" autocomplete="off"></label>
    <label><span>Family</span><select id="family"><option value="">All families</option>{opts}</select></label>
    <label><span>Collision</span><select id="collision"><option value="">All items</option><option value="solid">Solid</option><option value="paint">Paint only</option></select></label>
    <button id="reset" type="button">Reset</button></div>
    <div id="count" class="counter muted" role="status">121 of 121 parts</div><noscript>Enable JavaScript for filtering. All 121 parts are listed below.</noscript><div class="grid">"""
    for r in entries:
        k=r['ID']; fam=esc(r['Family']);sol='solid' if int(r['Collision primitives']) else 'paint'
        dims=' × '.join('%g'%float(r[v+' (m)']) for v in ('Width','Depth','Height'))
        refs=[(f'../Godot/Assets/Parts/{k}.glb','GLB'),(f'../FBX/Parts/{k}.fbx','FBX'),(f'../Godot/Parts/{k}.tscn','Godot')]
        b+=f"""<article class="part" data-group="{fam}" data-solid="{sol}" id="{k}">
        <img width="320" height="256" src="Parts/{k}.jpg" alt="{k} model" loading="lazy">
        <h3>{k}</h3><div class="spec">{dims} m<br>{r['Origin'].title()} pivot · {r['Triangles']} tris</div>
        <p>{esc(r['Use'])}</p>{links(refs)}</article>\n"""
    b+='</div><div class="actions">'+button('#search','Back to search')+button('Courses.html#edit','Edit the workshop')+'</div>'
    page('Parts','Part browser',b,'parts')

def runners():
    names=('Pip','Pace','Rook')
    b='''<div class="tag">Scale &nbsp; / &nbsp; Motion</div><h1>Three runners. One colour.</h1>
    <p class="lead">Compare a door, a turn or a sightline at three body sizes. Press T to change runner and B to show the capsule.</p>'''
    b+=row(shot(4,'Pip, Pace and Rook use the same plain graphite material.','Three plain grey mannequins on a light background.',initial=True),shot(5,'Each has a different physical height and shoulder span.'))
    b+=table(['Runner','Standing','Crouched','Radius','Diameter'],[('Pip','1.60 m','1.275 m','0.255 m','0.51 m'),('Pace','1.80 m','1.435 m','0.300 m','0.60 m'),('Rook','2.00 m','1.590 m','0.360 m','0.72 m')])
    b+='<p>These values describe the standard collision capsule. Course 3B adds 0.05 m to the radius. An arm, toe or bent knee can extend beyond the capsule. The controller has no individual limb collision or terrain IK. Always check restrictive spaces in motion.</p>'
    b+=row(shot(8,'Pip, Pace and Rook at the 1.30, 1.45 and 1.65 m gates.'),shot(9,'The crouch lowers both the visible pose and the collision height.'))
    b+='<section><h2>Choose a file.</h2>'
    b+=table(['Runner','Native','T-pose','Motion','Joints'],[(n,a('../Blender/Runners/'+n+'.blend','BLEND'),a('../Bind/'+n+'-Bind.glb','GLB')+' · '+a('../FBX/Runners/'+n+'-Bind.fbx','FBX'),a('../Godot/Assets/Runners/'+n+'.glb','GLB')+' · '+a('../FBX/Runners/'+n+'-Motion.fbx','FBX'),a('../Data/Runners/'+n+'-Skeleton.csv','CSV')) for n in names])
    b+='''<p>Each figure is one closed, skinned body with 4,711 native vertices and 9,418 triangles. Each armature starts at <code>mixamorig:Hips</code> with 52 weighted joints, including 30 finger joints, and 13 end markers. There is no separate ground root, face rig, live IK controller or costume. There are at most four influences per vertex.</p>
    <p>In Blender 5.0.1 the native file opens on Ready. Select the armature in the Outliner and enable the Bones overlay if hidden. Switch Armature Data to <strong>Rest Position</strong> to see the T-pose. Return to <strong>Pose Position</strong> before playback. In the Dope Sheet, switch to Action Editor and choose a take. Use the range below. The FK keys are editable.</p>'''
    b+=row(shot(6,'Pace during Run, next to a guide drawn from the joint positions.'),shot(7,'Four articulated fingers and a thumb on each hand. The diagram shows the fitted chains.'))
    b+='''</section><section><h2>Nine in-place actions</h2><p>All three sizes have the same nine action names. The keys sample at 30 fps. Loop through the interval before the repeated final pose. The controller supplies horizontal travel and jump height. Nominal stride speeds below use Pace.</p>'''
    b+=table(['Action','Frames','Loop','Use'],[
        ('Ready','1–91','Yes','Standing breath'),('Walk','1–29','Yes','1.90 m/s'),('Run','1–19','Yes','5.25 m/s'),
        ('Crouch','1–61','Yes','Low idle'),('Sneak','1–29','Yes','1.15 m/s'),('Jump','1–22','No','Takeoff through a short arc'),
        ('Fall','1–31','Yes','Drop from a ledge'),('Land','1–10','No','Settle after landing'),('Signal','1–73','No','Check overhead reach')])
    b+='''<p class="fine">At the same clip speed, multiply travel speed by height divided by 1.80 for Pip or Rook. FBX importers may rename or split takes. Check the action names, range and metre scale before use.</p>
    </section><section id="transfer"><div class="tag">Optional &nbsp; / &nbsp; Blender 5.0.1</div><h2>Try the motion transfer tool.</h2>
    <p>The supplied Blender tool fits Mixamo-style humanoid actions to these three runners. First try a transfer using only files from this kit.</p>
    <ol><li>In Blender Preferences, open Add-ons and choose <strong>Install from Disk</strong>. Select <a href="../Transfer/first_play_transfer.py">Transfer/first_play_transfer.py</a> from the extracted folder. Enable <strong>First Play | Transfer</strong>.</li>
    <li>Open a working copy of <code>Blender/Runners/Pace.blend</code>. Import <code>FBX/Runners/Pip-Motion.fbx</code> using the default FBX import settings with animation enabled. Leave automatic bone orientation off. Both rigs should face Blender −Y.</li>
    <li>Select the newly imported armature. In the Action Editor, confirm it has an active take. Choose its Crouch take for this example. Hide the imported body mesh to see Pace clearly. Keep the source armature available.</li>
    <li>In Object Mode, press <kbd>N</kbd> over the 3D view. In <strong>First Play → Transfer motion</strong>, set <strong>Source</strong> to the imported armature and <strong>Runner</strong> to the original Pace armature. Give the new action a name. Leave the fit controls on. Click <strong>Bake new action</strong>.</li>
    <li>Play the result on Pace. Check soles, wrists and finger curl from several angles. The previous action remains available. Save the new take in a separate file. Repeat with a source FBX you are licensed to use.</li></ol>
    <details><summary>How far can I adapt a clip?</summary>
    <p>Use an upright, forward-facing source with the usual Mixamo body hierarchy, including both shoulders and toe bases. Common namespace prefixes are accepted. Finger channels are optional. Unmapped fingers retain their rest pose. Use one active source action at a time, at most 10,001 frames. Keep the target at a positive uniform scale, with no active constraints or unmuted NLA tracks.</p>
    <p><strong>Keep horizontal travel</strong> preserves scaled horizontal hip movement. It is off by default. <strong>Match source arm spread</strong> helps align shoulder poses. <strong>Fit bends and finger curl</strong> adjusts hand orientation and limits extreme bends. Turning it off may introduce intersections. <strong>Set clip floor at the soles</strong> applies a common vertical offset. It does not lock feet in place.</p>
    <p>The tool was exercised with four external motion files across all three runners. Different source poses, proportions, contacts and root movement can require manual cleanup. External animations and online services are not included. This is an independent rig and transfer workflow.</p></details></section>
    <section id="take"><div class="tag">Optional &nbsp; / &nbsp; Godot 4.7.1</div><h2>Check an FBX take on a runner.</h2>
    <p>The playable controller uses the original imported names. Work on a copy in a separate project for retargeting. Inspect <a href="../Data/Runners/Joint-map.csv">Joint-map.csv</a> and use <a href="../Godot/FirstPlayHumanoid.tres">FirstPlayHumanoid.tres</a> as the BoneMap on the runner skeleton in the advanced import settings. The map assigns 52 joints to SkeletonProfileHumanoid. The importer uses underscores where the source uses colons.</p>
    <ol><li>Start an empty Godot project. Copy <a href="../Transfer/TakeCheck.tscn">TakeCheck.tscn</a>, <a href="../Transfer/TakeCheck.gd">TakeCheck.gd</a> and <a href="../Godot/FirstPlayHumanoid.tres">FirstPlayHumanoid.tres</a> to its root. Keep both TakeCheck files together at <code>res://</code>.</li>
    <li>Copy the animated <a href="../Godot/Assets/Runners/Pace.glb">Pace.glb</a> and <a href="../FBX/Runners/Pip-Motion.fbx">Pip-Motion.fbx</a> to that project. Import each as a 3D scene with animations. The bind-only GLB has no animation player.</li>
    <li>Double-click each model in the FileSystem dock to open its advanced import settings. Select Skeleton3D and set <strong>Retarget → Bone Map</strong> to FirstPlayHumanoid.tres. Keep bone renaming and unique skeleton naming enabled. Reimport both copies. For these two T-poses, leave Fix Silhouette off.</li>
    <li>Open <code>TakeCheck.tscn</code>. Select its root. Assign Pace.glb to <strong>Runner</strong> and Pip-Motion.fbx to <strong>Motion</strong>. Leave First Take empty. Save and press <kbd>F6</kbd> to run this scene. The title bar identifies the current take.</li>
    <li>Use <kbd>N</kbd> for the next take, <kbd>Space</kbd> to pause and <kbd>←</kbd> <kbd>→</kbd> to step by 1/30 s. Press <kbd>Home</kbd> to rewind. Orbit with A and D or right-drag. Change Playback Speed or Vertical Offset M on the scene root to inspect contact.</li></ol>
    <details><summary>Testing your own motion</summary>
    <p>Replace Motion with a compatible FBX scene carrying one animation player. A source with different joint names needs its own map to the same humanoid profile. Check each armature in rest position. On a source with lowered arms, try <strong>Retarget → Rest Fixer → Fix Silhouette</strong> on that source. If this changes foot height, add <code>LeftFoot</code>, <code>RightFoot</code>, <code>LeftToes</code> and <code>RightToes</code> to its Filter list. Reimport and inspect again. These settings were checked with four external takes. They depend on the source rig.</p>
    <p>Take Check loops one take for inspection. It reads skeletal position, rotation and scale channels. It ignores static one-key object transforms and rejects incompatible tracks. It does not save retargeted clips, alter the course controller or lock the feet. For an editable bake, use the Blender tool above. Neither map provides a separate ground root, eyes or jaw. Other engines have not been verified.</p></details></section>'''
    page('Rigs','Runners and transfer',b)
def review():
    sample=(W/'example.csv').read_text().strip()
    assert len(sample.splitlines())==8 and '<' not in sample
    b=f"""<div class="tag">Offline &nbsp; / &nbsp; Playtest notes</div>
    <h1>Would they go again?</h1><p class="lead">A shorter time can mean a smoother route or a skipped choice. Watch where the player hesitates. Ask what they would try next.</p>
    <div id="open" class="outline">
    <p><strong>Press <kbd>K</kbd> in the game before closing it.</strong> Each CSV is a snapshot of logged runs in the current session. Open the latest file here. No data leaves this page.</p>
    <div class="actions"><input id="csv" type="file" accept=".csv,text/csv" aria-label="Choose a First Play CSV"><button id="demo">Try sample</button><button id="clear">Clear results</button></div>
    <noscript>Enable JavaScript to use local session review.</noscript></div>
    <p id="status" role="status">No file selected.</p><div id="results"></div>
    <script type="text/plain" id="sample">{sample}</script>
    <details class="noprint"><summary>Where is the CSV?</summary>
    <p>In the editor, choose <strong>Project → Open User Data Folder</strong>. Look for the last <code>First-Play-*.csv</code>. You can also open the default Godot data directory for First Play.</p>
    {table(['Platform','Default user data directory'],[('macOS','<code>~/Library/Application Support/Godot/app_userdata/First Play/</code>'),('Windows','<code>%APPDATA%&#92;Godot&#92;app_userdata&#92;First Play&#92;</code>'),('Linux','<code>~/.local/share/godot/app_userdata/First Play/</code>')])}
    <p>The game stores no names. The tester field is the active runner. Keep observer notes separately if you need them. Save before closing the project. CSV files contain results, not replay inputs.</p></details>
    <details class="noprint"><summary>Which attempts count?</summary>
    <p>Only live finishes and falls enter the comparison. Examples, replays and interrupted runs are counted separately. Times use the median of finishes. A dash means that version has no finish. Groups match the course, runner, paint and tuning after allowing for the intended A/B change.</p>
    <p>Each table uses the A settings as a reference, even if you ran B first. Under custom tuning the CSV choice label is the default test name. The recorded numeric jump and camera values contain your actual settings. Check the original route column for detours and lane selections. The route counts beneath a table include both finishes and falls. A group can include several routes. These are observations from a session, not a score for how much fun a level is.</p>
    <p>Open Examples and replays to inspect the jump demo separately. The sample is a scripted export from the tutorial. It includes two controller trials, a demonstration, three replays and one interruption. No player research is implied.</p></details>
    <section class="sheet"><h2>Notes for the next pass</h2><div class="notegrid">"""
    for title,placeholder in [
        ('What single thing changed?','Gap, cover position, camera reach…'),
        ('Where did they slow down or turn back?','What did you see before asking why?'),
        ('What did they choose to repeat?','Another jump, a different route, nothing…'),
        ('What will you change next?','Keep all other settings fixed.')]:
        b+=f'<label><span>{title}</span><textarea rows="3" placeholder="{placeholder}" maxlength="4000"></textarea></label>'
    b+='''</div><div class="actions"><button id="save" class="primary">Save notes as text</button><button id="print">Print review</button></div><p class="fine noprint">Notes stay in this tab until you save them. Clear results keeps your notes. Save them before leaving this page.</p></section>'''
    page('Review','Session review',b,'review')
if __name__=='__main__':
    start(); courses(); parts(); runners(); review()
    print('Handbook',len(paths),'pages and',len(list(V.glob('*.jpg'))),'views')
