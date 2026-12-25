"""Re-read all 288 output frames and the audio before making the comparison available."""
import sys,os,subprocess as sp,shutil,json,hashlib,ast
from pathlib import Path
import numpy as np
from PIL import Image
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent))
from two_film import ff,check,sha,probe
work=Path(os.environ['SW']);tmp=work/'conduct';qa=Path(os.environ['SQA'])
review=Path(os.environ['SR'])/'Examples';review.mkdir(exist_ok=True)
video=tmp/'Who-leads.mp4'
def read(f):return json.loads(f.read_text())
def main():
    m=check(video,1600,900,288,tmp/'Who-leads.wav')
    ch=probe(video)['chapters']
    assert [c['tags']['title']for c in ch]==['Luc leads','Ana leads','Watch Ana’s heel']
    assert [float(c['start_time'])for c in ch]==[0.,4.,8.] and float(ch[-1]['end_time'])==12.
    source=read(tmp/'Control.json')
    inputs=read(tmp/'inputs.json')
    music=read(tmp/'Music.json')
    assert inputs['music']==music['master']==sha(tmp/'Who-leads.wav')
    assert inputs['source'][0]==read(work/'two/01/encoded.json')['source']['renders']
    assert source['source']==read(qa/'Duet-film.json')['source']
    assert source['version']==sha(base/'timing.py')
    assert source['marks']==[56,35]and source['side_mm']>120 and source['max_mm']<.002
    raw=sp.Popen(ff('-i',video,'-an','-f','rawvideo','-pix_fmt','rgb24','pipe:1'),stdout=sp.PIPE)
    errors=[];screens=[];ids=set();cursor=[]
    for f in range(288):
        k,i=divmod(f,96)
        buf=raw.stdout.read(1600*900*3)
        assert len(buf)==1600*900*3
        ids.add(hashlib.sha256(buf).hexdigest())
        frame=np.frombuffer(buf,'uint8').reshape(900,1600,3)
        for side in ([0,1]if k==2 else [k]):
            x,y,w,h,c=(46+768*side,243,740,518,795)if k==2 else (44,58,1120,784,871)
            p=(tmp/'alternate'if side else work/'two/01')/('%03d.png'%(i+1))
            source_frame=Image.open(p)
            if k==2:source_frame=source_frame.resize((740,518),Image.Resampling.LANCZOS)
            expect=np.asarray(source_frame).astype('int16')
            delta=abs(expect[::3,::3]-frame[y:y+h:3,x:x+w:3])
            errors.append(float(delta.mean()))
            mid=x+round(w*i/95);track=frame[c-8:c+9,mid-8:mid+9,:]
            assert track[:,:,0].min()<128 and track[:,:,1].min()<114,(c,mid)
            cursor.append([k,i+1,mid,c])
        if f in [55,130,226,258]:
            name='Compare-%03d.jpg'%(f+1)
            Image.fromarray(frame).save(tmp/name,quality=95,subsampling=0)
            screens.append(name)
    assert not raw.stdout.read()and raw.wait()==0
    assert len(ids)==288 and max(errors)<4.8,(len(ids),max(errors))
    for test in source['glb']:
        assert sha(tmp/test['name'])==test['sha256'] and test['frames']==97
        assert test['worst_mm']<.1 and test['minimum_projected_gap_mm']>120
    archive=read(qa/'Archive.json')
    assert sha(Path(os.environ['SR'])/archive['file'])==archive['sha256']
    for f in [video,tmp/'Compare-227.jpg']:shutil.copyfile(f,review/f.name)
    assert sha(review/video.name)==m['sha256']
    proof=dict(film=m,archive=archive['sha256'],codes=read(tmp/'Export.json'),marks=source['marks'],check=source,
               control_positions=len(cursor),decoded_frames=len(ids),image_comparisons=len(errors),max_rgb_mae=max(errors),originals=inputs,
               footfalls=music['footfalls'],chapter_times_seconds=[0,4,8],released=False)
    (review/'Check.json').write_text(json.dumps(proof,indent=1))
    code=review/'Source';code.mkdir(exist_ok=True)
    for name in 'lettering.cjs film.cjs mix.py export.cjs timing.py verify.py README.md'.split():
        f=base/name
        if f.suffix=='.py':ast.parse(f.read_text(),filename=name)
        if f.suffix=='.cjs':sp.run(['node','--check',str(f)],check=True)
        shutil.copyfile(f,code/f.name)
    (review/'SHA256SUMS.txt').write_text(''.join(sha(f)+'  '+f.relative_to(review).as_posix()+'\n'for f in sorted(review.rglob('*'))if f.is_file()and f.name not in ['.DS_Store','SHA256SUMS.txt']))
    sp.run(['shasum','-a','256','-c','SHA256SUMS.txt'],cwd=review,check=True)
    print('VERIFIED',m,len(errors),max(errors))
if __name__=='__main__':main()

