"""Private release review. Export the original 24-fps frames, present both chapter loops and the full film."""
from pathlib import Path
from PIL import Image
import subprocess as sp,os,json,sys,hashlib
import numpy as np
base=Path(os.environ['TW'])/'reel'
release=Path(os.environ['TV'])/'Review'
out=release/'In-Motion'
(out/'Clips').mkdir(exist_ok=True,parents=True)
def readinfo(file):
    stream=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=width,height,duration,avg_frame_rate,nb_read_frames,codec_name','-of','json',str(file)]))['streams'][0]
    return dict(width=stream['width'],height=stream['height'],duration=float(stream['duration']),frames=int(stream['nb_read_frames']),rate=stream['avg_frame_rate'],codec=stream['codec_name'],bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
def test(file,h=632,frames=96):
    info=readinfo(file)
    assert (info['width'],info['height'],info['frames'],info['rate'],info['codec'])==(1920,h,frames,'24/1','h264'),info
    assert abs(info['duration']-frames/24)<1e-5
    return info
def ff(*cmd):sp.run(['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y','-filter_complex_threads','1','-filter_threads','1',*map(str,cmd)],check=True)
def enc(path,quality=16):return ['-c:v','libx264','-threads','3','-preset','fast','-crf',str(quality),'-g','48','-keyint_min','24','-r','24','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-movflags','+faststart','-an',str(path)]
def assemble(n,partial=False):
    seq='%02d'%n
    path=base/seq
    clip=out/'Clips'/('Shift-'+seq+'.mp4')
    part=path/'chapter.mp4'
    fn=path/'receipt.json'
    if not partial and clip.exists() and part.exists() and fn.is_file() and not os.getenv('REDO'):return
    shots=json.loads((path/'shot.json').read_text())
    hashes=[]
    for f in range(1,97):
        file=path/('%03d.png'%f)
        if partial and not file.exists():break
        with Image.open(file) as img:
            assert img.size==(1920,632),file
            img.verify()
        hashes.append(hashlib.sha256(file.read_bytes()).hexdigest())
    frames=len(hashes)
    assert frames>3 and len(set(hashes))>=min(frames-1,80)
    if partial:
        clip=path/'clip-sample.mp4'
        part=path/'chapter-sample.mp4'
    else:assert frames==96
    chain='[0:v]format=rgb24,split=2[photo][detail];[1:v]format=rgb24[page];[page][photo]overlay=x=0:y=190:format=rgb:shortest=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[panel];[detail]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[cut]'
    ff('-threads','2','-framerate','24','-start_number','1','-i',path/'%03d.png','-threads','1','-loop','1','-framerate','24','-i',path/'editorial.png','-filter_complex',chain,
        '-map','[cut]','-frames:v',frames,*enc(clip,15),'-map','[panel]','-frames:v',frames,*enc(part,16))
    raw=test(clip,632,frames)
    wide=test(part,1080,frames)
    # Check five separate moving regions and decoding against actual frames.
    d=sp.run(['ffmpeg','-nostdin','-loglevel','error','-threads','2','-i',str(clip),'-vf',r"select=eq(n\,0)+eq(n\,"+str(min(frames-1,44))+')','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','pipe:1'],capture_output=True,check=True)
    arr=np.frombuffer(d.stdout,np.uint8).reshape(2,632,1920,3).astype(np.int16)
    source=np.stack([np.array(Image.open(path/('%03d.png'%i)).convert('RGB'))for i in (1,min(frames,45))],axis=0)
    mae=np.abs(arr-source).mean()
    moved=np.abs(arr[1]-arr[0]).reshape(632,5,384,3).mean(axis=(0,2,3))
    assert mae<5.,(seq,mae)
    assert min(moved)>1.,(seq,moved)
    print('ENCODED',seq,frames,raw['bytes'],wide['bytes'],round(mae,2),'movement',np.round(moved,2),flush=True)
    if partial:return
    frame_file=out/'Clips'/('Shift-'+seq+'.jpg')
    Image.open(path/'045.png').convert('RGB').save(frame_file,quality=93,optimize=True,subsampling=0)
    poster=Image.open(path/'editorial.png').convert('RGB')
    poster.paste(Image.open(path/'045.png'),(0,190))
    poster.save(path/'sample.jpg',quality=93,optimize=True,subsampling=0)
    record={'chapter':n,'source':shots,'digest_96_frames':hashlib.sha256(''.join(hashes).encode('ascii')).hexdigest(),'distinct_frames':len(set(hashes)),'loop':raw,'panel':wide,'decoded_mae':float(mae),'region_change_from_1_to_45':list(map(float,moved))}
    fn.write_text(json.dumps(record,indent=2))
def join():
    seqs=[base/('%02d'%n)for n in range(1,21)]
    docs=[json.loads((f/'receipt.json').read_text())for f in seqs]
    names=[a['code']for doc in docs for a in doc['source']['bounds_px']]
    assert len(names)==len(set(names))==100
    assert names==[v['code']for v in json.loads((Path(os.environ['TW'])/'Readback/Town-at-Work/Catalogue.json').read_text())['roles']]
    (base/'chapters.txt').write_text(''.join("file '"+f.name+"/chapter.mp4'\n"for f in seqs))
    dest=release/'Town-at-Work-All-100.mp4'
    ff('-f','concat','-safe','1','-i',base/'chapters.txt','-c','copy','-an','-movflags','+faststart',dest)
    data=test(dest,1080,1920)
    report={'film':data,'cast':len(names),'chapters':docs}
    (release/'All-100-motion-checks.json').write_text(json.dumps(report,indent=2))
    print('PASS',data)
for key in sys.argv[1:]:
    if key=='join':join()
    elif key=='pilot':assemble(1,True)
    elif key=='ready':
        for n in range(1,21):
            last=base/('%02d'%n)/'096.png'
            if last.exists() and last.stat().st_size>100000:assemble(n)
    else:assemble(int(key))
