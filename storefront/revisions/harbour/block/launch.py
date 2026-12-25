"""Prepare the direct-sale download. Marketplace EULAs use the original archive."""
from pathlib import Path
import zipfile,hashlib,json,shutil,sys
base=Path(sys.argv[1]).resolve()
src=base/'Quayside-Block-v2.0.2.zip'
folder=base/'Launch'
folder.mkdir(exist_ok=True)
out=folder/'Quayside-Block-v2.0.2.zip'
source_info=json.loads((base/'Verification/Release.json').read_text())
sha=lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(src)==source_info['archive_sha256']
license_text="""QUAYSIDE   /   MODEL BOAT WORKS & TOWN BLOCK   /   2.0.2
ART ASSET LICENCE

You may use the included art assets in finished personal and commercial
projects, including rendered images, animation and games.

You may not resell the assets on their own or share the source assets.
This includes distributing the source models in another asset pack.

The optional storefront add-on in Original/Add-on is separate software.
It is licensed under GPL-3.0-or-later. Its software licence is included
in that folder. The art asset restrictions above do not apply to the add-on.
"""
assert license_text.isascii()
shutil.copyfile(src,out)
with zipfile.ZipFile(out,'a',zipfile.ZIP_DEFLATED) as a:
    a.writestr('Quayside-Block/ART-LICENCE.txt',license_text)
with zipfile.ZipFile(src) as s,zipfile.ZipFile(out) as a:
    assert set(a.namelist())-set(s.namelist())=={'Quayside-Block/ART-LICENCE.txt'}
    assert len(a.namelist())==100
    assert all(a.read(n)==s.read(n) for n in s.namelist())
    assert a.read('Quayside-Block/ART-LICENCE.txt')==license_text.encode()
(folder/'ART-LICENCE.txt').write_text(license_text)
info={'direct_download':out.name,'version':'2.0.2','archive_bytes':out.stat().st_size,'sha256':sha(out),'unchanged_files':99,'additional_files':['Quayside-Block/ART-LICENCE.txt'],'marketplace_standard_terms_archive_sha256':sha(src)}
(folder/'Archive-check.json').write_text(json.dumps(info,indent=2))
print(info)

