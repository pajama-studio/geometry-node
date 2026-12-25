"""Build the seller-only preview and plaintext listing from reviewed English copy."""
from pathlib import Path
from html import escape
import json,os,csv,hashlib,re,struct
import sys
TP=Path(__file__).resolve().parent
O=Path(os.environ['O'])
V=O/'Verification'
L=O/'Listing'
M=L/'Media'
W=Path(os.environ['W'])
read=lambda filename:json.loads((V/filename).read_text())
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
def fill(src,**kw):
    s=src.read_text()
    for var,val in kw.items():s=s.replace('%%'+var+'%%',str(val))
    assert '%%' not in s,src
    return s
def image_size(f):
    b=f.read_bytes()
    if b[1:4]==b'PNG':return struct.unpack_from('>II',b,16)
    assert b[:2]==b'\xff\xd8'
    p=2
    while p<len(b):
        assert b[p]==255,p
        k=b[p+1]
        if k in range(192,196):
            h,w=struct.unpack_from('>HH',b,p+5)
            return (w,h)
        p+=2+int.from_bytes(b[p+2:p+4],'big')
    raise ValueError('No image dimensions for '+f.name)
def format_copy(inp):
    escaped=escape(inp)
    rendered=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',escaped)
    return re.sub(r'\*([^*]+)\*',r'<em>\1</em>',rendered)
def listing():
    raw=(TP/'Listing-EN.md').read_text().strip()
    title,*chunks=raw.split('\n\n')
    title=title.removeprefix('# ')
    body=[]
    for chunk in chunks:
        if chunk.startswith('## '):
            body.append('<h2>'+format_copy(chunk[3:])+'</h2>')
        elif chunk.startswith('- '):
            body.append('<ul>\n'+''.join('  <li>'+format_copy(r.removeprefix('- '))+'</li>\n' for r in chunk.splitlines())+'</ul>')
        else:body.append('<p>'+format_copy(chunk)+'</p>')
    text='\n'.join(body)
    (L/'Listing-EN.md').write_text(raw+'\n')
    (L/'Product-body.html').write_text(text+'\n')
    a=read('Archive.json')
    (L/'Seller-notes.md').write_text(fill(TP/'Seller-notes.md',BYTES=a['bytes'],MIB=a['MiB'],HASH=a['sha256']))
    return escape(title),text
def media():
    categories={
         'Covers':[1,2,3,23],
         'Bicycles':[5,7,8,21,24,28,30],
         'Buildings':[4,12,13,18,26,27,29],
         'Workshop':[14,15,16,19],
         'Streets':[9,10,11,17,25],
         'Inside the kit':[6,20,22]}
    categories['Tools and library']=categories.pop('Inside the kit')
    topics={v:k for k,vs in categories.items() for v in vs}
    assert len(topics)==30
    stills=read('Render-provenance.json');macros=read('Detail-provenance.json')
    files=sorted(x for x in M.iterdir() if x.suffix in ['.jpg','.png'])
    descriptions=(TP/'Gallery.tsv').read_text().strip().splitlines()
    assert len(descriptions)==len(files)==30
    cards={};rows=[];linkage={}
    for i,(f,line) in enumerate(zip(files,descriptions),1):
        num,title,alt,sources=line.split('\t')
        assert num==f'{i:02}' and f.name.startswith(num+'-')
        refs={}
        for source in sources.split():
            if source.startswith('UI/'):
                path=W/'checks'/(source[3:]+'.png')
                refs[source]=dict(source='Cycle-Studio.html' if source.endswith('Deck') else 'Plans.html',image_sha256=sha(path))
            elif source.startswith('I/'):
                path=W/'icons'/(source[2:]+'.png')
                assert source[2:] in read('Build.json')['library']
                refs[source]=dict(source='icons.py',image_sha256=sha(path))
            else:
                x=macros[source[2:]] if source.startswith('D/') else stills[source]
                refs[source]=dict(source=x['source'],input_sha256=x['source_sha256'],image_sha256=x['output_sha256'])
        w,h=image_size(f)
        if i in (1,2,3,23):assert (w,h)=={1:(1260,1000),2:(1470,1470),3:(2208,1242),23:(1920,1080)}[i]
        rows.append([num,'Media/'+f.name,topics[i],title,w,h,f.stat().st_size,sha(f),alt])
        linkage[f.name]=dict(sha256=sha(f),sources=refs)
        cards[i]=f'<button data-topic="{topics[i]}"><figure><img src="Media/{f.name}" loading="lazy" alt="{escape(alt)}"><figcaption><small>{num}</small>{escape(title)}</figcaption></figure></button>'
    with (L/'Media-index.csv').open('w',newline='') as stream:
        csv.writer(stream).writerows([['Order','Relative file','Group','Title','Width','Height','Bytes','SHA-256','Alt text']]+rows)
    (V/'Gallery-sources.json').write_text(json.dumps(linkage,indent=1)+'\n')
    selectors=''.join('<button aria-pressed="'+str(k=='All').lower()+'">'+k+'</button>' for k in ['All',*categories])
    order=[4,5,6,7,11,13,15,19,9,10,14,17,21,24,28,8,12,18,26,27,29,16,30,25,20,22,1,2,3,23]
    assert set(order)==set(cards)
    return selectors,'\n'.join(cards[i] for i in order)
def make():
    name,content=listing()
    groups,cards=media()
    svg='<svg'+(TP/'builder.html').read_text().split('<svg',1)[1].split('</svg>',1)[0]+'</svg>'
    nav='';clip=''
    if (L/'Preview'/'Wheelhouse-20s.mp4').is_file():
        nav='<a href="#film">Film</a>'
        clip='''<section id="film" class="film"><video aria-label="Wheelhouse model tour" preload="metadata" controls playsinline muted poster="Media/23-Wheelhouse-banner-1920x1080.jpg" src="Preview/Wheelhouse-20s.mp4"></video>
        <div><div class="eyebrow">Model tour &nbsp; / &nbsp; 20 s</div><h2>From a bike to a block</h2><p>Choose a load, change the enamel and download a GLB. Take the roof off the shop, then see how the neighbourhood fits together.</p><p style="margin-top:16px"><small>Silent preview · Static assets</small></p></div></section>'''
    review=fill(TP/'review.html',MARK=svg,TITLE=name,BODY=content,GROUPS=groups,PHOTOS=cards,TOUR=clip,TOUR_NAV=nav)
    (L/'Review.html').write_text(review)
    print('Listing and media checks complete.',len(cards),'characters of gallery markup')
if __name__=='__main__':make()

