"""Build the non-commercial game, public media and the editable handoff to Bash."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import hashlib,os,json,re
P=Path(__file__).resolve().parent
G=Path(os.environ['LAUNCH'])/'Gift'
G.mkdir(exist_ok=True,parents=True)
s=(P/'page.html').read_text()
code='\n'.join((P/(f+'.js')).read_text() for f in ['logic','scenery','water','board','play'])
assert not any(x in code for x in ['</script>','fetch(','https://','AudioWorklet','eval(','XMLHttpRequest','localStorage','WebSocket','/Users/','@gmail.'])
src=s.replace('__GAME__',code)
assert not re.search(r'[\u3400-\u9fff]',src)
web=G/'Play';web.mkdir(exist_ok=True)
(web/'index.html').write_text(src)
digest=hashlib.sha256(src.encode()).hexdigest()
out=G/'A-Light-Left-On-web.zip'
with ZipFile(out,'w',ZIP_DEFLATED,compresslevel=9) as z:
    info=ZipInfo('index.html',(2026,12,15,0,0,0));info.compress_type=ZIP_DEFLATED
    z.writestr(info,src.encode())
with ZipFile(out) as z:
    assert z.testzip()==None and z.namelist()==['index.html'] and z.read('index.html')==src.encode()
audit=dict(source_sha256=digest,zip_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),bytes=out.stat().st_size,html=len(src.encode()),includes=['index.html'],standalone=True)
print(audit)
(G/'Release-check.json').write_text(json.dumps(audit,indent=2))
(G/'Ferry-project.txt').write_text(src)
