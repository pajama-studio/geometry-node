"""Assemble a private, portable source and QA record without a home directory or credentials."""
from seal import *
from collections import Counter
import subprocess
S=V/'Source';E=V/'Evidence'
def cp(a,b):
 assert a.is_file() and not a.is_symlink(),a
 b.parent.mkdir(parents=True,exist_ok=True)
 if a.resolve()!=b.resolve():shutil.copyfile(a,b)
 assert digest(a)==digest(b)
def source():
 dest=S/'shop-cats'
 ignore={'foldstudy.py','fitlogs.py','investigate.py','foldlimit.py','seat.py','tailtest.py','debugseat.py','cataloguefix.py','updatecups.cjs'}
 for pattern in ['*.py','*.cjs','*.sh','guide.css','ART-LICENCE.txt','links.json','BUILD.md','studio/*']:
    for file in D.glob(pattern):
      if file.name not in ignore and file.is_file() and not file.name.startswith('.'):cp(file,dest/file.relative_to(D))
 for name in ['bundle.cjs','pajama.css','README.md']:cp(D.parent/'pajama-ui'/name,S/'pajama-ui'/name)
 for name in ['layout.npz','Torso.json','Head.json','Bib.json','Tail.json']:cp(W/'cache'/name,dest/'inputs/cache'/name)
 for file in [*list((W/'observed').glob('*.glb')),*list((W/'observed').glob('*.png')),*list((W/'screens').glob('Shop-Cats-*.jpg'))]:
    cp(file,dest/'inputs'/file.relative_to(W))
 cp(W/'pip-site/.openai/hosting.json',dest/'inputs/hosting.json')
 assert len(list((dest/'inputs/observed').glob('*.glb')))==5
 print('Source staged',len(tree(S)))
if __name__=='__main__' and 'source' in sys.argv:source()
def read(p):return json.loads(p.read_text())
def data(key):return read(W/'check'/(key+'.json'))
def collect(key):
 group=sorted((W/'check').glob(key+'-*.json'))
 for f in group:cp(f,E/'tests'/f.name)
 return [read(f) for f in group]
def many(key):
 ds=collect(key);assert len(ds)==100,key
 return ds
