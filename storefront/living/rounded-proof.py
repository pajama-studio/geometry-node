"""Render actual model, matched light, framing, resolution and sampling."""
from pathlib import Path
exec(Path('studio-photo.py').read_text().split('args=sys.argv')[0])
import camera3
job,doc,m=route(3);dest=stage/'roundcheck'
for i,key,w,h,view,f in [
 (53,'Lid',965,904,(3.204,-10.,4.327),72),
 (1,'Claw',1024,891,(2.877,-10.,3.673),38),
 (23,'Cup',1240,1186,(3.4,-10.,4.395),55)]:
 path=job/m['items'][i-1]['files']['0']['path']
 shoot(path,dest/(key+'-after.png'),w=w,h=h,view=view,frame=f,margin=1.048 if key!='Cup' else 1.073,paper=camera3.blue,ambient=.375,bias=-.74,samples=9)
 print(key,flush=True)

