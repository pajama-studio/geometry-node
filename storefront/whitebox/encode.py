"""Encode only frames drawn by the product. Record counts and preserve the uninterrupted route."""
from pathlib import Path
import json,os,hashlib,subprocess
W=Path(os.environ['W']);O=Path(os.environ['O'])
V=O/'Listing/Preview';V.mkdir(parents=True,exist_ok=True)
movie=json.loads((W/'movie.json').read_text())
assert movie['pass'] and len(movie['shots'])==13
marks=movie['marks']
all_frames=[W/'motion'/('%05d.png'%i) for i in range(movie['frames'])]
assert all(p.is_file() and p.stat().st_size>2000 for p in all_frames)
samples=[hashlib.sha256(f.read_bytes()).hexdigest() for f in all_frames]
assert all(a!=b for a,b in zip(samples[marks['lap']:marks['lap_end']-1],samples[marks['lap']+1:marks['lap_end']]))
compiled={}
for name,start,end in [('First-Play',0,len(samples)),('Full-route',marks['startlap'],marks['lap_end']+3)]:
    output=V/(name+'.mp4')
    args=['ffmpeg','-loglevel','error','-y','-framerate','30','-start_number',str(start),'-i',str(W/'motion'/'%05d.png'),'-frames:v',str(end-start),'-an','-c:v','libx264','-preset','fast','-threads','5','-crf','16','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p','-movflags','+faststart',str(output)]
    subprocess.run(args,check=True)
    obj=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,width,height,r_frame_rate,duration,codec_name','-of','json',str(output)]))['streams'][0]
    assert int(obj['nb_frames'])==end-start and obj['width']==1440 and obj['height']==900
    compiled[name]=obj
    print(output.name,obj,flush=True)
movie.update(encoded=compiled)
(O/'Verification/Movie.json').write_text(json.dumps(movie,indent=2))

