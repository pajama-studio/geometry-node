from pathlib import Path
import sys
f=Path('plans.py')
lines=f.read_text().splitlines()
for row in sys.stdin.read().strip().splitlines():
    if not row or row[:1]=='#':continue
    key,changes=row.strip().split(' ',1)
    index=[i for i,l in enumerate(lines) if any(l.startswith(prefix+'('+key+',')for prefix in ('stamp','train','cat','beacon','portrait'))]
    assert len(index)==1,key
    i=index[0];l=lines[i]
    for pair in changes.split('||'):
        a,b=pair.split('=>')
        if a=='+':l=l[:-1]+','+b+')'
        elif a=='*':l=b
        else:
            assert a in l,(key,a,l)
            l=l.replace(a,b)
    lines[i]=l
f.write_text('\n'.join(lines)+'\n')
