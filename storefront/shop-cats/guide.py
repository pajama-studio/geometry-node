"""Buyer documentation, searchable offline catalogue and matching plain CSV indexes."""
from cats import *
from html import escape as esc
from csv import writer
import shutil
from PIL import Image
links=json.loads((D/'links.json').read_text())
def meta(i):return json.loads((W/'meta'/('%03d.json'%i)).read_text())
CAST=[meta(i)for i in range(1,101)]
PROPS=json.loads((W/'props.json').read_text())
FILES=['Blender','GLB','FBX']
SUFFIX=['blend','glb','fbx']
MOVES=[
 (132,'Single','Two paw pushes. A quick look to see if you noticed. Export with the mug to move it too.'),
 (96,'Loop','A little shift of weight, a blink, then a glance past the window.'),
 (24,'Loop','One in-place stride. Add forward travel with the table below.'),
 (24,'Transition','Begin at the walk loop boundary and come to a stand.'),
 (42,'Transition','Lower the hips, bring the front feet in and settle.'),
 (84,'Loop','A seated pause with a head tilt and a flick of the ears.'),
 (36,'Transition','Get up from the seated rest and return to standing.'),
 (68,'Single','Alternate front paws against a cushion.'),
 (72,'Single','An ear turns first. The head follows the sound.'),
 (84,'Single','Stretch the front legs and lift the hindquarters.'),
 (88,'Single','Dip the nose, investigate and pull back.'),
 (80,'Single','Catch a moving scrap with alternating paw swipes. The target is yours to add.')]
STORIES=[('Double-Take','Double take','001','Pip nudges the mug, checks the room and gives it a second push. Both the cat and mug are keyed.',133),
 ('If-It-Fits','If it fits','007','Biscuit chooses a low fruit carton. The perfectly good bed stays empty. The sit flows into a seated idle.',127),
 ('Side-A','Side A','012','Domino pricks up an ear beside a record that really turns. The disc has its own animation channel.',73),
 ('Make-Biscuits','Make biscuits','043','Latte kneads the centre of a corduroy bed with alternating paws. The cushion stays still.',69),
 ('Special-Delivery','Special delivery','024','Smoke leans over an open parcel to investigate a felt mouse. Keep the four flaps when you re-stage the take.',89)]
def savecsv(folder,name,header,rows):
 folder.mkdir(parents=True,exist_ok=True)
 with (folder/(name+'.csv')).open('w',encoding='utf8',newline='')as f:
    fp=writer(f);fp.writerow(header);fp.writerows(rows)
def travel(c):
 for action in ['Counter walk','Arrive']:
    for i in range(25):
        t=i/24
        d=c['length']*(.18*t if action=='Counter walk' else .0571*S(0,.63,t))
        yield [c['id'],c['name'],action,i+1,round(t,8),round(-d,8),round(d,8)]
def docs(root,cats,props):
 d=root/'Guide'
 shutil.copyfile(D/'guide.css',d/'Guide.css')
 savecsv(d,'Characters',['ID','Name','Shop','Coat','Build','Tag','Bones','Triangles','Walk metres per cycle','Stop metres','Blender','GLB','FBX'],
    ([c[k]for k in ['id','name','shop','coat','build','tag','joints','tris']]+[round(.18*c['length'],8),round(.0571*c['length'],8)]+list(c['files'].values()) for c in cats))
 savecsv(d,'Actions',['Name','Native start','Native end','Duration seconds','FPS','Use','Performance'],
    ([n,1,q+1,round(q/24,6),24,ty,how]for n,(q,ty,how)in zip(FRAMESETS,MOVES)))
 savecsv(d,'Forward-travel',['ID','Name','Action','Blender frame','Time seconds','Local Y offset metres in Blender','Forward metres from clip start'],
    (row for c in cats for row in travel(c)))
 savecsv(d,'Props',['Prop','Group','GLB','Triangles','X width mm','Y depth mm','Z height mm','Min X mm','Min Y mm','Min Z mm','Max X mm','Max Y mm','Max Z mm'],
    ([p['title'],p['group'],p['file'],p['triangles']]+[round(hi-lo,3)for lo,hi in zip(p['minMM'],p['maxMM'])]+p['minMM']+p['maxMM'] for p in props))
