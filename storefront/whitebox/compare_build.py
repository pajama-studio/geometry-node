"""Compare two independently generated release trees without requiring byte-identical tool metadata."""
from pathlib import Path
import argparse,collections,hashlib,json,re
import numpy as np
from PIL import Image
def compare(first,second):
    def read(p,n):return json.loads((p/'Verification'/(n+'.json')).read_text())
    def pairs(n):return tuple(read(p,n) for p in (first,second))
    def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
    old,new=pairs('Archive')
    for p,s in ((first,old),(second,new)):
        assert digest(p/s['archive'])==s['sha256']
    a,b=first/'First-Play',second/'First-Play'
    def files(p):return {f.relative_to(p) for f in p.rglob('*') if f.is_file() and not any(s.startswith('.') for s in f.relative_to(p).parts)}
    names=files(a)
    assert files(b)==names and len(names)==old['files']==new['files']
    delta=[f for f in names if digest(a/f)!=digest(b/f)]
    for f in delta:
        if f.name=='FirstPlayHumanoid.tres':
            left,right=[re.sub('SkeletonProfileHumanoid_[A-Za-z0-9]+','profile-id',(p/f).read_text()) for p in (a,b)]
            assert left==right
        elif f.name!='FILES.csv':assert f.suffix in ('.blend','.fbx','.glb','.jpg'),f
    tested=[]
    for name in ('Assimp','Modules','Trials','Replay','Ground-support','Humanoid','Guide','Workshop','Humanoid-remap','GLB-audit'):
        l,r=pairs(name)
        if name=='GLB-audit':
            for doc in (l,r):
                for v in doc['assets'].values():v['materials']=sorted(v['materials'])
        assert l==r,name
        tested.append(name)
    for who in ('Pip','Pace','Rook'):
        l,r=pairs('Rig-'+who)
        assert l['summary']==r['summary']
        tested.append('Rig-'+who+' summary')
    results=[]
    for base in ('First-Play/Guide','Listing/Media'):
        for pic in sorted((first/base).rglob('*.jpg')):
            other=second/pic.relative_to(first)
            left=np.asarray(Image.open(pic))
            right=np.asarray(Image.open(other))
            assert left.shape==right.shape,pic.name
            diff=np.abs(np.subtract(left,right,dtype='int16'))
            results.append({'name':str(pic.relative_to(first)),'mean':float(diff.mean()),'max':int(diff.max())})
    assert max(r['mean'] for r in results)<.1
    assert read(first,'Movie')['encoded']==read(second,'Movie')['encoded']
    report={'release_digest':old['sha256'],'scratch_build_digest':new['sha256'],'delivered_files':len(names),'same_paths':True,
        'reread_checks':tested,'different_bytes_by_format':dict(collections.Counter(f.suffix for f in delta)),'equal_files':len(names)-len(delta),
        'images_reviewed':len(results),'largest_mean_pixel_delta_0_to_255':max(r['mean'] for r in results),'peak_difference':max(r['max'] for r in results),
        'identical_video_bytes':{v.name:digest(v)==digest(second/v.relative_to(first)) for v in (first/'Listing/Preview').glob('*.mp4')},
        'notes':'The independent build uses no outside clips. Material names in the GLB audit are compared without slot order. Variable exporter identifiers, metadata and small render differences can change checksums.'}
    (first/'Verification/Rebuild.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('original',type=Path)
    cli.add_argument('regenerated',type=Path)
    args=cli.parse_args()
    compare(args.original,args.regenerated)
