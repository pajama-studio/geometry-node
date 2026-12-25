"""Stage the Studio-only two-person library from the two independently tested Blender projects."""
from pathlib import Path
from html import escape
import os,hashlib,json,math,sys,shutil,subprocess,csv,zipfile
from prepare import root,album,qa,work,data,digest,here
q=qa/'Stories'
original=album/'Duet-Examples'
dst=root/'Duets'
sw=work/'stories'
native=sw/'tests/Rehearsals.blend'
projects=['Duets.blend','Rehearsals.blend']
verification=data(q/'Exports.json')
rows=verification['cases']
cast=data(root/'Town-at-Work/Catalogue.json')['roles']
old=data(album/'Duet-checks/Native.json');new=data(q/'Native.json')
positions=old['scenes']+new['scenes']
assert digest(native)==new['sha256'] and len(rows)==len(positions)==50
assert rows[:16]==data(album/'Duet-checks/Exports.json')['cases'][:16]
assert sorted(row[k]for row in rows for k in ('left','right'))==list(range(1,101))
assert all(digest(sw/'tests'/r['name'])==r['sha256']for r in rows)
assert verification['summary']['shas']['Cast.js']==digest(sw/'interface/Duets/Cast.js')
def text(name):
    p=original/name
    assert digest(p)==data(qa/'Baseline.json')['Duets/'+name]
    return p.read_text()
def replace(s,before,after):
    assert s.count(before)==1,(before,s.count(before))
    return s.replace(before,after)
def geometry():
    shutil.copyfile(native,dst/projects[1])
    for r in rows[16:]:shutil.copyfile(sw/'tests'/r['name'],dst/r['name'])
    views={}
    for rec,c in zip(positions,rows,strict=True):
        assert rec['glb']==c['name']
        key='/'.join(str(x)for x in (c['left'],c['right'],c['angle'],c['stage']['mm']))
        x,y,z=rec['camera_target']
        views[key]=dict(yaw=math.radians(rec['yaw']),tilt=math.atan2(1.42,9),width=rec['size'][0],height=rec['size'][1],target=[x,z,-y])
    assert len(views)==50
    inline=json.dumps(views,separators=(',',':'))
    body=replace((here.parent/'duets/Stage.js').read_text(),'const namedViews={};','const namedViews='+inline+';')
    (dst/'Stage.js').write_text(body)
    shutil.copyfile(sw/'interface/Duets/Cast.js',dst/'Cast.js')
def stills():
    jobs=[]
    for i,rec in enumerate(positions[16:],17):
        key='Duet-%02d'%i
        src=sw/'previews'/(key+'.png')
        meta=data(src.with_suffix('.json'))
        assert meta['scene']==rec['scene'] and meta['source']==new['sha256'] and meta['sha256']==digest(src)
        jobs.append([str(src),str(dst/'Stills'/(key+'.jpg'))])
    js="""const sharp=require('sharp');(async()=>{
       for(const [file,out]of JSON.parse(process.argv[1])){
          const pic=sharp(file),data=await pic.metadata();
          if(data.width!==1280||data.height!==896)throw Error(file);
          await pic.jpeg({quality:94,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(out);
       }
    })().catch(e=>{console.error(e);process.exitCode=1})"""
    subprocess.run(['node','-e',js,json.dumps(jobs)],check=True)
