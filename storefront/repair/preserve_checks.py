"""Collect only private source, keep it separate from every buyer download."""
from pathlib import Path
import os,shutil,hashlib
d=Path(__file__).resolve().parents[1]
r=Path(os.environ['R'])
to=r/'Checks'
to.mkdir(exist_ok=True)
def copy(src,dst):
    dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(src,dst)
    assert dst.read_bytes()==src.read_bytes()
def index(dst):
    docs=sorted(f for f in dst.rglob('*') if f.is_file() and not f.name.startswith('.') and f.name!='Files.sha256')
    (dst/'Files.sha256').write_text(''.join(hashlib.sha256(i.read_bytes()).hexdigest()+'  '+str(i.relative_to(dst))+'\n'for i in docs))
    print(len(docs),dst)
for name in '''QA.md review_check.py review_page.py review_ui.cjs ground_review.py solid_review.py archive.py
people.py form_audit.py loose.py plates.cjs read_blends.py quay_test.py rests.py isles.py
measure_glb.py pairings.py streets.py preserve_checks.py'''.split(): copy(d/'repair'/name,to/name)
copy(d/'AGENTS.md',to/'AGENTS.md')
(to/'Use.md').write_text("""# Private review tools

Keep the originals and replacement directories separate. The review tables cover the new files in Final, plus RT at the audit root. Intermediate candidates elsewhere in the same root are for production history. Do not distribute this folder.

- R points to this audit root. BASE is its parent containing the unaltered prior product directories. PRIOR locates the two original Quayside bonus archives. D is the production workspace. WORKQC is an isolated scratch directory.
- Use Python 3.14 with Pillow and NumPy for the aggregate checks, Blender 5.0.1 in factory mode for the geometry tests and Node with sharp and Playwright for the evidence sheets. Set MD_CHROMIUM to a local Chromium executable if needed.
- review_check.py validates evidence, exact file digests, local links, final catalogues, nested content and the previous downloads. Then run review_page.py and node review_ui.cjs in that order. Check Replacement-files.sha256 from the audit root.
- pairings.py reads the actual replacement ZIPs into fresh scratch directories and tests the shared street and append steps. It expects the original production source directories under D/revisions, a path B pointing to Blender and the environment above.
- The evidence index is local. Authenticated dashboards and any remote buyers' downloads are outside this test. Do not treat contact between independent solids as a proof of a printable shell.
""")
index(to)
source=d/'revisions'/'harbour'
dest=r/'Final'/'Bonus'/'Verification'/'Source'
for item in source.rglob('*'):
    if not item.is_file():continue
    rel=item.relative_to(source)
    if rel.parts[0] not in ['block','dev','ferry','ops','iso','README.md','START.html','Listing-EN.md','Seller-notes.md','quayside.py']:continue
    if '__pycache__' in rel.parts or any(s.startswith('.')for s in rel.parts):continue
    if item.suffix not in {'.py','.cjs','.md','.html','.css','.js','.txt'}:continue
    copy(item,dest/rel)
(dest/'BONUS.md').write_text("""# Quayside companion scenes

Use a fresh copy of this source. The dependencies are Blender 5.0.1, Python 3 and Node with sharp. Supply absolute paths in the environment. Set BLOCK to the completed QB directory containing Quayside-Block/Scenes/Block-A.blend and Launch/ART-LICENCE.txt. Set LAUNCH to a new scratch directory. Leave TEST, PROOF, SHOT and LIGHT unset. Run in this order.

    mkdir -p "$LAUNCH/Quayside/Studio" build
    blender -b --factory-startup --python-exit-code 1 -P ferry/kiosk.py
    blender -b --factory-startup --python-exit-code 1 -P ferry/shoot_ferry.py
    node iso/inspect.cjs
    python3 ops/buyer.py
    blender -b --factory-startup --python-exit-code 1 -P ops/evening.py

The two independent archives are in $LAUNCH/Quayside. Only the evening model depends on the full daytime district. It uses its own packaging and licence and shares daytime geometry. The file paths in this folder are internal. Do not upload this source folder with the customer downloads.
""")
index(dest)
