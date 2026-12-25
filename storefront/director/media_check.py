"""Decode every delivered frame. Compare compilation frames to their original cuts and stereo to the mixes."""
from pathlib import Path
from fractions import Fraction
from PIL import Image
import json,hashlib,subprocess as sp,os,sys,wave,csv
import numpy as np
work=Path(os.environ['SW'])
source=Path(os.environ['TW'])/'reel'
qa=Path(os.environ['SQA'])
pilot='test' in sys.argv
folder=Path(os.environ['ARENA']) if pilot else work/'extracted'/'Town-at-Work-Studio'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
rows=list(csv.DictReader((folder/'In-Motion/Cues.csv').open(encoding='utf-8-sig')))
def run(*cmd):
    r=sp.run(list(map(str,cmd)),capture_output=True,check=True)
    assert not r.stderr,(cmd[-1],r.stderr[:260])
    return r.stdout
def decode(path):
    b=run('ffmpeg','-v','error','-xerror','-nostdin','-threads',2,'-i',path,'-map','0:v:0','-fps_mode','passthrough','-f','framemd5','pipe:1')
    lines=b.decode().splitlines()
    assert '#tb 0: 1/24'in lines and '#codec_id 0: rawvideo'in lines,(path,lines[:12])
    hashes=[]
    for line in lines:
        if not line or line.startswith('#'):continue
        stream,dts,pts,duration,size,digest=(s.strip()for s in line.split(','))
        assert list(map(int,[stream,dts,pts,duration]))==[0,len(hashes),len(hashes),1]
        hashes.append(digest)
    return hashes
def readwav(path):
    with wave.open(str(path),'rb')as io:
        assert io.getparams()[:3]==(2,2,48000)
        samples=np.frombuffer(io.readframes(io.getnframes()),'<i2').reshape(-1,2)
        assert np.max(np.abs(samples.astype(int)))<32767 and np.min(np.max(np.abs(samples),axis=0))>100
        return samples.astype(np.float32)/32768
