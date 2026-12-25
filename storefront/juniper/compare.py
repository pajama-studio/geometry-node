from pack import *
from datetime import datetime
from zoneinfo import ZoneInfo
import sys
tor=ZoneInfo('America/Toronto')
rc=O.parent/'Release-2026-12-21'/'011-Juniper-Line'/'Receipts'
b=O/'Juniper-Line-v1.0.0.zip'
h=sha(b)
assert h==json.loads((V/'Package.json').read_text())['sha256']==next(x['sha256'] for x in json.loads((rc/'011-Backup-before-listing.json').read_text())['records'] if x['filename']==b.name)
def verify(channel,id,filename):
    p=Path.home()/'Downloads'/filename
    assert p.read_bytes()==b.read_bytes() and sha(p)==h
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None and len(z.namelist())==136
    return dict(channel=channel,id=id,retrieved=datetime.fromtimestamp(p.stat().st_mtime,tz=tor).isoformat(timespec="seconds"),original_name=b.name,identical_to_seller_master_and_private_drive=True,bytes=p.stat().st_size,sha256=h,zip_crc_pass=True,entries=136)
name='011-Downloads-'+sys.argv[1]+'.json'
data=[verify(c,i,n) for (c,i),n in zip([('itch.io','5694664'),('Gumroad','yglsqr')],sys.argv[2:])]
assert len(data)==2
write(rc/name,json.dumps(data,indent=2))
print(data)
