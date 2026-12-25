from pack import *
import sys
if 'master' in sys.argv:
    src=V/'Source'
    for ext in ['*.py','*.js','*.html','*.css','*.txt']:
        for p in H.glob(ext):
            if p.name not in ('tailor.py',):shutil.copyfile(p,src/p.name)
    write(src/'BUILD.md',"""# Frostwick v1.0.0 studio source

Work in a fresh staging directory with Blender 5.0.1 and Python 3. Export O as the absolute product staging folder and W as a separate scratch folder. Use BW_CPU=1 for reliable CPU rendering. Create Frostwick/{Scenes,GLB,Guide/Parts,Plans,Add-on} and Listing/Media under O. In a clean Blender background session, use -b --factory-startup --python-exit-code 1 -P build.py. Run python3 unify.py to consolidate each animation into one clip. Restore README, licence and preset CSV from the master. The glTF sampling step exports the seam frame. The native editor plays only frames 1 through 192.

Use photos.py in Blender for stills, with -- clip for the 64-frame motion sequence. Encode at 8 fps without sound. Run media.py, pack.py and audit.py using Python 3. The press and clip steps require sips, FFmpeg and ffprobe. For archive tests keep a copy of the original unzipped build under W/first/Frostwick. Point BW_TEST_KIT to the extracted buyer folder. Run validate.py in Blender, then assimp_check.py in Python with Assimp on PATH. Use FULL=1 for contact.py. Use temporary BLENDER_USER_SCRIPTS and BLENDER_USER_CONFIG inside W for addon_check.py. Cross-product tests, proof.py, join.py and manual_join.py read the sibling studio releases, which remain separate from the buyer ZIP. Use the Geometry Node surface-audit directory for independent triangle comparisons.

The shipping module is frostwick.py alone with GPL text. Private production files, W and QA reports stay with the studio.""")
    archive(O/'017-Masters.zip',[(p,p.relative_to(O)) for p in files(src)+files(K/'Scenes')+files(K/'Plans')+files(K/'Add-on')+[K/'ART-LICENCE.txt',K/'README.txt']])
    archive(O/'017-Studies.zip',[(p,p.name) for p in files(W/'pics') if p.suffix=='.png']+[(O/'Design.md','Design.md')])
if 'press' in sys.argv:
    archive(O/'017-Press.zip',[(p,p.relative_to(O)) for p in files(L)]+[(K/'ART-LICENCE.txt','ART-LICENCE.txt'),(V/'Gallery.json','Gallery.json')])
if 'checks' in sys.argv:
    archive(O/'017-Checks.zip',[(p,p.name) for p in sorted(V.glob('*.json'))]+[(p,'Surface/'+p.name) for p in files(W/'check2') if p.suffix in ('.json','.csv','.counts')]+[(V/'Readme.md','Readme.md')])
for q in (O.glob('017-*.zip')):
    with zipfile.ZipFile(q) as z:assert not z.testzip()

