"""Single start page, printable instructions, north-up chart and object transforms."""
from craft import *
import shutil,csv,io,html,re
G=K/'Guide'
chart_header="""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Beacon Hill · Station chart</title>
<style>
*{box-sizing:border-box}body{margin:0;font:15px/1.45 system-ui,sans-serif;color:#163b40;background:#faf7ed}
header{position:sticky;top:0;z-index:3;display:flex;align-items:center;flex-wrap:wrap;justify-content:space-between;gap:8px 22px;padding:15px 3vw;background:inherit;border-bottom:1px solid #dad9c5}
header a{color:#ad3d2e;text-underline-offset:4px;font-weight:600}header span{font-size:13px}
section{overflow:auto;max-height:calc(100dvh - 64px)}
figure{position:relative;width:max(100%,1720px);margin:0 auto;max-width:2740px}
figure img{display:block;width:100%;height:auto}
figure a{position:absolute;transform:translate(-50%,-50%);width:1.58%;aspect-ratio:1;border-radius:100%;text-decoration:none}
figure a:is(:hover,:focus-visible){outline:4px solid #df572d;z-index:4}
figure a span{opacity:0;pointer-events:none;position:absolute;background:#153c41;color:white;font-weight:600;font-size:14px;border-radius:7px;padding:8px 12px;white-space:nowrap;bottom:125%;left:50%;transform:translateX(-50%)}
figure a:is(:hover,:focus-visible) span{opacity:1}
@media(max-width:540px){header span{order:3;width:100%}section{max-height:calc(100dvh - 101px)}}
@media print{figure{width:100%}header{display:none}section{overflow:visible}}
</style></head><body><header><a href="../START.html#explore">← Explore Beacon Hill</a><span>Scroll to a number and select it to open that lighthouse in town.</span><a href="Numbered-map.jpg" download>Save chart ↓</a></header><section><figure><img src="Numbered-map.jpg" width="2740" height="2410" alt="Station numbers on the north-up island chart">
"""
def csvout(p,cols,rows):
 with p.open('w',encoding='utf-8',newline='') as f:
  t=csv.writer(f);t.writerow(cols);t.writerows(rows)
def write():
 from gallery import write_gallery
 write_gallery()
 info=json.loads((W/'atlas-index.json').read_text());items=info['catalog']
 plan=json.loads((W/'map.json').read_text());lots={p['id']:p for p in plan['lots']}
 for src in ('app.js','atlas.css','viewer.js'):shutil.copyfile(D/src,G/src)
 for src in ('ART-LICENCE.txt','SOFTWARE-LICENCE.txt'):shutil.copyfile(D/src,K/src)
 manual=(D/'manual.html').read_text()
 (K/'START.html').write_text((D/'start.html').read_text().replace('<!--GUIDE-->',manual))
 static_guide=re.sub(r'(href|src)="',r'\1="../',manual)
 (G/'Instructions.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="atlas.css"><title>Beacon Atlas · Illustrated instructions</title></head><body><main class="manual">'+static_guide+'</main></body></html>')
 pins=[];models=[];spots=[]
 for m in items:
  i=m['id'];c=m['code'];lng=m['name'];loc=m.get('street','')
  dims=[round(x-y,5) for x,y in zip(m['high'],m['low'])]
  models.append([c,lng,m['family'],*dims,m['tri'],m['size'],len(m['parts']),m['file'],loc,m.get('source',''),m.get('photo','')])
  if i>100:continue
  u,v,z=m['at'];x=50+u/473*100;y=50-(v-19)*2740/473/2410*100
  title=html.escape(c+' · '+lng,quote=True)
  pins.append(f'<a href="../START.html#town/{c}" style="left:{x:.6f}%;top:{y:.6f}%" aria-label="{title}"><span>{title}</span></a>')
  lot=lots[i]
  spots.append([c,lng,m['group'],loc,*(round(q,6) for q in m['at']),round(math.degrees(m['angle']),6),round(lot['w'],4),round(lot['d'],4),*(round(q,5) for q in lot['loc']),round(z+m['lens'],5),'Deck' if lot['ocean'] else 'Stone',m['file']])
 (G/'Chart.html').write_text(chart_header+'\n'.join(pins)+'</figure></section></body></html>\n')
 csvout(K/'Models.csv',['Code','Model','Family','Width X (m)','Depth Y (m)','Height Z (m)','Triangles','GLB bytes','Mesh layers','File','Street','Photo reference','Photo record'],models)
 csvout(K/'Placements.csv',['Code','Model','District','Street','Blender root X (m)','Blender root Y (m)','Blender root Z (m)','Rotation about Z (degrees)','Pad width (m)','Pad depth (m)','Pad centre X (m)','Pad centre Y (m)','Pad surface Z (m)','Lens above water (m)','Pad type','File'],spots)
 paths={str(p.relative_to(K)) for p in K.rglob('*') if p.is_file() and p.name not in ('.DS_Store','Thumbs.db')};paths.add('Files.txt')
 (K/'Files.txt').write_text('Beacon Atlas | 1.0.0 | Pajama Miniatures\nExtract all files and open START.html.\nPaths are relative to the Beacon-Atlas directory.\n\n'+'\n'.join(sorted(paths))+'\n')
 print('Records',len(pins),len(models),'Files',len(paths))
if __name__=='__main__':write()
