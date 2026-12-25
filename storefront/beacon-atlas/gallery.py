from craft import *
from pathlib import Path
from html import escape
def write_gallery():
 body=['''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Beacon Atlas · All models</title><link rel="stylesheet" href="atlas.css"><style>
 header{display:flex;gap:22px;align-items:center;flex-wrap:wrap;padding:19px 4vw;background:var(--paper);position:sticky;top:0;z-index:2;border-bottom:1px solid var(--line)}
 header a{color:var(--rust)}main{max-width:1560px;padding:30px 4vw;margin:auto}section{display:grid;gap:31px 23px;grid-template-columns:repeat(auto-fill,minmax(204px,1fr));padding-block:25px 58px}.entry p{margin-top:6px}.entry a.photo{cursor:zoom-in}#lights,#harbour{scroll-margin-top:109px}h1{font-size:42px}article{scroll-margin-top:94px}
 @media(max-width:680px){section{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:14px}header{gap:5px 17px;font-size:13px}h1{font-size:32px}}
 </style></head><body><header><a href="../START.html">Open 3D atlas</a><a href="#lights">Lighthouses</a><a href="#harbour">Harbour</a><a href="Chart.html">Map</a><a href="Instructions.html">Guide</a></header><main><h1 id="lights">100 lighthouses</h1><p>Open a picture at full size or save the matching GLB. All reference links lead to external file records.</p><section>''']
 rows=json.loads((W/'atlas-index.json').read_text())['catalog']
 for m in rows:
  i=m['id'];nm=escape(m['name']);code=m['code']
  if i==101:body.append('</section><h1 id="harbour">50 harbour pieces</h1><section>')
  f=escape(m['file']);pic='Cards/'+code+'.jpg';y=round(m['high'][2]-m['low'][2],2);cat=escape(m['family'])
  dims=(530,630) if i<=100 else (469,432)
  label=escape(m.get('source',''));source=escape(m.get('photo',''))
  visit=f'<a href="../START.html#town/{code}">Visit</a>' if i<=100 else ''
  photo=f'<p>Reference · <a href="{source}" target="_blank" rel="noreferrer noopener">{label} ↗</a></p>' if i<=100 else ''
  body.append(f'<article id="n{code}" class="entry"><a class="photo" href="{pic}"><img loading="lazy" src="{pic}" width="{dims[0]}" height="{dims[1]}" alt="{nm}"><span class="number">{code}</span></a><h3>{nm}</h3><p>{cat} · {y} m</p>{photo}<div class="links"><a href="../START.html#solo/{code}">Inspect</a>{visit}<a href="../{f}" download>GLB ↓</a></div></article>')
 body.append('</section></main></body></html>')
 (K/'Guide'/'Gallery.html').write_text('\n'.join(body))
if __name__=='__main__':write_gallery()
