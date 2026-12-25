"""Generate a source diff in the review directory, never write to the game repository."""
from report import *
import hashlib,difflib
src=Path(os.environ['MW'])/'web/country.js'
old=src.read_text()
assert hashlib.sha256(src.read_bytes()).hexdigest()==json.load(open(W/'latest-source.json'))['sha256']['web/country.js']
s=old
def change(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
rail='''      for (let u = -3; u <= 3; u++) box(u * 0.645, base + 0.34, -3.56, 0.072, 0.8, 0.072, walnut)
      box(0, base + 0.69, -3.56, 4.2, 0.085, 0.1, border)
'''
change(rail,'')
change('    for (let i = 0; i < 9; i++) box(0, 0.2', '''    // The porch rail is shared by the two side supports.
    for (let u = -3; u <= 3; u++) box(u * 0.645, base + 0.34, -3.56, 0.072, 0.8, 0.072, walnut)
    box(0, base + 0.69, -3.56, 4.2, 0.085, 0.1, border)
    for (let i = 0; i < 9; i++) box(0, 0.2''')
change('box(0, base / 2, -6, 2 * span + 0.18, 0.32, 3.73, 0x92806b)','if (!raised) box(0, base / 2, -6, 2 * span + 0.18, 0.32, 3.73, 0x92806b)')
change('box(0, base - 0.12, -6, 4.32, 0.22','box(0, base - 0.105, -6, 4.32, 0.22')
change("part('timber', x, base + h / 2, -6, span * 0.093, h, 3.54","part('timber', x, base + h / 2 + 0.006, -6, span * 0.093, h - 0.012, 3.54")
change('0.058, tall, 0.04, wall','0.058, tall - 0.042, 0.04, wall')
change('0.165, tall, 0.17, border','0.165, tall + 0.02, 0.17, border')
change('box(0, base / 2, z, 3.62, 0.13, 0.16, oak','box(0, base / 2, z + side * 0.067, 3.62, 0.13, 0.125, oak')
change('z, 0.25, base, 0.25, walnut','z, 0.25, base - 0.038, 0.25, walnut')
change('x + 0.53 * t, 1.3, -3.97','x + 0.502 * t, 1.3, -3.97')
change('x, 1.3, -3.99, 2.29, 0.112, 0.064, milk, sign','x, 1.3, -4.01, 2.29, 0.112, 0.064, milk, sign')
change('x, 1.3, -3.99, 2.29, 0.112, 0.064, milk, -sign','x, 1.3, -3.966, 2.29, 0.112, 0.054, milk, -sign')
change('x, 2.38, -4, 1.19','x, 2.38, -4, 1.10')
change('x + 0.76 * s, h, 1.85, 1.52','x + 0.76 * s, h, 1.85, 1.47')
change('1.42, 1.48, 1.42, 0xd89541','1.382, 1.456, 1.382, 0xd89541')
change('1.46, 0.05, 1.46, walnut','1.412, 0.05, 1.412, walnut')
change('x + 0.49 * a, 3, -6 + s * 0.49, 1.61, 0.16, 0.22','x + 0.49 * a, 3, -6 + s * 0.49 + a * 0.057, 1.61, 0.16, 0.108')
change('    for (let i = 0; i < 8; i++) wheel.box(0, 0, s * 0.31, 3.17, 0.118, 0.125, 0xab5429, (i * PI) / 8)','''    // Each radial spoke shoulders into the hub and the inner rim.
    for (let i = 0; i < 16; i++) {
      const a = (i * PI) / 8
      wheel.box(0.9605 * cos(a), 0.9605 * sin(a), s * 0.31, 1.273, 0.118, 0.125, 0xab5429, a)
    }''')
change('sign * 2.26, 0.12, -4.63, 0.18, 0.25','sign * 2.26, 0.127, -4.63, 0.18, 0.25')
change('''    const u = 1.78 + 0.38 * rng()
    rod(u, 1.92, -4.92 + rng() * 0.51, 0.078, 3.74, 0.067,''','''    // Stratify the streams without changing the sequence for the next prop.
    const u = 1.745 + 0.122 * (i % 4) + 0.038 * rng()
    rod(u, 1.86, -5.045 + 0.129 * Math.floor(i / 4) + rng() * 0.046, 0.078, 3.64, 0.067,''')
change('1.05, -5.75, 2.3, 0.15, 0.185','1.05, -5.75 + s * 0.063, 2.3, 0.15, 0.118')
change('0.53, 0.51, 0.25, i % 2','0.53, 0.513, 0.25, i % 2')
change('n * 0.1, -5.625, n ?','n * 0.1, -5.631, n ?')
change('j + 1, z, 1.99 - j * 0.26, 0.115, 0.16','j + 1, z + s * 0.056, 1.99 - j * 0.26, 0.115, 0.104')
change('0.79 * cos(a), 0.79 * sin(a), 0, 1.58','0.816 * cos(a), 0.816 * sin(a), 0, 1.262')
change('1.22 * sin(a), 0.09, 0.84','1.22 * sin(a), 0.053, 0.84')
change('0.087, z + 0.47 * a, 3, 0.038','0.087, z + 0.47 * a, 2.994, 0.038')
change("models.fit('rail/Juniper-Halt', -10, -6, 6.64", "models.fit('rail/Juniper-Halt', -10.45, z - 4.18, 6.64")
change("models.fit('rail/Baggage-shelf', -7.91, -3.04, 1.7", "models.fit('rail/Baggage-shelf', -8.36, z - 1.4, 1.7")
out=QA/'Candidates'/'Longwind';out.mkdir(parents=True,exist_ok=True)
work=W/'revision';work.mkdir(exist_ok=True);(work/'country.js').write_text(s)
patch=''.join(difflib.unified_diff(old.splitlines(keepends=True),s.splitlines(keepends=True),'a/web/country.js','b/web/country.js',n=2))
(out/'Country-structures.patch').write_text(patch)
(out/'Source-hashes.json').write_text(json.dumps({'file':'web/country.js','input':hashlib.sha256(old.encode()).hexdigest(),'candidate':hashlib.sha256(s.encode()).hexdigest()},indent=2))
print('Independent source diff',len(patch))
