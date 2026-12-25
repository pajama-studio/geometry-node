"""Export the local motion viewer. The press kit includes real renders only."""
from pathlib import Path
import os,json,hashlib,zipfile,re
from html.parser import HTMLParser
a=Path(os.environ['D'])/'repair'
r=Path(os.environ['TV'])/'Review'
d=r/'In-Motion'
v=Path(os.environ['TW'])/'Readback/Town-at-Work'
roles=json.loads((v/'Catalogue.json').read_text())['roles']
fields='number person job kit team hand moment note frame'.split()
public=[{k:p[k] for k in fields} for p in roles]
assert len(public)==100
assert all(1<=p['frame']<=96 for p in public)
template=(a/'motion_index.html').read_text()
assert template.count('__ROSTER__')==1
index=template.replace('__ROSTER__',json.dumps(public,ensure_ascii=True,separators=(',',':')).replace('</','<\\/'))
assert all(ord(c)<0x3400 or ord(c)>0x9fff for c in index)
d.mkdir(exist_ok=True)
(d/'Index.html').write_text(index)
if os.environ.get('PACK')=='1':
    pages=[d/'Index.html',r/'Town-at-Work-All-100.mp4']
    pages+=[d/'Clips'/('Shift-%02d.'%i+suffix)for i in range(1,21)for suffix in ('jpg','mp4')]
    pages+=[d/'Duets'/f for f in ('Duets.html','Duets.css','Cast.js','Assemble.js','Stage.js','Motion.js','Duets.js','Notes.txt','GPL-3.0-or-later.txt')]
    assert len(pages)==51 and all(p.is_file() and not p.is_symlink()for p in pages)
    assert not set(p.suffix for p in pages)-{'.html','.js','.css','.txt','.jpg','.mp4'}
    for page in pages:
        if page.suffix in ['.html','.js','.css','.txt']:
            assert not re.search(r'[\u3400-\u9fff]|/Users/|/private/var|@gmail\.com|\.codex/',page.read_text()),page
    doc=json.loads((r/'All-100-motion-checks.json').read_text())
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    assert doc['film']['sha256']==sha(pages[1])
    for n in range(20):assert doc['chapters'][n]['loop']['sha256']==sha(d/'Clips'/('Shift-%02d.mp4'%(n+1)))
    extract=Path(os.environ['TW'])/'reel'/'unpacked'
    name=r/'Town-at-Work-Motion-Preview.zip'
    root='Town-at-Work-Motion-Preview/'
    with zipfile.ZipFile(name,'w',zipfile.ZIP_STORED)as z:
        for file in pages:z.write(file,root+str(file.relative_to(r)))
        z.writestr(root+'OPEN-ME.txt',"""TOWN AT WORK  /  THE CAST IN MOTION                                   
Pajama Miniatures   +   Performance preview

Extract this folder. For the interactive cast, open In-Motion/Index.html in
an up-to-date desktop browser with local H.264 playback. All files work
offline. Leave the Clips folder next to the page. For the film alone, open
Town-at-Work-All-100.mp4. The runtime is 80 seconds, without sound.

Each scene plays the supplied 96-frame action in full. Choose a role in the
directory to watch one person, then select Show all five for the ensemble.
On the group stage, select a name to read the story. Select that name again
or use Solo view to watch a single performance. Space plays or pauses.
Arrow keys select neighbouring roles. The speed and frame controls are
useful for checking hand placement or following the weight shift.

Choose Try a duet to compare two characters, offset one take and test
alternative timings. Sixteen pairings offer story ideas. The film strips
work with no models. For 3D and export, use the original individual GLBs
from the Town at Work 1.0.0 Characters folder. See In-Motion/Duets/Notes.txt
for the controls. The browser never needs a server.

These previews were rendered from the 100 real character actions in the
Town at Work 1.0.0 release. This screening copy contains no 3D files,
walk cycles or add-on. All artwork and catalogue data are copyright
Pajama Miniatures. The program code is licensed under GPL-3.0-or-later.
Editable source is included alongside In-Motion/Duets/GPL-3.0-or-later.txt.
""")
    with zipfile.ZipFile(name)as z:
        assert len(z.namelist())==len(set(z.namelist()))==52 and z.testzip()is None
        assert all(z.read(root+str(file.relative_to(r)))==file.read_bytes()for file in pages)
        z.extractall(extract)
        assert all((extract/root/file.relative_to(r)).read_bytes()==file.read_bytes()for file in pages)
    (r/'Motion-Pack.json').write_text(json.dumps(dict(files=len(pages)+1,bytes=name.stat().st_size,sha256=sha(name),
        archive=name.name,crc='PASS',roles=len(public),model_files=0),indent=1))
    (r/'Motion-Preview.sha256').write_text(hashlib.sha256(name.read_bytes()).hexdigest()+'  '+name.name+'\n')
    print(name.name,name.stat().st_size)
print(d/'Index.html')