def a(path,text,cls='',external=False):
 return '<a'+((' class="'+cls+'"')if cls else '')+' href="'+path+'"'+(' target="_blank" rel="noopener noreferrer"' if external else '')+'>'+text+'</a>'
def still(key,alt,caption='',eager=False):
 file='Guide/'+key+'.webp'
 with Image.open((K/file)if (K/file).exists() else (F/file))as im:w,h=im.size
 return '<figure>'+a(file,'<img width="'+str(w)+'" height="'+str(h)+'" src="'+file+'" alt="'+esc(alt,quote=True)+'"'+(''if eager else ' loading="lazy"')+'>')+('<figcaption>'+caption+'</figcaption>'if caption else '')+'</figure>'
def h(n,title,cta=''):
 return '<div class="cap">'+str(n).zfill(2)+' / Shop Cats</div><div class="head"><h2>'+title+'<span>.</span></h2>'+cta+'</div>'
def card(c):
 files=''.join(a(c['files'][k],key)for k,key in zip(SUFFIX,FILES))
 return f"""<article data-key="{c['id']} {c['name']} {c['shop']} {c['coat']} {c['build']} {c['tag']}" data-coat="{c['coat']}" data-build="{c['build']}"><a class="pic" href="Studio.html?cat={c['id']}" aria-label="Edit {c['name']}"><img loading="lazy" src="Studio/Faces/{c['id']}.webp" alt="{c['name']}, {c['coat']}"><div class="row"><strong>{c['name']}</strong><span class="num">{c['id']}</span></div><span class="sub">{c['coat']} · {c['build']}</span></a><div class="minor">{files}</div></article>"""
def listing():
 def options(key):
    return ''.join('<option>'+v+'</option>'for v in sorted({c[key]for c in CAST}))
 return """<p class="lead">Choose a portrait to open that cat in the studio. The three links under each portrait go straight to its original files.</p>
 <form class="filters" id="find"><input type="search" id="search" aria-label="Search the cast" placeholder="Name, shop, number or tag">
 <select id="coat" aria-label="Filter coats"><option value="">All coats</option>"""+options('coat')+"""</select>
 <select id="build" aria-label="Filter builds"><option value="">All builds</option>"""+options('build')+"""</select>
 <button type="reset">Clear</button><span class="count" role="status" id="count">100 cats</span></form>
 <div class="cast">"""+''.join(card(c)for c in CAST)+"""</div>
 <script>
 const sel=id=>document.getElementById(id),cards=Array.from(document.querySelectorAll('article[data-key]'))
 function update(){
   const q=sel('search').value.toLowerCase().trim().split(/\s+/),a=sel('coat').value,b=sel('build').value
   let seen=0
   for(const c of cards){
     c.hidden=!!(a&&c.dataset.coat!==a||b&&c.dataset.build!==b||!q.every(t=>c.dataset.key.toLowerCase().includes(t)))
     if(!c.hidden)seen++
   }
   sel('count').textContent=seen+' cat'+(seen===1?'':'s')
   if(!seen){const p=document.createElement('p');p.id='nothing';p.textContent='No matches. Clear the filters or try a short name.';if(!sel('nothing'))sel('find').after(p)}
   else sel('nothing')?.remove()
 }
 sel('find').addEventListener('input',update)
 sel('find').addEventListener('reset',()=>requestAnimationFrame(update))
 sel('find').addEventListener('submit',ev=>{ev.preventDefault();update()})
 update()
 </script>"""
def story(f,label,code,body,frames):
 return f"""<div class="shot">{still(f,body)}<div class="cap" style="margin:17px 0 9px">TAKE / {frames} frames</div><h3>{label}</h3><p>{body}</p>
 <div class="minor file">{a('Scenes/'+f+'.blend','Open Blender file')}{a('Scenes/'+f+'.glb','Scene GLB')}{a('Studio.html?cat='+code,'Edit the cat')}</div></div>"""
