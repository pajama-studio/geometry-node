"""Produce the illustrated standalone English guide, licences and manifest."""
from craft import *
import re,shutil,html
def main():
 g=K/'Guide'
 rows=json.loads((W/'catalog.json').read_text())
 body=(D/'field.html').read_text()
 shapes=''
 for i in range(0,100,5):
  q=rows[i];z=rows[i+4]
  small=rows[i:i+5]
  assert len(set(p['cut'] for p in small))==1
  dims=[v['L'] for v in small]
  shapes+=f'<div class="entry"><a href="../START.html#{q["id"]}">{q["id"]}–{z["id"]}</a><div><strong>{q["cut"]}</strong><span>{q["series"]} · {min(dims):,}–{max(dims):,} mm</span></div></div>\n'
 body=body.replace('{{SHAPES}}',shapes)
 def figure(m):
  name,caption=m.groups();src='Plates/'+name+'.webp'
  assert (g/src).is_file()
  alt=html.escape(caption.split('. ')[0].rstrip('.'),quote=True)
  return f'<figure><a href="{src}" aria-label="Larger view. {alt}"><img src="{src}" alt="{alt}"></a><figcaption>{html.escape(caption)}</figcaption></figure>'
 body=re.sub(r'{{([^|{}]+)\|([^}]+)}}',figure,body)
 assert '{{' not in body
 (g/'Guide.html').write_text(body)
 shutil.copyfile(D/'field.css',g/'Field.css')
 for f in ('README.txt','ART-LICENCE.txt'):shutil.copyfile(D/f,K/f)
 notice=(W/'webdev/node_modules/three/LICENSE').read_text()
 license_text=notice[notice.index('Permission is hereby'):]
 (K/'SOFTWARE-LICENCE.txt').write_text("""BOARDWALK | WORKSHOP SOFTWARE
Pajama Miniatures • 1.0.0

The following MIT grant covers the workshop application code, HTML and styles.
The models, vector artwork, documentation illustrations, renders and embedded
copies of the art data remain under ART-LICENCE.txt. See Guide/FONT-LICENCES.txt
for the Nunito and JetBrains Mono font licences.

MIT License
Copyright (c) 2026 Pajama Miniatures

"""+license_text.strip()+'\n\nThree.js and its bundled add-ons\n\n'+notice)
 files=[q.relative_to(K).as_posix() for q in K.rglob('*') if q.is_file() and q.name!='Files.txt' and not q.name.startswith('.')]
 (K/'Files.txt').write_text('\n'.join(sorted(files+['Files.txt']))+'\n')
 print(len(files)+1,'buyer files',len(list(g.glob('Plates/*.webp'))),'guide illustrations')
if __name__=='__main__':main()
