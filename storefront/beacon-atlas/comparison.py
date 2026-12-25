"""Pixel comparisons at fixed angles plus silent tour decode checks."""
from craft import *
from PIL import Image
import numpy as np, subprocess, shutil, csv, html
from html import escape
proof=W/'reopened'
tests=R/'Tests';tests.mkdir(exist_ok=True)
def dump(name,items): (tests/name).write_text(json.dumps(items,indent=2)+'\n')
def tour():
 film=OUT/'Listing/Preview/Beacon-Atlas-Tour.mp4'
 opts=['-v','error','-show_entries','stream=index,codec_name,codec_type,width,height,pix_fmt,r_frame_rate,duration,nb_frames:format=size,duration','-of','json']
 stats=json.loads(subprocess.check_output(['ffprobe',*opts,str(film)]))
 stream,=stats['streams']
 assert (stream['codec_name'],stream['pix_fmt'],stream['r_frame_rate'],stream['width'],stream['height'],stream['nb_frames'])==('h264','yuv420p','24/1',1920,1080,'648')
 assert float(stats['format']['duration'])==27
 raw=subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(film),'-map','0:v:0','-vf','scale=240:135,format=gray','-f','rawvideo','-'])
 x=np.frombuffer(raw,dtype=np.uint8).reshape((648,135,240)).astype(np.int16)
 light=x.mean((1,2));con=x.std((1,2));motion=np.abs(x[1:]-x[:-1]).mean((1,2))
 assert con.min()>9 and light.min()>15 and light.max()<250
 assert (motion==0).sum()==0
 stats.update(sha256=hashlib.sha256(film.read_bytes()).hexdigest(),filename=film.name,min_frame_mean_luma=float(light.min()),max_frame_mean_luma=float(light.max()),min_frame_luma_std=float(con.min()),min_adjacent_change=float(motion.min()),tested=len(light),method='All frames decoded to 240 x 135 luma. Blank and repeated frame tests.')
 dump('Tour.json',stats)
 print('Movie',stats['format'],stats['min_adjacent_change'],stats['min_frame_luma_std'])
def pair(label,a,b):
 x,y=(np.asarray(Image.open(p).convert('RGB')).astype(np.int16) for p in (a,b))
 diff=np.abs(x-y)
 return dict(name=label,width=x.shape[1],height=x.shape[0],mean_channel_error=float(diff.mean()),peak_channel_error=int(diff.max()),fraction_over_10=float((diff.max(2)>10).mean()))
def images():
 shots=[pair('Beacon-Hill',proof/'Native.png',proof/'GLB.png')]
 reverse=tests/'Reverse';reverse.mkdir(exist_ok=True)
 front=tests/'Reimport';front.mkdir(exist_ok=True)
 report=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Beacon Hill · Archive inspection</title><style>