def page(root,free=False):
 cats=CAST[:1]if free else CAST;props=PROPS[:1]if free else PROPS
 docs(root,cats,props)
 name='Pip'if free else 'Shop Cats'
 edition='Free edition'if free else 'Complete edition'
 steps=[('start','First steps'),('edit','Studio'),('actions','Actions'),('rig','Rig & formats')]+([]if free else [('scenes','Scenes & props'),('cats','All 100 cats')])+[('files','Files & licence')]
 copy=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} · Illustrated guide | Pajama Miniatures</title><link rel="icon" href="Studio/mark.svg">
<link rel="stylesheet" href="Studio/Pajama.css"><link rel="stylesheet" href="Guide/Guide.css"></head>
<body id="top" class="{'free'if free else 'full'}">
<header><nav><a class="brand" href="#top"><img src="Studio/mark.svg" width="49" height="49" alt=""><span><strong>Shop Cats<span>.</span></strong><small>Pajama Miniatures</small></span></a>
<div class="links">{''.join(a('#'+k,v)for k,v in steps if k in ['cats','actions','scenes','files'])}
{a('Studio.html','Open studio ↗','go')}</div></nav></header>
<main><div class="hero"><div class="text"><div class="cap">{edition} &nbsp; / &nbsp; 1.0.0</div>
<h1>{'Meet Pip'if free else 'Shop Cats'}<span>.</span></h1>"""
 if free:copy+='<p>A small tabby with a very deliberate paw. Try the mug trick, change the markings and take home a rigged cat with twelve actions.</p>'
 else:copy+='<p>100 rigged cats, 12 actions per cat and five little stories. Open the bakery to see what Pip does when the counter is unattended.</p>'
 copy+='<div class="links">'+a('Studio.html','Try the studio ↗','go')+a('Blender/001-Pip.blend' if free else 'Scenes/Double-Take.blend','Open Pip in Blender' if free else 'Open the bakery in Blender')+'</div></div>'
 copy+=still('Pip'if free else 'Cast','Pip beside the mug'if free else 'Domino, Pip and Bean arranged for a group portrait',eager=True)
 copy+='</div><div class="strip">'+''.join(a('#'+k,v)for k,v in steps)+'</div>'
 copy+='<section id="start">'+h(1,'Start with a small accident')
 opening='Open <a href="Studio.html">Studio.html</a> and choose <strong>Double take</strong>. The mug moves in the preview. Pick <strong>Cat + mug · Double take</strong> to keep it in your export.'if free else 'Open <a href="Scenes/Double-Take.blend">Scenes/Double-Take.blend</a> in Blender. Switch to camera view with Numpad 0. Press Space to play frames 1–133. Use F12 to render a still.'
 copy+='<div class="spread">'+still('Paw' if free else 'Double-Take','Pip during the mug take','Pip’s first push ends at frame 38. The second ends at 95.')+f"""<ol class="steps">
 <li><strong>Extract everything.</strong> Open this guide from the unzipped folder. Keep <strong>Studio.html</strong> beside its <strong>Studio</strong> folder.</li>
 <li>{opening}</li><li><strong>Pick another take.</strong> Use <a href="Studio.html">the studio</a>, choose <strong>See all</strong> and try <strong>Morning bow</strong>. Drag the timeline to stop on the stretch.</li>
 <li><strong>Take the cat alone.</strong> For all 12 actions, export <strong>Cat only</strong> or use <a href="GLB/001-Pip.glb">001-Pip.glb</a> directly.</li></ol></div>"""
 copy+='<div class="summary"><strong>Opening a file from this guide</strong> &nbsp; Your browser may offer to download it. The original is already in the extracted folder. In Blender, open .blend files with File → Open. Import .glb or .fbx through File → Import.</div></section>'
 copy+='<section id="edit">'+h(2,'Make it yours',a('Studio.html','Open the offline studio ↗'))
 copy+='<p class="lead">Drag to orbit, scroll or pinch to zoom. Use the target icon to frame the cat again. The camera icon saves a transparent PNG of the current pose.</p>'
 if not free:
    copy+='<div class="split">'+still('Studio-Colour','Bean in the offline colour editor','Choose a palette or tune seven colours individually.')+still('Studio-Shape','Button in the shape panel','Each cat keeps its own settings while this tab is open.')+'</div>'
 copy+="""<div class="cols"><div><h3>Colour & shape</h3>
 <p>Choose a palette or click any colour chip. The original markings stay in place. A solid coat has fewer visible accents than a calico. Shuffle tries another palette.</p>
 <p>Face width ranges from −8% to +8%, ear height ±16%, tail volume and whisker length ±17%. These are edit strengths. Tail shaping tapers near tight bends and the base.</p></div>
 <div><h3>Play & compare</h3><p>Use the arrow buttons or swipe the action strip. Space plays and pauses when the stage has focus. The speed control changes preview speed only. Repeated previews of single takes restart from the beginning.</p>
 <p>Try Undo and Redo or Ctrl/Cmd + Z and Shift + Ctrl/Cmd + Z. Reset restores the original cat. Edits last until you reload or close this tab.</p></div>
 <div><h3>Save your version</h3><p><strong>Cat only</strong> exports a textured, animated GLB with 12 actions. <strong>Cat + mug</strong> exports the edited cat and the matched moving cup in a single 5.5-second action. Choosing another move switches back to Cat only.</p>
 <p>Export before leaving. The studio edits the included cats and saves GLB or PNG. It does not reopen exported files or rewrite your Blender and FBX originals.</p></div></div>"""
 copy+='<div class="spread">'+still('Comparison','Original Pip next to an edited blue-grey export at the same animation frame','Both models reopened in Blender at the same angle and frame. '+a('Guide/Exported.webp','Enlarge the edited take ↗'))+'<div><h3>Try a second Pip</h3><p>Choose Blue smoke. Under Shape, set Face width to +8%, Ear height to −16% and the other two controls to +17%. Export Cat + mug and import the GLB into an empty scene at 24 fps. Scrub to 2.33 seconds for the glance.</p><p>Use the original files for a clean start. No connection or subscription is needed for the offline studio.</p></div></div></section>'
 copy+='<section id="actions">'+h(3,'Direct a performance',a('Guide/Actions.csv','Action index · CSV'))
 copy+='<p class="lead">All actions use 24 fps. Native frame 1 is time zero. The last frame of a loop matches the first. When repeating a loop as individual keys, keep only one copy of that boundary.</p>'
 copy+='<div class="big">'+still('Pip-in-motion','Pip poses from all twelve action tracks')+'</div>'
 copy+='<div class="scroll"><table class="frames"><thead><tr><th>Action</th><th>Blender</th><th>Seconds</th><th>Playback</th><th>Cue</th></tr></thead><tbody>'
 for name,(q,ty,note) in zip(FRAMESETS,MOVES):
    copy+=f'<tr><td>{name}</td><td>1–{q+1}</td><td>{q/24:.2f}</td><td>{ty}</td><td>{note}</td></tr>'
 copy+='</tbody></table></div>'
 copy+="""<div class="split"><div><h3>Build a short sequence</h3><p>Repeat Counter walk, end on the loop boundary, then play Arrive → Take a seat → Sitting. Hold the seated loop for as long as you like. Back to work returns the cat to standing. Try Window watch next.</p><p>The studio previews individual actions. Assemble sequences in your animation software. In Blender, use the NLA editor and line up the matching end and start frames of consecutive actions.</p></div>
 <div><h3>Give a walk real travel</h3><p>Counter walk runs in place. Parent the whole import to an empty at the origin and move that empty forward over the 24 frame intervals. For Pip, use 0.180 m over one second. Move a further 0.0571 m over the braking step, then hold.</p><p><a href="Guide/Forward-travel.csv">Forward-travel.csv</a> gives the exact per-frame offsets for Counter walk and Arrive. Start each clip at the preceding end position. The negative Y column is in native Blender space. In another application use the positive distance on its forward axis.</p></div></div></section>"""
 copy+='<section id="rig">'+h(4,'Work with the rig')
 copy+="""<div class="cols"><div><h3>Blender files</h3><p>Open <a href="Blender/001-Pip.blend">Blender/001-Pip.blend</a>. The cat file starts on Window watch. Select the armature by the cat’s name in the Outliner. In the Dope Sheet, switch to Action Editor. Choose an action and set the timeline end from the table.</p>
 <p>The light and camera collection is called Portrait studio. Hide it or append only the numbered cat collection to another file. To keep every unused action when appending, also append the desired Actions from that cat’s file.</p></div>
 <div><h3>Skeleton & mesh</h3><p>The feline deform rig has 46 bones. The eight tail segments, ears, blinks, collar tag and limb helpers have keyed motion. Weights use up to four influences. Torso and legs are one continuous skin. Face parts and accessories are separate attached surfaces.</p>
 <p>This is a baked character rig. There is no IK control panel, lip sync, humanoid mapping, physics or automatic path following. Duplicate an action before changing keys. Keep volume helpers with their limb.</p></div>
 <div><h3>Scale & materials</h3><p>Native files use metres, Z up and −Y forward. The rig origin lies on the floor under the body. Keep the import together when translating or scaling it. GLB uses Y up. Set the destination timeline to 24 fps before importing.</p>
 <p>Each cat has a packed 1024 × 1024 colour atlas and material highlights. Use Material Preview or Rendered mode to see the colours. Props use vertex colours. A viewer that ignores colour attributes can show plain white props.</p></div></div>"""
 copy+='<div class="summary"><strong>Transfers</strong> &nbsp; GLB embeds the colour image, skin and named actions. FBX includes a packed image and baked takes. Some importers prefix names or extract the image beside the file. The transfer files omit Blender cameras, scene lighting and photographic backgrounds. Check your importer’s axes, clip names, units and colour management.</div>'
 copy+='<details><summary>Why did only one action appear on the timeline?</summary>One action plays at a time in Blender. Select the rig and open the action picker. Use a cat file in Blender, GLB or FBX for all 12 actions. A complete story scene or a studio mug export carries its one staged performance.</details>'
 copy+='<details><summary>What software was used for the checks?</summary>The native files and transfers were opened in Blender 5.0.1. Earlier Blender versions and third-party engines have not been certified. The offline editor needs JavaScript, WebGL 2 and a modern browser with local scripts and decompression enabled. If the browser restricts local scripts, use the supplied model files directly.</details></section>'

 if not free:
    copy+='<section id="scenes">'+h(5,'Five small stories',a('Props/Shop-Fittings.blend','Open the prop library ↗'))
    copy+='<p class="lead">Each story is a compact shop detail with a camera, lighting and one staged take in Blender, plus a matching GLB. They are tabletop vignettes. The wider shop and street are yours to build.</p>'
    copy+='<div class="split">'+''.join(story(*q) for q in STORIES)+'</div>'
    copy+='<div class="spread">'+still('Fittings','The complete library of 32 individual props')+'<div><h3>Move a scene to your own counter</h3><p>In the bakery, the counter top and all four paw soles start at world Z = 0. The underside of the counter is 0.88 m below it. Move the entire scene up by 0.88 m to set its base on a floor. To use just the cat and moving cup, export the pair from the studio.</p><p>Open <a href="Props/Shop-Fittings.blend">Shop-Fittings.blend</a> for 32 marked object assets. In another Blender file, use File → Append, select Shop-Fittings.blend → Object and choose a prop. Place the new object at your desired surface. Each prop also has a separate GLB with its support level at zero.</p><p>See <a href="Guide/Props.csv">Props.csv</a> for filenames and bounding measurements in millimetres. Reuse the stand, cup, open book and other pieces at their original scale. If you change a story prop, preview the full action to check clearances.</p></div></div></section>'
    copy+='<section id="cats">'+h(6,'Choose a cat',a('Guide/Characters.csv','Character index · CSV'))+listing()+'</section>'
 copy+='<section id="files">'+h(5 if free else 7,'Files & licence')
 if not free:
    copy+='<p class="lead">Ten coat families meet ten builds, with individual colours, markings and proportions. All 100 characters use the same 12 action designs, fitted to their rigs. Pip is part of the 100.</p>'
 else:
    copy+='<p class="lead">Your edition includes Pip, the tea mug and the Pip studio. The full edition adds 99 other cats, 31 more props and five animated scenes.</p>'
 copy+='<div class="scroll"><table class="files"><thead><tr><th>Location</th><th>Count</th><th>What you get</th></tr></thead><tbody>'
 for name,qt,detail in [
   ('Blender',len(cats),'Cat originals with 12 actions, an embedded atlas, lights and a portrait camera.'),
   ('GLB',len(cats),'One rigged, textured .glb per cat with all 12 actions.'),
   ('FBX',len(cats),'One .fbx per cat with baked takes and an embedded colour image.'),
   ('Props/GLB',len(props),'Standalone prop files. Each is an individual GLB.'),
   ('Props',0 if free else 1,'Blender object library with 32 marked prop assets and previews.'),
   ('Scenes',0 if free else 10,'Five staged .blend files and five corresponding .glb files.'),
   ('Studio.html',1,'Browser editor. Its adjacent Studio folder contains the local interface, previews and data.'),
   ('Guide',4,'Four CSV tables for characters, actions, travel and props. This folder also holds the illustrations and style sheet.')]:
    if not qt:continue
    copy+=f'<tr><td>{name}</td><td>{qt}</td><td>{detail}</td></tr>'
 copy+='</tbody></table></div><div class="minor">'+''.join(a('Guide/'+key+'.csv',key.replace('-',' ')+' CSV')for key in ['Characters','Actions','Forward-travel','Props'])+a('SHA256SUMS.txt','File checksums')+'</div>'
 if free:
    copy+='<div class="summary"><strong>Original files</strong><div class="minor">'+''.join(a(cats[0]['files'][k],'Pip · '+lab)for k,lab in zip(SUFFIX,FILES))+a(PROPS[0]['file'],'Mug · GLB')+'</div></div>'
 copy+='<div class="split"><div><h3>Make a finished project</h3><p>Use the included artwork in personal and commercial finished projects. Edit it for a game, film, illustration or other finished work. Credit is optional. Do not sell or share the source models, textures, animations, edited variants or the studio as reusable files.</p></div>'
 copy+='<div><h3>Read the terms</h3><p>'+a('ART-LICENCE.txt','Art licence')+' · '+a('SOFTWARE-LICENCE.txt','Studio licence')+' · '+a('Studio/FONT-LICENCES.txt','Font licences')+'</p><p>Keep the artwork and software terms with your working files. If your marketplace requires its standard licence, that licence applies as required.</p></div></div>'
 if free:
    copy+='<div class="summary"><h3>Want all 100?</h3><p>Choose either store for Shop Cats. Both offer the same US$5 package before local tax.</p><div class="minor">'+a(links['itch'],'Shop Cats on itch.io ↗',external=True)+a(links['gum'],'Shop Cats on Gumroad ↗',external=True)+'</div></div>'
 copy+='</section></main><footer><div class="license"><strong>© Pajama Miniatures · Shop Cats 1.0.0</strong><div class="links">'+a('#top','Back to top ↑')+a('Studio.html','Open studio ↗','go')+'</div></div></footer></body></html>'
 (root/'START.html').write_text(copy,encoding='utf8')
def stage():
 for path in [*CAST[0]['files'].values(),PROPS[0]['file']]:
    dest=F/path;dest.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(K/path,dest)
 page(F,True);page(K)
if __name__=='__main__':stage()
