from form import *
from html import escape
import shutil,re
listing=H/'Listing'
def inline(t):
 return re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',escape(t))
def page(brand,filename,ids,hidden):
 lines=(listing/filename).read_text().split('\n\n')
 title=escape(lines[0][2:]);summary=escape(lines[1])
 blocks=[]
 for text in lines[2:]:
  if text.startswith('## '):blocks.append('<h2>'+escape(text[3:])+'</h2>')
  elif text.startswith('- '):blocks.append('<ul>'+''.join('<li>'+inline(s[2:])+'</li>' for s in text.strip().splitlines())+'</ul>')
  elif text.strip():blocks.append('<p>'+inline(text.strip())+'</p>')
 files={int(f.name[:2]):f.name for f in M.iterdir() if f.name[:2].isdigit()}
 def show(fn):
  return '<video controls muted loop preload="metadata" poster="Media/'+files[4]+'" src="Media/'+fn+'"></video>' if fn.endswith('mp4') else '<img src="Media/'+fn+'" alt="'+escape(fn[3:].split('.')[0].replace('-',' '))+'">'
 return '<article '+('hidden' if hidden else '')+'><div class="gallery"><div class="lead">'+show(files[ids[0]])+'</div><div class="gallery-nav">'+''.join('<button aria-pressed="'+('true' if k==0 else 'false')+'" title="'+files[i]+'" data-file="'+files[i]+'">'+(show(files[i]) if i!=19 else '<span>▶ 4 s</span>')+'</button>' for k,i in enumerate(ids))+'</div><p class="selected">'+files[ids[0]]+'</p><div class="guide"><b>Delivery file</b><p>Tidemarch-v1.0.0.zip</p><code>'+json.loads((W/'archive-report.json').read_text())['sha256']+'</code></div></div><section><div class="meta"><small>'+brand+' · English draft</small><a href="'+filename+'" download>Save copy</a></div><h1>'+title+'</h1><p class="summary">'+summary+'</p>'+''.join(blocks)+'</section></article>'
def make():
 css=(K/'Guide/Pajama.css').read_text()
 src=(D/'release/template.html').read_text().replace('<!-- STYLE -->',css)
 src=src.replace('<!-- DRAFT -->',page('itch.io','Itch-EN.md',[1,20,4,11,14,15,5],False)+page('Gumroad','Gumroad-EN.md',[2,19,12,14,6,11,15,3],True))
 (listing/'Shop-preview.html').write_text(src)
 shutil.copy2(K/'Guide/FONT-LICENCES.txt',listing/'FONT-LICENCES.txt')
if __name__=='__main__':make()
