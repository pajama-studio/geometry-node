"""Encode and validate the pair of films and the in-page stills."""
from pathlib import Path
import os,sys,json,subprocess as sp,hashlib,math,wave
import numpy as np
from PIL import Image
d=Path(os.environ['EDIR']);w=Path(os.environ['EWORK'])
root=d/'One-More-Turn'
audio=root/'Sound/One-More-Turn.wav'
target=root/'Film';target.mkdir(exist_ok=True)
checks=d/'Verification';frames=216
width,height=1920,1080
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
def info(p):
    return json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_type,width,height,duration,start_time,sample_rate,channels,avg_frame_rate,nb_read_frames,codec_name','-of','json',p]))['streams']
def ff(*args):return ['ffmpeg','-nostdin','-loglevel','error','-hide_banner','-filter_threads','1','-threads','2',*map(str,args)]
def verify(path,folder):
    streams=info(path)
    assert len(streams)==2
    v,a=streams
    assert (v['width'],v['height'],int(v['nb_read_frames']),v['avg_frame_rate'],v['codec_name'])==(width,height,frames,'24/1','h264')
    assert a['codec_name']=='aac'and a['channels']==2 and int(a['sample_rate'])==48000
    for stream in streams:assert abs(float(stream['duration'])-9)<.001 and abs(float(stream['start_time']))<.001
    # FFmpeg decodes in presentation order. Compare the image and the 2-channel waveform.
    with wave.open(str(audio),'rb')as wav:original=np.frombuffer(wav.readframes(48000*9),'<i2').reshape(-1,2).astype(float)/32768.
    reconstructed=np.frombuffer(sp.check_output(ff('-i',path,'-vn','-f','f32le','pipe:1')),'<f4').reshape(-1,2)[:len(original)]
    assert len(reconstructed)==len(original)and np.isfinite(reconstructed).all()
    score=float(np.corrcoef(reconstructed.ravel(),original.ravel())[0,1])
    peak=float(abs(reconstructed).max())
    assert score>.97 and peak<.98,(score,peak)
    process=sp.Popen(ff('-i',path,'-an','-f','rawvideo','-pix_fmt','rgb24','pipe:1'),stdout=sp.PIPE)
    errors=[];hashes=set();moves=[];last=None
    for f in range(1,frames+1):
        buf=process.stdout.read(width*height*3)
        assert len(buf)==width*height*3
        pic=np.frombuffer(buf,dtype='uint8').reshape(height,width,3)
        hashes.add(hashlib.sha256(buf).hexdigest())
        pts=pic[::4,::4].astype(np.int16)
        if last is not None:moves.append(float(np.abs(pts-last).mean()))
        last=pts
        with Image.open(folder/('%03d.png'%f))as im:
            assert im.size==(width,height)
            expected=np.asarray(im.convert('RGB'))[::4,::4]
        errors.append(float(np.abs(pts-expected).mean()))
    assert not process.stdout.read(1)and not process.wait()
    assert max(errors)<4.0 and len(hashes)==frames,(max(errors),len(hashes))
    return dict(path=str(path.relative_to(root)),sha256=sha(path),bytes=path.stat().st_size,streams=streams,
        audio_correlation=score,audio_peak=peak,unique_decoded_frames=len(hashes),mean_colour_error=round(float(np.mean(errors)),4),
        largest_mean_colour_error=round(max(errors),4),min_step=round(min(moves),6),cut_boundaries=[i+2 for i,v in enumerate(moves)if v>12.0])
def encode(tag):
    folder=w/'shots'/tag
    metadata=json.loads((folder/'settings.json').read_text())
    source=sha(root/'One-More-Turn.blend')
    assert metadata['source_sha256']==source and metadata['fps']==24
    name='One-More-Turn'if tag=='cut'else'The-Landing'
    dst=target/(name+'.mp4')
    if dst.exists()and (checks/(name+'-Film.json')).is_file():
        prev=json.loads((checks/(name+'-Film.json')).read_text())
        if prev['sha256']==sha(dst)and prev['source_sha256']==source and prev['sound_sha256']==sha(audio):return
    records=[]
    for f in range(1,217):
        label='%03d'%f;pic=folder/(label+'.png')
        record=json.loads((folder/(label+'.json')).read_text())
        assert record['sha256']==sha(pic)and record['frame']==f
        assert all(record[k]==v for k,v in metadata.items())
        records.append(record)
    assert len(set(x['sha256']for x in records))==216
    cuts=[s['frame']for i,s in enumerate(records)if i and s['camera']!=records[i-1]['camera']]
    assert cuts==([20,55,83,102,132,155,177]if tag=='cut'else [])
    (checks/(name+'-Frames.json')).write_text(json.dumps(records,indent=1))
    vf='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'
    pending=dst.with_name(dst.stem+'-working.mp4')
    args=ff('-y','-framerate','24','-start_number','1','-i',folder/'%03d.png','-i',audio,
           '-map','0:v:0','-map','1:a:0','-t','9','-vf',vf,'-c:v','libx264','-threads','3',
           '-preset','slow','-crf','15','-r','24','-g','24',
           '-keyint_min','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
           '-c:a','aac','-ac','2','-b:a','256k','-ar','48000','-movflags','+faststart','-metadata','artist=Pajama Miniatures',
           '-metadata','title='+name.replace('-',' '),pending)
    sp.run(args,check=True)
    pending.replace(dst)
    report=verify(dst,folder)
    report.update(source_sha256=source,sound_sha256=sha(audio))
    (checks/(name+'-Film.json')).write_text(json.dumps(report,indent=2))
    print('Verified',name,report['bytes'],report['audio_correlation'],report['mean_colour_error'],report['cut_boundaries'],flush=True)
def stills():
    src=w/'shots/cut'
    files={'Boot':178,'Glance':159,'Tray':85,'Touch':43,'Step':145}
    for n,f in files.items():
        dest=root/'Stills'/(n+'.jpg')
        dest.parent.mkdir(exist_ok=True)
        name='%03d'%f
        row=json.loads((src/(name+'.json')).read_text())
        path=src/(name+'.png')
        assert row['sha256']==sha(path) and row['source_sha256']==sha(root/'One-More-Turn.blend')
        with Image.open(path)as im:
            im.convert('RGB').resize((1440,810),Image.Resampling.LANCZOS).save(dest,quality=94,subsampling=0,optimize=True)
if __name__=='__main__':
    args=sys.argv[1:] or ['cut','wide']
    for tag in args:
        if tag=='stills':stills()
        else:encode(tag)

