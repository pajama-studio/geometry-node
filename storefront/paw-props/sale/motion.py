"""Render preview files from 12 fps real rendered model frame sequences."""
from pathlib import Path
import sys,os,subprocess,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sale.buyer import *
films=[(8,'07-Herring-latch'),(11,'08-Clockwork-mouse'),(77,'09-Window-crossing'),(98,'10-Cat-carousel')]
def movie(i,slug):
 row=load(box/'index.json')[i-1];src=work/'lamp'/f'Loop{i:03d}';dest=media/(slug+'.gif')
 assert len(list(src.glob('f???.png')))==round(row['duration']*12)
 for width in (576,512,448,384):
  ff=['ffmpeg','-v','error','-y','-threads','2','-filter_complex_threads','2','-framerate','12','-i',str(src/'f%03d.png'),'-filter_complex',f"[0:v]fps=12,scale={width}:-1:flags=lanczos,split[x][p];[p]palettegen=max_colors=192:stats_mode=full[pal];[x][pal]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle",'-loop','0',str(dest)]
  subprocess.run(ff,check=True)
  if dest.stat().st_size<2800000:break
 inf=json.loads(subprocess.check_output(['ffprobe','-v','quiet','-print_format','json','-show_streams',str(dest)]))['streams'][0]
 assert abs(float(inf['duration'])-row['duration'])<.03 and int(inf['nb_frames'])==round(row['duration']*12)
 hashes=subprocess.check_output(['ffmpeg','-v','error','-i',str(dest),'-f','framemd5','-']).decode().splitlines()
 unique=len(set(t.split(',')[-1]for t in hashes if not t.startswith('#')))
 assert unique>=10
 stats=dict(slug=slug,source=row['file'],sourceSHA256=digest(box/row['file']),gifSHA256=digest(dest),bytes=dest.stat().st_size,width=width,frames=int(inf['nb_frames']),unique=unique,duration=float(inf['duration']),fps=12)
 print(stats,flush=True)
 dump(work/(slug+'.json'),stats)
if __name__=='__main__':
 for i,slug in films:
  if len(sys.argv)==1 or str(i)in sys.argv[1:]:movie(i,slug)
