from pathlib import Path
import re
def patch(path,change):
 f=Path(path);s=f.read_text()
 for a,b in change:
  assert a in s,a
  s=s.replace(a,b)
 f.write_text(s)
f=Path('boardwalk.css')
s=f.read_text()
s=re.sub(r':root\{[^\n]*\}\n','',s)
f.write_text(s)
patch(f,[
 ('var(--surface)','var(--bg-100)'),('var(--paper)','var(--bg-card)'),('var(--mid)','var(--text-secondary)'),('var(--muted)','var(--text-secondary)'),('var(--line)','var(--border-200)'),('var(--verm)','var(--accent)'),('var(--teal)','var(--accent)'),('var(--sand)','var(--brand-lime)'),
 ('15px/1.42 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif','550 15px/1.42 var(--font-sans)'),
 ('#d66538','var(--accent)'),('bold italic 34px Georgia,serif','1000 32px var(--font-display)'),('font:italic 16px Georgia,serif','font:850 16px var(--font-display)'),('ui-monospace,monospace','var(--font-mono)'),('italic bold ','950 '),('bold italic ','950 '),('Georgia,serif','var(--font-display)'),
 ('#c5bca6','var(--border-300)'),('#ba8a39','var(--ink)'),('#914226','var(--ink)'),('#ede5d3','var(--accent-muted)'),('#f5eddd','var(--bg-hover)'),('#34200027','var(--border-200)'),
 ('background:#eee7d7 radial-gradient(ellipse at 47% 45%,#faf5e9 8%,#e7dfca 100%)','background:var(--bg-100) var(--work-grid);background-size:32px 32px'),
 ('#2a261818','var(--border-100)'),('#b8ae96','var(--border-300)'),('#fcf8ecba','var(--bg-card)'),('#2d4448','var(--ink)'),('#c6bca8','var(--border-300)'),('600 13px/1.1 -apple-system,sans-serif','800 13px/1.1 var(--font-sans)'),
 ('color:white','color:var(--bg-card)'),('#aaa595','var(--border-300)'),('--colour:#ccc','--colour:var(--bg-300)'),
 ('#download{width:100%;min-height:48px;background:var(--accent);color:var(--bg-card);border-radius:7px;font-weight:670;gap:12px;font-size:16px}', '#download{width:100%;min-height:48px;background:var(--brand-lime);color:var(--ink);border:2px solid var(--ink);box-shadow:2px 3px var(--ink);border-radius:9px;font-weight:950;gap:12px;font-size:16px}'),
 ('#download:hover{background:#942f1a}', '#download:hover{background:var(--ink);color:var(--brand-lime)}#download:active{box-shadow:none;transform:translate(1px,2px)}'),
 ('#ede6d5','var(--bg-100)'),('#57340d42','var(--border-200)'),('linear-gradient(95deg,#f3ecd9,#fbf6ea,#f1ead7)','var(--bg-100)'),('#d6cbb455','var(--border-100)'),('#cfc3a9','var(--border-300)'),('#d7cebb95','var(--border-100)'),('#38240d38','var(--border-200)'),('#38240d68','var(--border-300)'),
 ('justify-content:space-between;border-bottom:1px solid var(--ink);padding:0 3vw','justify-content:space-between;border-bottom:2px solid var(--ink);padding:0 3vw'),
 ('gap:29px;align-self:stretch;font-size:14px;font-weight:620','gap:6px;align-self:center;font-size:14px;font-weight:860'),
 ('height:100%;display:flex;align-items:center;text-decoration:none;border-top:3px solid transparent;border-bottom:3px solid transparent;white-space:nowrap','height:auto;display:flex;align-items:center;text-decoration:none;white-space:nowrap;padding:8px 14px;border-radius:9px'),
 ('border-bottom-color:currentColor','background:var(--accent-muted)'),
 ('font-weight:690','font-weight:850'),
 ('font-weight:640','font-weight:800'),
 ('font-weight:720','font-weight:850'),
 ('background:var(--bg-card);border-radius:10px;padding:5px','background:var(--bg-card);border:1.5px solid var(--ink);border-radius:10px;padding:4px'),
 ('border:1px solid var(--border-300);border-radius:50%;line-height:1','border:1.5px solid var(--ink);border-radius:50%;line-height:1;background:var(--bg-card)'),
 ('#pin{border-radius:50%;width:45px;height:45px}', '#pin{border-radius:50%;width:45px;height:45px;border:1.5px solid var(--ink)}'),
 ('color:var(--accent);font-size:11px','color:var(--accent);font:750 11px var(--font-mono)'),
 ('height:100%;object-fit:contain;cursor:grab','height:100%;object-fit:contain;cursor:grab'),
 ('display:grid;grid-template-columns:1fr 1fr;column-gap:16px','display:grid;grid-template-columns:1fr 1fr;column-gap:12px'),
 ('dd{font-weight:620;','dd{font-weight:810;'),
 ('#report{min-height:21px;font-size:12px;margin-top:6px','#report{min-height:21px;font-size:12px;margin-top:9px'),
 ('var(--bg-card);font-weight:620','var(--bg-card);font-weight:620') if 'var(--bg-card);font-weight:620' in f.read_text() else ('#choices{overflow-y:auto;','#choices{overflow-y:auto;')
])
patch('start.html',[
 ('<link rel="stylesheet" href="Guide/Boardwalk.css">','<link rel="stylesheet" href="Guide/Pajama.css">\n<link rel="stylesheet" href="Guide/Boardwalk.css">'),
 (re.search(r'<svg width="38".*?</svg>',Path('start.html').read_text()).group(0),'''<svg width="41" height="34" viewBox="0 0 46 38" aria-hidden="true" stroke="var(--ink)" stroke-width="2.4" stroke-linejoin="round"><path d="M3 11q3 1 9 1h23l7-4 2 4-8 6H9L2 15z" fill="var(--brand-purple)"/><path d="m13 18 1 6m16-6 2 6"/><circle cx="13" cy="25" r="5.7" fill="var(--brand-lime)"/><circle cx="33" cy="25" r="5.7" fill="var(--brand-lime)"/></svg>'''),
 ('<em>Edition 01</em>','<em>Vol. 01</em>')])
patch('bundle.cjs',[('for(const [src,name]',"""const theme=fs.existsSync('pajama-ui/bundle.cjs')?'./pajama-ui/bundle.cjs':'../pajama-ui/bundle.cjs';
require(theme).buildTokens(guide,path.join(W,'type'));
for(const [src,name]""")])
patch('preview.js',[('color:0x514130,opacity:.107','color:0x121212,opacity:.125')])