mixes=[folder/row['wav'] for row in rows]
cat=folder/'One-More-Turn/Sound/One-More-Turn.wav'
def film(path):
    rel=path.relative_to(folder).as_posix()
    data=json.loads(run('ffprobe','-v','error','-show_streams','-show_chapters','-show_entries','format_tags','-of','json',path))
    assert not any(key in str(data)for key in ['/Users/','/private/','@gmail.com','/.codex/'])
    vids=[s for s in data['streams']if s['codec_type']=='video']
    aus=[s for s in data['streams']if s['codec_type']=='audio']
    assert len(vids)==1
    has_chapters=False;parts=[];music=[]
    if rel.startswith('In-Motion/Clips/'):width,height,total=1920,632,96
    elif rel.startswith('In-Motion/Scenes/'):
        width,height,total=1120,784,96
        item=rows[int(path.stem[-2:])-1];assert rel==item['mp4'];music=[folder/item['wav']]
    elif path.stem=='Town-at-Work-All-100':
        width,height,total=1920,1080,1920
        parts=[source/f'{n:02}/chapter.mp4'for n in range(1,21)]
    elif path.stem=='Town-at-Work-16-Duets':
        width,height,total=1600,900,1536
        parts=[work/f'two/{n:02}/chapter.mp4'for n in range(1,17)]
        music=mixes
        has_chapters=True
    elif path.stem in ['One-More-Turn','The-Landing']:width,height,total=1920,1080,216;music=[cat]
    elif path.stem=='Duck-Crossing':width,height,total=1536,864,192
    else:raise RuntimeError(rel)
    v=vids[0]
    assert [v['codec_name'],v['width'],v['height'],int(v['nb_frames']),v['avg_frame_rate'],v['pix_fmt']]==['h264',width,height,total,'24/1','yuv420p'],(rel,v)
    assert abs(float(v['start_time']))<.0001 and abs(float(v['duration'])-total/24)<.0001
    if has_chapters:
        for c,rec in zip(data['chapters'],rows,strict=True):
            assert c['tags']['title']==rec['title']
            assert float(c['start_time'])==float(rec['clip_in_seconds']) and float(c['end_time'])==4+float(c['start_time'])
    else:assert not data['chapters']
    hashes=decode(path)
    assert len(hashes)==total and len(set(hashes))>.9*total,(rel,len(hashes),len(set(hashes)))
    record=dict(path=rel,sha256=sha(path),width=width,height=height,frames=total,
        fps=24,distinct=len(set(hashes)),decoded_digest=hashlib.sha256(''.join(hashes).encode()).hexdigest(),chapters=len(data['chapters']))
    for i,c in enumerate(parts):
        assert decode(c)==hashes[i*96:(i+1)*96],(path.name,c)
    record['identical_chapters']=len(parts)
    assert len(aus)==int(bool(music))
    if music:
        a=aus[0]
        assert a['channels']==2 and int(a['sample_rate'])==48000 and a['codec_name']=='aac'
        assert abs(float(a['duration'])-total/24)<.002 and abs(float(a['start_time']))<.0001
        audio=np.frombuffer(run('ffmpeg','-nostdin','-v','error','-xerror','-threads',2,'-i',path,'-map','0:a:0','-f','f32le','pipe:1'),'<f4').reshape(-1,2)
        reference=np.concatenate([readwav(p)for p in music],axis=0)
        assert 0<=len(audio)-len(reference)<1024 and len(reference)==total*2000
        folded=audio[:len(reference)]
        corrs=[float(np.corrcoef(reference[:,i],folded[:,i])[0,1])for i in (0,1)]
        peak=float(np.abs(folded).max())
        assert min(corrs)>.965 and peak<.98,(rel,corrs,peak)
        record.update(mix_correlation=corrs,peak=peak,per_channel_samples=len(reference))
    print(path.name,total,record['identical_chapters'],record.get('mix_correlation','silent'),flush=True)
    return record
def main():
    if not pilot:
        doc=json.loads((qa/'Archive.json').read_text())
        assert sha(Path(os.environ['ARENA']).parent/doc['file'])==doc['sha256']
    pics={}
    for p in sorted(folder.rglob('*')):
        if p.suffix.lower()in ['.jpg','.png','.jpeg']:
            with Image.open(p)as im:
                assert im.format in ['JPEG','PNG'] and min(im.size)>=90,(p,im.size)
                im.load();pics[str(p.relative_to(folder))]=im.size
    sounds={str(p.relative_to(folder)):len(readwav(p))for p in sorted(folder.rglob('*.wav'))}
    assert len(sounds)==20 and sum(sounds.values())==100*48000
    movies=[film(p)for p in sorted(folder.rglob('*.mp4'))]
    report=dict(blobs=len(pics),wav=len(sounds),mp4=len(movies),pictures=pics,wav_per_channel=sounds,files=movies,
        decoded=sum(f['frames'] for f in movies),compared_chapters=sum(f['identical_chapters']for f in movies),
        presentation_checks='decoded frames including 24 Hz PTS and duration',min_audio_correlation=min(min(f['mix_correlation'])for f in movies if 'mix_correlation'in f),
        stereo=sum(int('mix_correlation'in f)for f in movies),archive='development'if pilot else doc['sha256'])
    if not pilot:
        assert len(movies)==41 and report['stereo']==19 and report['decoded']==7536 and report['compared_chapters']==36
        assert len(pics)==sum(count for k,count in doc['formats'].items()if k in ['.jpg','.jpeg','.png'])
    result=(work/'test/pilot-media.json')if pilot else qa/'Decoded.json'
    result.write_text(json.dumps(report,indent=1))
    print('DECODED',report['decoded'],'frames',report['mp4'],'movies',report['stereo'],'stereo',report['blobs'],'images',flush=True)
if __name__=='__main__':main()