def archive():
 for f in ['Free-Pip-roundtrip','Free-Pip-shelf','Shop-Cats-shelf','download-full','download-free','browser','formats','independent-Shop-Cats','independent-Free-Pip','sitefiles','mug-correction']:
    cp(W/'check'/(f+'.json'),E/'tests'/(f+'.json'))
 for group in ['meta','cup','portraits']:
    for f in (W/group).glob('*.json'):cp(f,E/group/f.name)
 for f in (W/'proof').glob('v-001-*.png'):cp(f,E/'camera'/f.name)
 assert len(list((E/'camera').glob('*.png')))==48
 for pat in ['cats?.jpg','reel-check.jpg','issuedits.jpg','importtest.jpg','fouractual.jpg','default-cup-*.png','browser-*.png','edited-*.png']:
    for f in (W/'study').glob(pat):cp(f,E/'contact-sheets'/f.name)
 cp(W/'props.json',E/'props.json')
 old=[]
 for f in (W/'oldQA/pre-guard').glob('limits-*.json'):
    if read(f)['crossings']:cp(f,E/'before-fix'/f.name);old.append(f.stem)
 assert len(old)==5
 full=data('download-full');free=data('download-free');published=data('sitefiles')
 assert all(digest(OUT/d['archive'])==d['sha256']for d in [full,free])
 assert (full['actors'],free['actors'],published['actors'])==(100,1,1)
 assert all(len(list((W/'pip-site/dist'/d).glob('*.js')))==1 for d in ['Studio/Cats'])
 assert digest(W/'pip-site/dist'/free['archive'])==free['sha256']
 for f in (W/'observed').glob('045-*.glb'):assert digest(f)==digest(K/'GLB/045-Brew.glb')
 assert all(digest(f)==digest(K/f.relative_to(F))for f in F.rglob('*')if f.suffix in ['.blend','.glb','.fbx'])
 assert not any(f.is_symlink() for f in (W/'pip-site').rglob('*'))
 props=read(W/'props.json');shelf=data('Shop-Cats-shelf')
 assert len(props)==len(shelf)==32 and all(not(q['zero']or q['intersections']or q['free'])for q in props)
 assert all(q['originLengthMM']==0 and abs(q['minZMM'])<.01 and q['colour']for q in shelf)
 native=many('full');lim=many('limits');ex=many('export');ziprows=many('unpack');face=many('face')
 assert not any(q['problems']or not all(q['partOverlaps'].values()) for q in native)
 assert not any(t['openEdges']or t['zero']or t['intersections'] for q in native for t in q['topology'].values())
 assert not any(q['crossings']for q in lim)
 assert not any(any(h['missingConnections'] or h['crossings'] for h in q.values())for q in ex)
 assert not any(h['floating']for q in face for h in q.values())
 assert all(v['samples']==17 and v['joints']==46 and v['actions']==12 and v['parts']==12 and v['embeddedAtlas'] for q in ziprows for v in q.values())
 sc=collect('scene');takes=collect('takes')
 assert len(sc)==len(takes)==5 and not any(q['contacts']for q in sc)
 independent=data('independent-Shop-Cats');other=data('independent-Free-Pip')
 assert len(independent)==237 and len(other)==3
 gs=[q['glb']for q in independent.values()if 'glb'in q]
 validator=data('formats')
 assert len(gs)==137 and not any(q['degenerates']for q in gs)
 assert validator['checked']==342 and validator['issued']==0 and validator['negativeTest']
 cats=[read(f)for f in sorted((W/'meta').glob('*.json'))]
 assert len(cats)==len(set((q['build'],q['coat']) for q in cats))==100
 def bounds(x):
    ls=list(x);return [min(ls),max(ls)]
 rep=dict(paid=full,free=free,trial=published,glbValidator=dict(checked=validator['checked'],warningsOrErrors=0),
    triangles=bounds(q['tris'] for q in cats),characters=len(cats),separateProps=len(shelf),
    rigs=dict(joints=46,skinnedParts=12,actions=12,loops=3,fps=24),
    poses=sum(q['poses']for q in native),testedHalfAndStride=sum(q['halves']['checked']for q in native),
    halfLowestMM=min(q['halves']['heelLowMM'][0]for q in native),highestSecondMM=max(q['halves']['secondHighMM'][0]for q in native),
    plantedSlipMM=max(q['halves']['flatWalkSlipMM']for q in native),shellsOnHead=sum(t['anchored']for q in face for t in q.values()),
    maxPlume=sum(q['samples']for q in lim),caughtBeforeCorrection=sorted(old),
    exportMax=sum(q['Max']['frames']for q in ex),exportMin=sum(q['Min']['frames']for q in ex),
    nearestPawMM=bounds(q['Max']['closestPawVertexMM']for q in ex),
    maxMugPathErrorMM=max(q['Max']['worstPathMM']for q in ex),maxDriftMM={k:max(q[k]['maxDriftMM']for q in ziprows)for k in ['glb','fbx']},
    independentFormats=len(independent)+len(other),maxInfluences=max(q['influences']for q in gs),maxLoopGap=max(q['loopError']for q in gs),
    maxWeightGap=max(q['worstWeight']for q in gs),sceneTests=sum(q['evaluations']for q in sc),sceneTransferPoses=sum(q['poses']for q in takes),sceneDriftMM=max(q['maxMM']for q in takes))
 smoke=W/'isolated-smoke-v1';cp(smoke/'build/check/open-001.json',E/'isolated-rebuild/open-001.json')
 cp(smoke/'build/strips/001/0.png',E/'isolated-rebuild/0.png')
 for p in ['cache/001-Pip.png','cup/001.json','edit/001/details.json','edit/001/channels.z']:
    assert digest(smoke/'build'/p)==digest(W/p)
 import struct,numpy as np
 def parse(f):
    b=f.read_bytes();n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n]),b[28+n:]
 g,b=parse(K/'GLB/001-Pip.glb');h,c=parse(smoke/'output/Shop-Cats/GLB/001-Pip.glb')
 assert g==h
 idx=next(m for m in g['meshes']if m['name']=='Torso')['primitives'][0]['attributes']['WEIGHTS_0']
 rng=g['bufferViews'][g['accessors'][idx]['bufferView']];a=rng.get('byteOffset',0);end=a+rng['byteLength']
 assert b[:a]==c[:a]and b[end:]==c[end:]
 rep['smokeTorsoWeightsDelta']=float(abs(np.frombuffer(b[a:end],'<f4')-np.frombuffer(c[a:end],'<f4')).max())
 assert rep['smokeTorsoWeightsDelta']<.00002
 vids={}
 for f in (OUT/'Listing/Preview').glob('*.mp4'):
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))
    assert len(info['streams'])==1
    vids[f.name]={k:info['streams'][0][k]for k in ['width','height','duration','nb_frames','codec_name','avg_frame_rate']}
 assert len(vids)==2 and sorted(int(q['nb_frames'])for q in vids.values())==[133,551]
 rep['media']=vids
 for f in M.glob('*'):
    with Image.open(f)as im:im.verify()
 assert len(list(M.glob('*')))==19
 for n in ['gum-description.html','itch-description.html','Listing-EN.md','Gumroad-EN.md']:
    txt=(OUT/'Listing'/n).read_text()
    assert read(D/'links.json')['trial'] in txt and not re.search('[\u4e00-\u9fff]',txt)
 put(V/'Contents.json',rep)
 print(json.dumps({k:v for k,v in rep.items() if k not in ('paid','free','trial')},indent=1))
if __name__=='__main__' and 'archive'in sys.argv:archive()
