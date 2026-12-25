"""Create an exact copy using the archived source overlay and either original edition.
Always write to a new path. Python 3.11.5 and matching zlib yield byte-identical output.
"""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import sys,json,stat
def restore(src,overlay,dest):
 meta=json.loads((overlay/'edition.json').read_text())
 assert sha256(src.read_bytes()).hexdigest() in (meta['reviewSHA256'],meta['sha256'])
 files=(overlay/'SHA256SUMS.txt').read_text().splitlines()
 assert len(files)==755 and not dest.exists()
 with ZipFile(src)as prior,ZipFile(dest,'x')as package:
  for line in files+['  SHA256SUMS.txt']:
   h,rel=line.split('  ',1)
   assert not Path(rel).is_absolute()and '..'not in Path(rel).parts
   f=overlay/rel;key='Paw-Island/'+rel
   data=f.read_bytes()if f.exists()else prior.read(key)
   assert not h or h==sha256(data).hexdigest()
   rec=ZipInfo(key,(2026,12,23,0,0,0))
   rec.create_system=3;rec.external_attr=(stat.S_IFREG|0o644)<<16
   package.writestr(rec,data,compress_type=ZIP_DEFLATED,compresslevel=7)
 assert sha256(dest.read_bytes()).hexdigest()==meta['sha256']
 print('Restored and verified',meta['name'],meta['sha256'])
if __name__=='__main__':restore(*map(Path,sys.argv[1:]))