body{max-width:1160px;margin:0 auto;padding:0 3vw 60px;background:#fcf8ee;color:#153337;font:16px/1.52 -apple-system,Arial,sans-serif}
h1,h2{font:normal clamp(26px,4vw,54px)/1.2 Georgia,serif;margin:.55em 0 .25em}
h2{font-size:30px}p{max-width:740px}small{letter-spacing:.12em;text-transform:uppercase;font-size:12px}
a{color:#a4362a;text-underline-offset:3px}nav{position:sticky;top:0;padding:8px 0;display:flex;flex-wrap:wrap;gap:6px 18px;background:#fcf8ee;border-bottom:1px solid #cebfa8}
section{margin-top:35px;scroll-margin-top:83px;border-top:1px solid #cebfa8}
.panels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}img{display:block;width:100%}figure{margin:0}figcaption{font-size:13px;margin-top:6px}b{font-variant-numeric:tabular-nums}button{font:inherit}
</style><body id="top"><h1>Beacon Hill</h1><small>Archive inspection · v1.0.0</small><p>Left to right, the original model, the extracted GLB under the same light and the GLB from the other side. Matched frames are compared before JPEG encoding. A value of zero indicates identical RGB channels. Use the number links to jump through the collection.</p><nav><a href="#top">Top</a>''']
 def panel(src,desc):
  return '<figure><a href="'+src+'"><img loading="lazy" src="'+src+'" alt="'+escape(desc)+'"></a><figcaption>'+escape(desc)+'</figcaption></figure>'
 models=json.loads((W/'atlas-index.json').read_text())['catalog']
 report.extend('<a href="#n'+m['code']+'">'+m['code']+'</a>' for m in models if (m['id']-1)%10==0)
 report.append('</nav><section><h2>All 100 in town</h2><div class="panels">')
 for label,desc in [('Native','Reopened scene · day'),('GLB','Reimport · day rig reapplied'),('Lanterns','Reopened scene · evening')]:
  out=tests/(label+'.jpg')
  Image.open(proof/(label+'.png')).convert('RGB').save(out,quality=94,subsampling=0,optimize=True)
  report.append(panel('Tests/'+out.name,desc))
 report.append('</div></section>')
 for m in models:
  code=m['code'];name=m['label']+'.png';source=W/('towers' if m['id']<=100 else 'harbour')/name
  result=pair(m['label'],source,proof/name);shots.append(result)
  for p,q in [(proof/name,front),(proof/'Reverse'/name,reverse)]:
   img=Image.open(p).convert('RGB');assert np.std(np.asarray(img))>4
   img.save(q/(code+'.jpg'),quality=90,subsampling=0,optimize=True)
  report.append('<section id="n'+code+'"><h2>'+code+' · '+escape(m['name'])+'</h2><p>'+escape(m['family'])+' · '+format(m['tri'],',')+' triangles · mean channel delta <b>'+format(result['mean_channel_error'],'.5f')+'</b> / 255</p><div class="panels">'+panel('../Beacon-Atlas/Guide/Cards/'+code+'.jpg','Master card')+panel('Tests/Reimport/'+code+'.jpg','GLB · same camera')+panel('Tests/Reverse/'+code+'.jpg','GLB · reverse')+'</div>')
  if 'photo' in m:
   report.append('<p>'+escape(m['cue'])+' <a href="'+escape(m['photo'])+'" rel="noreferrer" target="_blank">'+escape(m['source'])+' ↗</a></p>')
  report.append('</section>')
 report.append('</body></html>')
 (R/'Inspection.html').write_text('\n'.join(report))
 assert len(shots)==151
 max_frame=max(shots,key=lambda x:x['mean_channel_error'])
 print('Largest delta',max_frame)
 dump('Frame-comparison.json',dict(description='Mean absolute RGB error in 8-bit levels. The city uses the reopened native file and GLB with the reference daylight rig reapplied. The individual models use the master renders and the extracted GLBs under identical cameras and lighting.',matched=151,reverse=150,pairs=shots))
 assert max_frame['mean_channel_error']<.14,max_frame
 assert max(s['fraction_over_10'] for s in shots)<.004
def refs():
 rows=json.loads((D/'references.json').read_text())
 hashes=set()
 if not (W/'refs'/'NC3.jpg').is_file():
  if (D/'Photo-index.csv').is_file():shutil.copy2(D/'Photo-index.csv',R/'Photo-index.csv')
  return
 with (R/'Photo-index.csv').open('w',newline='') as f:
  out=csv.writer(f)
  out.writerow(['No.','Fictional model','Photographic reference','File record','Discovery page','Design cue','Review width','Review height','Thumbnail SHA-256'])
  for d in rows:
   p=W/'refs'/(d['ref']+'.jpg')
   digest=hashlib.sha256(p.read_bytes()).hexdigest();hashes.add(digest)
   out.writerow([str(d['id']).zfill(3),d['local'],d['reference'],d['photo'],d['source'],d['cue'],*Image.open(p).size,digest])
 assert len(hashes)==len(set(d['photo'] for d in rows))==len(rows)==100
 print(len(hashes),'unique review images, metadata only')
if __name__=='__main__':
 tour();refs()
 if 'tour' not in sys.argv:images()

