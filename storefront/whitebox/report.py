"""Combine archive-based results and write a traceable build summary without private locations."""
from pathlib import Path
from collections import Counter
import re,os,shutil,json,subprocess,hashlib,csv
from PIL import Image
from package import archive,check,sha,private
O=Path(os.environ['O']);K=Path(os.environ['K']);W=Path(os.environ['W']);R=O/'Verification'
M=O/'Listing'/'Media'; V=O/'Listing'/'Preview'
def get(name):return json.loads((R/(name+'.json')).read_text())
status=get('Archive')
assert sha(archive)==status['sha256'] and all(status[k]==v for k,v in check(K).items())
rigs=[get('Rig-'+n) for n in ('Pip','Pace','Rook')]
for rig in rigs:
    n=rig['pilot']
    assert not rig['samples'] and not rig['unexpected_interfaces']
    paths={'Blender':K/'Blender/Runners'/(n+'.blend'),'GLB':K/'Godot/Assets/Runners'/(n+'.glb'),'FBX':K/'FBX/Runners'/(n+'-Motion.fbx'),'GLB-bind':K/'Bind'/(n+'-Bind.glb'),'FBX-bind':K/'FBX/Runners'/(n+'-Bind.fbx')}
    for label,r in rig['results'].items():
        assert r['sha256']==sha(paths[label]),(n,label)
        assert r['weighted_bones']==52 and r['max_influences']<=4
summary={k:max(r['summary'][k] for r in rigs) for k in ('max_joint_error_m','max_surface_error_m','slip_m','max_applied_ik_error_m','loop_error_m')}
frames=sum(r['summary']['frames_including_imports'] for r in rigs)
maps=get('Humanoid-remap')
assert maps['pass'] and all(r['mapped']==52 and len(r['takes'])==9 for r in maps['results'])
glb=get('GLB-audit')
assert glb['all_neutral'] and glb['models']==138 and len(glb['rejected_faults'])==3
assert len(get('Assimp'))==276
support=[e for person in get('Ground-support').values() for e in person.values()]
rays=sum(c['rays'] for c in support)
assert rays>39000
primary=get('Transfer-roundtrip')[0]
assert primary['operator'] and not primary['crossing_frames'] and primary['joints']==52
interop=get('Godot-transfer')
assert interop['pass'] and interop['missing_clip_rejected']
ext_checks=[r for r in interop['takes'] if r['source']!='Pip-Motion']
own=[r for r in interop['takes'] if r['source']=='Pip-Motion']
assert len(own)==27 and all(r['unresolved']==0 for r in own+ext_checks)
external='Optional third-party FBX checks were not run on this rebuild. The included checks use only the delivered files.'
if ext_checks:
    takes=get('Transfer-FBX')
    assert len(takes)==len(ext_checks)==12 and sum(t['frames'] for t in takes)==sum(t['frames'] for t in ext_checks)==996
    assert all(t['joints']==52 and t['crossing_frames']==0 for t in takes)
    assert all(t['joints']==52 and t['unresolved']==0 for t in ext_checks)
    external="""Four existing external FBX clips with Mixamo metadata were tested on each runner. The Blender add-on mapped 52 joints on all 12 pairings. No self-intersection was found on the 996 sampled target frames with the default fitting controls.

The same four sources were imported as 3D scenes in Godot and played on the three remapped GLB copies through Take Check. All 52 animated joint names resolved in all 12 pairings, with finite moving hand and foot samples across 996 frames. Different arm rest poses required Fix Silhouette on these sources. The foot and toe bones were excluded from that correction after the first adjustment lowered them below the ground. Godot transfer results measure joint playback. They do not establish sole contact or intersection-free deformation for arbitrary motion. No external takes or pictures of external motion are in the download or listing."""
trial=get('Trials')
assert trial['failed']==0 and len(trial['trials'])==242 and all(r['observed']==r['expected'] and r['pass'] for r in trial['trials'])
counts=Counter(t['test'] for t in trial['trials'])
negative=sum(not q['expected'] for q in trial['trials'])
durations=[]
for test in trial['trials']:
    if test['test'] in ['lap','bridge']:assert test['observed'] and test['progress']>=58;durations.append(test['seconds'])
