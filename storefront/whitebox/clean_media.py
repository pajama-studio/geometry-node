"""Omit image metadata at packaging time. JPEG coefficients remain unchanged."""
import os,shutil,subprocess
from pathlib import Path
from collections import Counter
from PIL import Image
O=Path(os.environ['O'])
K=Path(os.environ['K'])
totals=Counter()
for base in (K/'Guide',O/'Listing'/'Media',O/'Verification'/'Proofs',O/'Progress'):
    if not base.is_dir():continue
    for path in base.rglob('*.jpg'):
        data=path.read_bytes()
        if b'Blender:' not in data and b'/Users/' not in data:continue
        output=subprocess.run(['jpegtran','-copy','none','-optimize',str(path)],capture_output=True,check=True).stdout
        assert b'Blender:' not in output and b'/Users/' not in output
        from io import BytesIO
        original=Image.open(BytesIO(data));clean=Image.open(BytesIO(output))
        assert original.size==clean.size and original.tobytes()==clean.tobytes()
        path.write_bytes(output)
        totals[base.name]+=1
print('Lossless metadata passes',dict(totals))