def gallery():
    menu=data(qa/'Inputs.json')['presets']
    assert len(menu)==50
    headers='scene title name_a number_a role_a mark_a name_b number_b role_b mark_b delay_b_frames inward_degrees extra_cm root_mm code native_scene native_file glb still story'.split()
    fragments=[]
    with (dst/'Stories.csv').open('w',encoding='utf-8-sig',newline='')as file:
        writer=csv.writer(file);writer.writerow(headers)
        for i,(row,pose,item)in enumerate(zip(rows,positions,menu,strict=True),1):
            a,b=[cast[row[k]-1]for k in ('left','right')]
            folder=Path(os.environ['DW'])if i<=16 else sw
            k='Duet-%02d'%i
            img='Stills/'+k+'.jpg'
            record=data(folder/'previews'/(k+'.json'))
            assert record['scene']==pose['scene'] and (dst/img).is_file()
            assert record['source']==(old if i<=16 else new)['sha256']
            assert item[0]==row['title'] and item[2]==row['story']
            assert [int(v)for v in item[1].split('/')]==[row[key]for key in ('left','right','delay','angle','extra')]
            assert pose['scene'].startswith('%02d | '%i)
            assert digest(dst/row['name'])==row['sha256']
            project=projects[int(i>16)]
            writer.writerow([f'{i:02}',row['title'],a['person'],row['left'],a['job'],pose['actor_a_frame'],b['person'],row['right'],b['job'],pose['actor_b_frame'],
                row['delay'],row['angle'],row['extra'],row['stage']['mm'],item[1],pose['scene'],project,row['name'],img,row['story']])
            pic=escape(a['job']+' and '+b['job']);title=escape(row['title'])
            people=escape(a['person']+' & '+b['person'])
            fragments.append(f'''<article>
<button type="button" data-pair="{i-1}" title="Rehearse {title}"><img width="1280" height="896" id="shot-{i-1}" src="{img}" alt="{pic}">
<span class="tag">{i:02d} &nbsp; / &nbsp; {people}</span><strong>{title}</strong></button>
<p>{pic}</p><div class="links"><a href="{row['name']}" download>GLB ↓</a><a href="{img}">Still · {record['frame']}</a><a href="{project}" download>Blender ↓</a></div></article>''')
    page=text('START.html')
    start=page.index('<div id="scene-grid">')
    end=page.index('</section>',start)
    page=page[:start]+'''<div class="gallery-filter">
<label for="pairSearch">Find a duet</label>
<input id="pairSearch" type="search" placeholder="Try a name, a job or a prop" autocomplete="off" aria-controls="scene-grid">
<button type="button" id="clearSearch">Clear</button><output id="pairCount" aria-live="polite"></output>
</div><div id="scene-grid">'''+'\n'.join(fragments)+'</div>'+page[end:]
    for pair in [
        ('16 scenes &amp; files','50 scenes &amp; files'),
        ('Open the 16 scene setups ↓','Scenes 01–16 · Duets.blend ↓'),
        ('<p class="quick">Use the Scene menu to switch between 16 pairs with control rigs.', '<a href="Rehearsals.blend" download>Scenes 17–50 · Rehearsals.blend ↓</a>\n<a href="Stories.csv" download>All 50 timing codes · CSV ↓</a>\n<p class="quick">Use the Scene menu to switch between pairs. Each performer keeps a separate control rig.'),
        ('Sixteen ways to begin','Fifty ways to begin'),
        ('Select a picture to rehearse the scene. Each thumbnail is a still from the supplied Blender file. The GLBs below keep the original timing. Save from the 3D stage to keep your changes.', 'All 100 people have a partner. Pick a picture to play the duet. Each GLB contains a single pair. The Blender links open the matching collection of scenes. Use the scene number in the top bar. Save from the 3D stage to keep your own timing.'),
        ('The 16 native examples','The 50 native examples'),
        ('16 scene ideas &nbsp;','50 scene ideas &nbsp;')]:
        page=replace(page,*pair)
    (dst/'START.html').write_text(page)
    (dst/'Library.js').write_text(text('Library.js')+'\n'+(here/'gallery.js').read_text())
    (dst/'Supplement.css').write_text(text('Supplement.css')+'\n'+(here/'gallery.css').read_text())
    note=text('Notes.txt')
    for pair in [
        ('16 scenes ·','50 scenes ·'),('selector or the 16 pictures','selector or the 50 pictures'),
        ('Open Duets.blend in Blender 5.0.1. Use the scene selector at the top', 'Open Duets.blend for scenes 01–16 or Rehearsals.blend for scenes 17–50.\nBoth work in Blender 5.0.1. Use the scene selector at the top'),
        ('The native scenes cover the 32 people in the sixteen pairings. In a','There are 50 pairings. Each person appears exactly once. In a'),
        ('There are sixteen supplied self-contained GLB examples beside this file.','Each pairing has one GLB. Stories.csv lists all 50 codes and files.\nIts file paths start in this Duets folder.'),
        ('The 16 pairs','The 50 pairs')]:note=replace(note,*pair)
    (dst/'Notes.txt').write_text(note)
def confirm():
    allowed={'Duets/'+s for s in ['START.html','Notes.txt','Stage.js','Library.js','Supplement.css','Cast.js','SHA256SUMS.txt']}
    pending={'Duets/Rehearsals.blend','Duets/Stories.csv'}
    pending.update('Duets/'+r['name']for r in rows[16:])
    pending.update('Duets/Stills/Duet-%02d.jpg'%i for i in range(17,51))
    expected=data(qa/'Studio-layers.json')
    current={str(f.relative_to(root)):digest(f)for f in sorted(dst.rglob('*'))if f.is_file()and f.name not in ('.DS_Store','SHA256SUMS.txt')}
    entries=[v+'  '+k[6:]+'\n'for k,v in current.items()]
    (dst/'SHA256SUMS.txt').write_text(''.join(entries))
    current['Duets/SHA256SUMS.txt']=digest(dst/'SHA256SUMS.txt')
    assert len(current)==216 and set(current)-set(expected)==pending
    assert {k for k,v in current.items()if k in expected and expected[k]!=v}==allowed
    final=expected|current
    assert len(final)==602 and all(digest(root/k)==v for k,v in final.items())
    (qa/'Extended.json').write_text(json.dumps(final,indent=1))
    print('STAGE FILES',len(current),'added',len(pending),'revised',len(allowed),'combined',len(final),flush=True)
if __name__=='__main__':
    for token in sys.argv[1:]:
        for step in [geometry,stills,gallery,confirm] if token=='all'else [globals()[token]]:step()

