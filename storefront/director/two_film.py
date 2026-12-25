"""Pack the 16 exact native takes with and without a reading strip. Produce a single chaptered film."""
from pathlib import Path
from PIL import Image
import os,sys,json,hashlib,wave,subprocess as sp,shutil,math
import numpy as np
base=Path(os.environ['SW'])/'two'
studio=Path(os.environ['ARENA'])
review=Path(os.environ['TV'])/'Review'
dest=studio/'In-Motion/Scenes';dest.mkdir(exist_ok=True)
qa=Path(os.environ['SQA'])
def rd(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
original=sha(studio/'Duets/Duets.blend')
music=rd(qa/'Duet-sound.json')
titles=rd(qa/'Duet-cards.json')
assert original==music['source']
def ff(*args):
    return ['ffmpeg','-nostdin','-loglevel','error','-hide_banner','-y','-filter_complex_threads','1','-filter_threads','1','-threads','2',*map(str,args)]
def probe(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-of','json',str(path)]))
def check(path,w,h,n,audio=None,master=False):
    obj=probe(path)
    stream=obj['streams'];vid=stream[0]
    assert (vid['codec_name'],vid['width'],vid['height'],int(vid['nb_frames']),vid['avg_frame_rate'],vid['pix_fmt'])==('h264',w,h,n,'24/1','yuv420p')
    assert vid['color_space']=='bt709'
    assert abs(float(vid['duration'])-n/24)<.0001
    if master:
        assert len(obj['chapters'])==16
        for i,c in enumerate(obj['chapters']):
            assert abs(float(c['start_time'])-4*i)<.0001 and abs(float(c['end_time'])-4*(i+1))<.0001
            assert c['tags']['title']==titles[i]['title']
    t=int(vid['time_base'].split('/')[1])
    frames=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=pts','-of','json',str(path)])
    pts=[int(i['pts'])for i in json.loads(frames)['frames']]
    assert len(pts)==n and all(f*t==v*24 for f,v in enumerate(pts))
    result={'name':path.name,'bytes':path.stat().st_size,'sha256':sha(path),'frames':n,'fps':24,'resolution':[w,h],'duration':n/24,'presentation_timestamps':'every frame'}
    if audio:
        au=stream[1]
        assert au['codec_name']=='aac'and au['channels']==2 and au['sample_rate']=='48000'
        assert abs(float(au['duration'])-n/24)<.002 and abs(float(au['start_time']))<.0001
        with wave.open(str(audio),'rb')as wav:source=np.frombuffer(wav.readframes(wav.getnframes()),'<i2').reshape(-1,2).astype(np.float32)/32768.
        decoded=np.frombuffer(sp.check_output(ff('-i',path,'-vn','-f','f32le','pipe:1')),'<f4').reshape(-1,2)[:len(source)]
        assert decoded.shape==source.shape==(n*2000,2)
        corr=float(np.corrcoef(decoded.ravel(),source.ravel())[0,1]);peak=float(np.abs(decoded).max())
        assert corr>.965 and peak<.96,(path,corr,peak)
        result.update(stereo_frames=n*2000,soundtrack_correlation=corr,decoded_peak=peak)
    else:assert len(stream)==1
    return result
def options():
    return ['-c:v','libx264','-crf','16','-preset','fast','-threads','3','-pix_fmt','yuv420p','-g','24','-keyint_min','24','-sc_threshold','0','-r','24','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-movflags','+faststart']
def snd():return ['-c:a','aac','-b:a','192k','-ar','48000','-ac','2']
def verify_picture(video,folder,panel):
    w,h,x,y=(1600,900,44,58) if panel else (1120,784,0,0)
    raw=sp.Popen(ff('-i',video,'-an','-f','rawvideo','-pix_fmt','rgb24','pipe:1'),stdout=sp.PIPE)
    errors=[];coords=[];stamp=set();before=None;ch=[]
    for f in range(1,97):
        buf=raw.stdout.read(w*h*3)
        assert len(buf)==w*h*3
        pixels=np.frombuffer(buf,'uint8').reshape(h,w,3)
        content=pixels[y:y+784:4,x:x+1120:4].astype('int16')
        stamp.add(hashlib.sha256(content.tobytes()).digest())
        ref=np.asarray(Image.open(folder/('%03d.png'%f)).convert('RGB'))[::4,::4].astype('int16')
        errors.append(float(abs(content-ref).mean()))
        if before is not None:ch.append(float(np.abs(content-before).mean()))
        before=content
        if panel:
            # Detect the warm playhead in the centre of its track, independent of the renderer.
            bar=pixels[798:810,1198:1564,:].astype('int16')
            # Isolate the ochre centre of the cursor from the fixed terracotta cue stroke.
            dy,dx=np.nonzero(np.linalg.norm(bar-[205.,133.,76.],axis=-1)<24.)
            assert len(dx)>45 and np.all(np.bincount(dx,minlength=366).max()>=7),(f,len(dx))
            peak=int(np.argmax(np.bincount(dx)))
            dx=dx[abs(dx-peak)<12]
            assert len(dx)>45 and dx.max()-dx.min()>=7
            observed=1198.+float(dx.mean())+.5
            correct=1219+324.*(f-1)/95.
            coords.append(abs(correct-observed))
            if f in [1,56,72,96]:
                Image.fromarray(pixels).save(folder/('card-%02d.jpg'%f),quality=92,subsampling=0)
    assert not raw.stdout.read() and raw.wait()==0
    assert max(errors)<4 and len(stamp)>=89 and max(ch)>.3 and max(coords,default=0.)<1.65,(max(errors),len(stamp),max(ch),coords[:2],coords[-2:])
    return dict(frames=len(errors),distinct=len(stamp),maximum_image_mae=max(errors),peak_motion=max(ch),max_dial_pixel_error=max(coords,default=None))
def render(n):
    k='%02d'%n;d=base/k
    audio=studio/'In-Motion'/'Sound'/('Scene-'+k+'.wav')
    panel=d/'chapter.mp4';loop=dest/('Scene-'+k+'.mp4')
    info=rd(d/'source.json');label=rd(d/'title.json');sound=music['scenes'][n-1]
    assert info['source']==original and label==titles[n-1]and sound['hash']==sha(audio)
    assert sound['markers']==[label['frame_a'],label['frame_b']]==[info['frame_a'],info['frame_b']]
    hashes=[]
    for i in range(1,97):
        im=d/('%03d.png'%i)
        assert sha(im)==im.with_suffix('.sha256').read_text(),im
        hashes.append(sha(im))
    assert len(set(hashes))>=89
    inputs=dict(renders=hashlib.sha256(''.join(hashes).encode('ascii')).hexdigest(),sound=sha(audio),title=sha(d/'frame.png'),dial=sha(base/'marker.png'),version=2)
    record=d/'encoded.json'
    if record.exists()and loop.is_file()and panel.is_file()and not os.getenv('REDO'):
        summary=rd(record)
        if summary['source']==inputs and summary['scene']['sha256']==sha(loop) and summary['card']['sha256']==sha(panel):return
    chain=('[0:v]format=rgb24,split=2[photo][clean];[1:v]format=rgb24[page];'
           '[page][photo]overlay=x=44:y=58:format=rgb:shortest=1[design];[2:v]format=rgba[mark];'
           '[design][mark]overlay=x=1208+324*t*24/95:y=793:format=rgb:shortest=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[composite];'
           '[clean]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[solo]')
    sp.run(ff('-framerate','24','-start_number','1','-i',d/'%03d.png','-threads','1','-loop','1','-framerate','24','-i',d/'frame.png',
        '-threads','1','-loop','1','-framerate','24','-i',base/'marker.png','-i',audio,'-filter_complex',chain,
        '-map','[solo]','-map','3:a','-t','4',*options(),*snd(),'-metadata','title='+label['title'],loop,
        '-map','[composite]','-t','4',*options(),'-an',panel),check=True)
    basic=check(loop,1120,784,96,audio)
    wide=check(panel,1600,900,96)
    basic.update(verify_picture(loop,d,False));wide.update(verify_picture(panel,d,True))
    doc=dict(number=n,source=inputs,blender=info,chapter=label,scene=basic,card=wide)
    record.write_text(json.dumps(doc,indent=1))
    print('DUET',n,label['title'],loop.stat().st_size,round(basic['soundtrack_correlation'],4),wide['max_dial_pixel_error'],flush=True)
def join():
    dirs=[base/('%02d'%i)for i in range(1,17)]
    records=[rd(d/'encoded.json')for d in dirs]
    sound=base/'Complete.wav'
    meta=';FFMETADATA1\ntitle=Town at Work | 16 duets\nartist=Pajama Miniatures\n'
    with wave.open(str(sound),'wb')as wavefile:
        wavefile.setparams((2,2,48000,0,'NONE','none'))
        for i,(r,d)in enumerate(zip(records,dirs)):
            assert r['blender']['source']==original and r['chapter']==titles[i]
            assert sha(d/'chapter.mp4')==r['card']['sha256']
            assert sha(dest/r['scene']['name'])==r['scene']['sha256']
            f=studio/'In-Motion'/'Sound'/('Scene-%02d.wav'%(i+1))
            assert sha(f)==r['source']['sound']
            with wave.open(str(f),'rb')as wav:wavefile.writeframes(wav.readframes(192000))
            meta+='[CHAPTER]\nTIMEBASE=1/24\nSTART=%d\nEND=%d\ntitle=%s\n'%(96*i,96*(i+1),titles[i]['title'])
    (base/'join.ffmeta').write_text(meta)
    (base/'parts.txt').write_text(''.join("file '"+d.name+"/chapter.mp4'\n"for d in dirs))
    movie=review/'Town-at-Work-16-Duets.mp4'
    sp.run(ff('-f','concat','-safe','1','-i',base/'parts.txt','-i',sound,'-i',base/'join.ffmeta','-map','0:v','-map','1:a',
              '-map_metadata','2','-map_chapters','2','-c:v','copy',*snd(),'-movflags','+faststart',movie),check=True)
    report=check(movie,1600,900,1536,sound,True)
    (qa/'Duet-film.json').write_text(json.dumps(dict(film=report,cast=32,source=original,scenes=records),indent=1))
    shutil.copyfile(movie,studio/movie.name)
    shutil.copyfile(base/'01'/'poster.jpg',studio/'Media'/'Duets.jpg')
    print('MASTER',report,flush=True)
for task in sys.argv[1:]:
    if task=='join':join()
    elif task=='ready':
        for i in range(1,17):
            d=base/('%02d'%i)
            if (d/'096.sha256').is_file():render(i)
    else:render(int(task))