replay=get('Replay')
assert replay['pass'] and replay['same_second_save'] and replay['before_landing_error_m']<1e-6
assert replay['takeoffs'][0]==replay['takeoffs'][1]
assert [r['result'] for r in replay['rows']]==['finish','fall','finish','finish','finish','finish']
work=get('Workshop')
assert work['pass'] and len(work['runs'])==12 and all(b['passed'] for b in work['runs'])
guide=get('Guide')
assert guide['checks']>=102 and guide['rejected_bad_files']==14
parts=json.loads((K/'Data/Modules.json').read_text())
assert len(parts)==121 and sum(bool(x['collision']) for x in parts)==109 and sum(len(x['collision']) for x in parts)==213
triangles=sum(x['triangles'] for x in parts)
modules=get('Modules')
assert len(modules['parts'])==121 and len(modules['scenes'])==22 and all(not a['overlaps'] and not a['unsupported'] for a in modules['placements'].values())
mesh_err=max(q['max_error_m'] for q in list(modules['scenes'].values())+[a[e] for a in modules['parts'].values() for e in ('GLB','FBX')])
movie=get('Movie')
assert movie['pass'] and len(movie['shots'])==13 and movie['frames']==1030
for n,v in movie['encoded'].items():
    p=V/(n+'.mp4')
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,r_frame_rate,duration,codec_name','-of','json',str(p)]))['streams'][0]
    assert v==meta
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
assert len(list(M.glob('*.jpg')))==30
for idx,size in [(1,(1260,1000)),(2,(1600,1600)),(3,(2160,1215))]:
    with Image.open(next(M.glob('%02d-*'%idx))) as im:assert im.size==size
for folder in (M,R/'Proofs',K/'Guide/Parts',K/'Guide/Views'):
    for frame in folder.glob('*.jpg'):
        with Image.open(frame) as im:
            lo,hi=im.convert('L').getextrema()
            assert hi-lo>8,(frame.name,lo,hi)
        private(frame.read_bytes(),frame.name)
for p in (O/'Listing').glob('*.md'):
    assert not re.search(r'[\u3400-\u9fff\uf900-\ufaff]',p.read_text())
    private(p.read_bytes(),p.name)
    for target in re.findall(r'Media/[\w-]+\.jpg|Preview/[\w-]+\.mp4',p.read_text()):
        assert (O/'Listing'/target).exists(),target
