"""Make a private, portable four-pose sheet using captured viewport images and the real cue sheet."""
from pathlib import Path
import csv,json,html,sys,base64,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import root,work,qa,digest,data
proof=data(qa/'Blocking.json')
kit=root/'Duets'
assert proof['passed'] and proof['actors']==100
for k,sha in proof['assets'].items():assert digest(kit/k)==sha
rows=list(csv.DictReader((kit/'Stories.csv').open(encoding='utf-8-sig')))
assert len(rows)==len(proof['scenes'])==50
def card(row,seq):
    n=int(row['scene'])
    assert seq['scene']==n and seq['reference']==digest(kit/row['glb'])
    lead,follow=sorted('ab',key=lambda k:int(row['mark_'+k]))
    start,end=[int(row['mark_'+k])for k in [lead,follow]]
    assert [i['t']for i in seq['frames']]==[start-18,start,end,end+18]and 0<end-start<32
    assert [i['mark']for i in seq['frames']]==['',lead.upper(),follow.upper(),'']
    a,b=[row['name_'+k]for k in [lead,follow]]
    lines=''
    for i,(tag,label)in enumerate(zip(seq['frames'],['Before',a,b,'After'])):
        path=work/'blocking'/tag['name']
        assert digest(path)==tag['sha256']
        img=base64.b64encode(path.read_bytes()).decode('ascii')
        accent=tag['mark'].lower() or 'neutral'
        lines+=f'<figure class="{accent}"><img loading="lazy" src="data:image/jpeg;base64,{img}" width="640" height="527" alt="{html.escape(row["title"])} at frame {tag["t"]}"><figcaption><strong>{html.escape(label)}</strong><span>f {tag["t"]:02}</span></figcaption></figure>'
    cast='  ·  '.join(f'{row["name_"+k]} / {row["role_"+k]}'for k in ('a','b'))
    term=' '.join(['%03d'%int(row['number_'+k])for k in ('a','b')]+[row['code']])
    return f'''<article id="pair-{n}" data-tags="{term}">
<div class="pair"><div><span class="index">{n:02}</span><h2>{html.escape(row['title'])}</h2><p class="roles">{html.escape(cast)}</p></div>
<div class="aside"><span>{end-start} frames · {(end-start)/24:.2f} s</span>
<a href="../{root.name}/Duets/START.html?scene={n}">Open the pair ↗</a></div></div>
<div class="poses">{lines}</div>
<div class="notes"><p>{html.escape(row['story'])}</p><code>{row['code']}</code></div></article>'''
screen='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>A beat apart · 50 miniature duets</title>
<style>
:root{--paper:#fcf7ed;--ink:#193d37;--copper:#91442a;--line:#cfcbba;--mute:#53665e}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font-family:"Avenir Next",system-ui,sans-serif;font-size:16px}
header,main,footer,.bar{max-width:1270px;margin:auto;padding:0 4%}header{padding-top:38px;padding-bottom:24px}
.strap,.pair,.aside,.notes,figcaption,.bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.65rem}
.strap,code,.index,figcaption span{font-weight:700;font-size:13px;letter-spacing:.075em;font-variant-numeric:tabular-nums}.strap{text-transform:uppercase;border-bottom:1px solid var(--line);padding-bottom:1rem}
.strap span,.index,.roles,.aside span,code{color:var(--copper)}
h1,h2{font-family:"Iowan Old Style",Georgia,serif;letter-spacing:-.025em;line-height:1;margin:0;font-weight:600}h1{font-size:clamp(44px,7vw,82px);margin:.42em 0 .25em}h2{display:inline;font-size:clamp(27px,3vw,36px)}
p{max-width:780px;line-height:1.55;margin:0}.intro{font-size:18px}.index{margin-right:1rem;vertical-align:top;line-height:1.6}
nav{position:sticky;top:0;z-index:1;background:#f2ecdf;border-block:1px solid var(--line)}
.bar{padding-block:12px}.bar label,.bar output,.aside{font-size:14px;font-weight:600}
input{font:inherit;border:1px solid #94a69e;border-radius:.25rem;padding:.55em .8em;color:var(--ink);background:#fffdf8;min-width:0;width:100%;flex:1;max-width:760px}
a{color:var(--ink);font-weight:650;text-underline-offset:.2em}
article{padding:36px 0 39px;border-bottom:1px solid var(--line);break-inside:avoid;scroll-margin:100px}
.roles{margin:.42em 0 .1em;font-size:15px}.aside{gap:1.5em}.poses{display:grid;gap:10px;grid-template-columns:repeat(4,1fr);margin:17px 0}
figure{margin:0;min-width:0;border-top:3px solid var(--line)}.a{border-color:var(--ink)}.b{border-color:var(--copper);color:var(--copper)}
img{width:100%;height:auto;display:block;background:#e4e3d8}figcaption{margin-top:.45rem;font-size:15px}figcaption span{color:var(--mute)}.neutral{color:var(--mute)}.notes p{max-width:865px}code{letter-spacing:.01em}
footer{padding-block:2rem 5rem;font-size:14px}footer p{margin-bottom:1em}
@media(max-width:760px){.poses{grid-template-columns:1fr 1fr}.bar input{flex-basis:100%;order:3}.pair>div:first-child{width:100%}.aside{gap:1rem}article{padding:28px 0}.intro{font-size:16px}.strap{font-size:11px}.index{margin-right:.55em}}
@media print{body{background:white}nav,.aside a,footer{display:none}header,main{padding:0}.poses{grid-template-columns:repeat(4,1fr)}article{padding:12px 0}.notes p,.roles,code{font-size:10pt}}
</style></head><body id="top"><header><div class="strap">Pajama Miniatures <span>Town at Work &nbsp; / &nbsp; Rehearsal notes</span>24 fps</div>
<h1>A beat apart</h1>
<p class="intro">Who moves first? Follow each pair through the lead-in, two cue poses and the release. The times between the two cues vary. Try the spoon and the slippers, then find the wheel that won’t fit.</p></header>
<nav><div class="bar"><label for="q">Find a scene</label><input id="q" type="search" placeholder="Name, role, title or cast number" autocomplete="off"><output for="q" id="count">50 of 50 pairs</output></div></nav><main>'''
end='''</main><footer><p>All 200 frames come from the local WebGL stage. Each pair uses a single camera. The outside frames show 18 frames before and after the two cues. A story may suggest something off camera. The clay figures have fixed expressions.</p><p>The code underneath each take opens the same arrangement in Duet director. Links to the interactive stage need the adjacent Studio folder.</p><a href="#top">Back to the first page ↑</a></footer>
<script>
const q=document.getElementById('q'),total=document.getElementById('count');
const fold=t=>t.normalize('NFKD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[’']/g,'');
const pairs=Array.from(document.querySelectorAll('article')).map(el=>[el,fold(['h2','.roles','.notes','.index'].map(k=>el.querySelector(k).textContent).join(' ')+' '+el.dataset.tags),fold(el.querySelector('h2').textContent)]);
q.oninput=()=>{let n=0;const raw=fold(q.value.trim()),keys=raw.split(/\\s+/),named=raw&&pairs.some(p=>p[2]===raw);for(const [el,name,label]of pairs){el.hidden=named?raw!==label:!keys.every(k=>name.includes(k));if(!el.hidden)n++}
total.textContent=n?n+' of 50 pairs':'No matches';scrollTo(0,0)};
</script></body></html>'''
out=qa/'A-beat-apart.html'
out.write_text(screen+''.join(card(row,seq)for row,seq in zip(rows,proof['scenes'],strict=True))+end)
print(out.name,out.stat().st_size,digest(out))

