"""Editable English storefront copy for the two releases. No seller data in either download."""
from cats import *
from html import escape as esc
links=json.loads((D/'links.json').read_text());demo=links['trial'].rstrip('/')+'/'
target=OUT/'Listing'
price=5
title='Shop Cats – 100 Rigged 3D Cats & 12 Animations'
short='Try Pip for free. Get 100 animated cats, a coat editor, 32 props and five miniature scenes in Blender and GLB, plus FBX cats.'
top='<p><strong>Pip checks if anyone is watching. Then the mug moves again.</strong></p>'
tryit='<p><a href="'+demo+'"><strong>Play with Pip and download the free cat ↗</strong></a><br>Turn Pip around, try all 12 actions and export an animated GLB. You can use the free cat in finished commercial projects.</p>'
body="""<p>Give a bookshop a parcel inspector or put a cat in charge of a record player. Start with a finished scene or take a single character into your own project.</p>
<h3>Inside the US$5 download</h3>
<ul><li><strong>100 rigged cats</strong> with ten coat families and ten builds. Each has a 46-bone feline rig, its own markings, a collar tag and a packed colour texture.</li>
<li><strong>12 action designs fitted to every cat.</strong> Walk, brake, sit down, stay seated and stand up. You also get a window idle, a stretch, kneading, listening, parcel inspection, paw play and the double mug push.</li>
<li><strong>An offline editor.</strong> Search by name or coat, edit seven colours and adjust face width, ears, tail and whiskers. Save a transparent PNG, a GLB with all 12 actions or a single take with a matching animated mug.</li>
<li><strong>Five animated scenes and 32 separate props.</strong> Explore a bakery counter, a turntable, a suspicious parcel, a soft bed and a cat who chooses the carton instead.</li></ul>"""
tech="""<h3>Open the ZIP</h3>
<p>Extract the folder and start with <strong>START.html</strong>. The illustrated guide has a searchable catalogue, action timings and per-cat travel tables. The editor runs locally in a modern desktop browser with JavaScript and WebGL 2.</p>
<p><strong>106 Blender files, 137 GLBs and 100 FBXs.</strong> Each cat comes in all three formats. The five scenes are Blender and GLB. Props come as a Blender library and individual GLBs. Pip is included in the 100.</p>
<p>Tested in Blender 5.0.1 at 24 fps. Each cat uses about 45–46k triangles. Walks are in place. Animations are baked on a cat skeleton. Bring your own character controller, collisions and lighting for a game. Transfers omit the Blender cameras and lighting. Props need vertex colour support. No specific engine integration is included.</p>"""
license="""<h3>Use in your work</h3>
<p>Personal and commercial finished projects are welcome. Credit is optional. Do not resell or share the source files, individual models, motion data or edited variants as reusable assets. The studio and fonts have separate licence files.</p>"""
credit='<p><em>AI assistance was used for the procedural modelling and animation code, editor and writing. The pictures and clips show the actual models and working editor.</em></p>'
gumTitle='Shop Cats – 100 Animated 3D Cats & Offline Editor'
gumIntro="""<p><strong>The baker stepped away for five seconds.</strong> Pip moved the mug twice.</p>
<p>Pick a miniature cat for a shop counter, a book nook or a scene of your own. Change a coat, shape the ears and export a rigged cat with its animation clips. The editor runs offline after download.</p>"""
gumBody="""<h3>Pick a cat. Give it a job.</h3>
<ul><li><strong>100 named characters</strong> across ten coat families and ten builds. Each has a fitted 46-bone cat rig and a packed 1024 × 1024 colour atlas.</li>
<li><strong>12 actions for each build.</strong> Chain a walk, a stop and a sit. Watch an ear turn towards the turntable. Let a paw test the edge of a teacup. The same twelve action designs are adapted to each cat.</li>
<li><strong>Five short animated scenes.</strong> Pip nudges the mug, Biscuit claims a carton, Smoke checks a parcel, Latte kneads a bed and Domino listens to a spinning record.</li>
<li><strong>32 separate props</strong> including a croissant, a bakery counter, a turntable and a tiny felt mouse.</li></ul>
<h3>Make one yours</h3><p>The offline studio lets you edit seven colours and four shape controls, scrub a pose and save a transparent PNG. Export all 12 actions in one GLB or pair the cat with its own moving mug in one 5.5-second take.</p>"""
ITCH=top+tryit+body+tech+license+credit
GUM=gumIntro+tryit+gumBody+tech.replace('Open the ZIP','One download · US$5')+license+credit
GUMSUMMARY='100 rigged 3D cats, 12 actions per cat, 5 scenes, 32 props and an offline editor. Blender, GLB and FBX.'
if __name__=='__main__':
 target.mkdir(parents=True,exist_ok=True)
 (target/'Listing-EN.md').write_text('# '+title+'\n\n'+short+'\n\n'+ITCH+'\n')
 (target/'Gumroad-EN.md').write_text('# '+gumTitle+'\n\n'+GUMSUMMARY+'\n\n'+GUM+'\n')
 for k,copy in [('itch',ITCH),('gum',GUM)]:
    (target/(k+'-description.html')).write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Shop Cats</title><body>'+copy+'</body></html>\n')
 (target/'Seller-notes.md').write_text(f"""# Shop Cats · Direct release notes

One paid download on each storefront. The one-time base price is US$5. Use the $5 minimum on itch.io and fixed $5 on Gumroad. The trial at [Meet Pip]({demo}) contains Pip and the mug only. Keep this directory outside both downloads.

## itch.io

Use the approved asset account and the English title and short line in Listing-EN.md. Category Game assets, downloadable, released, paid. Suggested relevant tags are 3D, Cats, Animals, Animated, Characters, Blender and Cute, using available matches. Use the 1260 × 1000 cover 01, then choose the movement GIF 18, studio 12, actions 05, cast 04, props 06 and a story render. Do not sell the sampler as a separate paid release.

Mark AI Assisted, Graphics, Code and Text. Keep the accurate assistance note in the page copy. This collection uses original procedural geometry and authored motion logic, AI-assisted scripting and writing, rendered product photography and real editor screens. No stock model, audio or character licence is required.

## Gumroad

Use the approved Pajama Miniatures account. Choose a digital product with one download. Use the wide cover 02 and square thumbnail 03. Choose the performance reel, 12, 19, 04, 05, 06, 08 and 09 as space allows. Populate required disclosures truthfully. No email, promotion, account changes or automated messages.

## Delivery

Upload only Shop-Cats-v1.0.0.zip as product content. The artist licence allows personal and commercial finished projects. Reusable-source redistribution is prohibited. The editor uses a separate local software licence and includes its library and font notices. All online previews are optional. The studio has no analytics, file-upload server or remote dependency.

[Creator quality guidelines](https://itch.io/docs/creators/quality-guidelines) · [Gumroad cover sizes](https://gumroad.com/help/article/60-adding-a-cover-image) · [Gumroad file limits](https://gumroad.com/help/article/289-file-size-limits-on-gumroad).
""")
 print(title,len(short),len(ITCH),len(GUM))