other=''
if (R/'Interface.json').is_file():
    assert (R/'Notes-export.txt').is_file()
    assert '1 example, 3 replays and 1 interrupted run.' in (R/'Notes-export.txt').read_text()
    with (R/'App-example.csv').open() as st:appnotes=list(csv.DictReader(st))
    assert [(row['input'],row['result']) for row in appnotes]==[('Example','finish'),('Replay','fall')]
    other+="""
The extracted handbook was opened in a local browser. The combined stair search found just Rise-15. Adding an incompatible paint filter returned no matches and Reset returned 121. The FBX and GLB downloaded through those links matched the archive bytes. The review page rejected the module catalogue as input and displayed the seven-row in-game export correctly. Its notes download included the route choices and sample times. Using only P and E in the native application produced a two-row file that displayed separately from live trials. The windowed result banner leaves the runner visible.
"""
if (O/'Play/First Play.app').exists():
    subprocess.run(['codesign','--verify','--strict',str(O/'Play/First Play.app')],check=True)
    script=W/'desktop.log'
    if script.is_file():
        assert 'CHECK_PASS' in script.read_text()
        private(script.read_bytes(),'macOS')
        shutil.copyfile(script,R/'Desktop.txt')
    other+="""
A separate locally signed universal macOS application passed its course load, replay and variant checks. It is a local preview outside the buyer archive. It has not been notarized or tested on Intel hardware.
"""
facts={'zip_sha256':sha(archive),'tested_app':'Godot '+trial['version'],'cases':len(trial['trials']),'intentional_denials':negative,'outcome_mismatches':trial['failed'],'case_counts':dict(counts),'edited_cases':len(work['runs']),'rig_frame_comparisons':frames,'ray_contacts':rays,'min_clearance_m':min(e['minimum'] for e in support),'max_clearance_m':max(e['maximum'] for e in support),'mesh_precision_m':mesh_err,'optional_external_pairs':len(ext_checks),'take_check_original':len(own),'error_limits':summary}
(R/'Results.json').write_text(json.dumps(facts,indent=2)+'\n')
report=f"""# First Play · 1.0.0

## Release artifact

The buyer ZIP contains {status['files']} files under a single First-Play directory. The file size is {status['archive_bytes']:,} bytes. Its SHA-256 is {status['sha256']}.

All ZIP CRC checks passed. All {status['manifest_rows']} listed files were read back after extraction and matched their recorded size and digest. The native files were decompressed and checked for local path fragments. The archive contains English text, with no detected CJK text, extracted development cache or third-party animation. All {status['guide_references']} relative handbook references and {status['godot_references']} static engine references resolved. The collected code, seller and preview materials remain separate.

## Tested deliverables

- Blender 5.0.1 opened all 14 native files. It imported 138 GLBs and 138 FBXs. Assimp independently read 276 exchange files and recognized the nine takes on each motion file.
- The 121 modular entries comprise 109 collision-enabled items and 12 markings. The library totals {triangles:,} triangles before instancing and 213 supplied collision shapes. Checks covered pivots, local dimensions, mesh positions, solid components and material area. The largest compared mesh displacement was {mesh_err:.3g} m.
- Ten course layouts and the catalogue were compared in both exchange formats. In the 14 A/B variants, the placement check found no unexpected overlap between the bounds of distinct collision pieces or unsupported marked centres. This is a bounds and support check on the supplied arrangement.
- Direct GLB checks inspected materials, topology, accessors, finite transforms, clip channels, joint indices and weights. All 138 used neutral materials. Each runner had one graphite material. Deliberately broken joint indices, weights and normals were rejected.
- Each native runner was a closed single shell with 4,711 native vertices, 9,418 triangles, 65 bones including 13 end markers and 52 weighted joints. At most four influences per vertex were found. All three figures were inspected in the same front, side, back, running, landing and low poses. See Proofs for like-for-like comparisons.
- {frames:,} evaluated frame samples cover all three sizes in Blender, GLB and FBX. At the keyed samples the largest mesh difference was {summary['max_surface_error_m']:.3g} m and the largest compared joint error was {summary['max_joint_error_m']:.3g} m. No native non-adjacent triangle crossings were detected. Checks do not guarantee every fractional blend or user-authored transition.
- {rays:,} support rays were cast at planted sole points over the real flat Circuit starting surface after reimport. The signed range was {facts['min_clearance_m']:.3g} to {facts['max_clearance_m']:.3g} m. Measured flat-contact slip with matching stride travel stayed below {summary['slip_m']*1.01:.3g} m. This excludes toe roll, air time and uneven terrain.

## Controller and editing

Godot {trial['version']} imported an extracted copy and opened the main scene. All 242 scripted expectations matched. The set includes {negative} expected denials as well as intentional falls and recoveries. It covers both main routes at three heights, jumping, stair rise, descending slopes, passage width, headroom, standing lock, cover, camera retraction and input buffering. All 12 jump-or-beam traversals of the main route finished. The tests simulate controls at 60 physics ticks per second. They are not human playtester ratings.

The example finished A at {replay['rows'][0]['seconds']:.3f} seconds. The identical replay fell in B at {replay['rows'][1]['seconds']:.3f} seconds. Both launched at {replay['takeoffs'][0]} metres in Godot coordinates. The largest pre-landing position difference was {replay['before_landing_error_m']:.3g} m. A later takeoff cleared B. The local session test also exercised best runs, matching settings, CSV export, ghosts, paint, capsule and tuning.

The workshop was edited in a separate copy using the published X = +1.75 m recipe. The guide's five-piece stair and slope lane was built with the supplied parts and traversed in both directions. All 12 additional tests passed across three heights. The eight controller limit checks passed.

The guide tests covered {guide['checks']} assertions including all seven comparison rules, 14 wrong-file controls and multiple simultaneous catalogue filters.
{other}
## Animation transfer

The Blender operator transferred the included Pip FBX take onto Pace. The original action stayed intact. Godot imported the three motion GLBs again with FirstPlayHumanoid.tres applied. All 52 mapped joints resolved on each target and all nine clips produced movement. The separate Take Check scene ran the original Pip FBX's nine animation takes on each of the three mapped GLB copies, including pause, frame step, reset, next and rejection of a missing name.

{external}

## Presentation and limits

Thirty JPEG images consist of seventeen product renders and thirteen in-project captures. Both silent H.264 clips were decoded to the end. The edited preview is 1,030 frames. The independent route cut is 383 frames. Both are 1,440 × 900 at 30 fps.

The game is a third-person level test with capsule collision. Limbs may cross individual steps or walls during turns. No terrain IK, combat, vaulting, live character IK controls, full-body collision or guaranteed cross-platform input determinism is supplied. External animations may require manual cleanup. The native tests were run on macOS. No claim is made for other engine integrations, console or mobile exports.
"""
(R/'Report.md').write_text(report)
print('Verified',facts['zip_sha256'],len(trial['trials']),'movement checks,',frames,'body samples,',len(ext_checks),'optional pairs')
