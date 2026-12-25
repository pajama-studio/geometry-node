from pathlib import Path
import json,os,shutil,re
R=Path(os.environ['R']);D=Path(os.environ['D']);B=Path(os.environ['BASE'])
folders={'LL':'Lakeside-Life-8-in-1','MD':'002-Market-Day','MX':'002-Market-Day-v1.1.0','RT':'Room-to-Talk-8-in-1'}
for k,pre in folders.items():
    root=D/'revisions'/k
    stats=json.loads((R/'Reports'/f'fit-{k}-native.json').read_text())['records']
    book=json.loads((B/pre/'Verification/Build.json').read_text())
    def newtri(key):
        return sum(stats[part]['triangles']*n for part,n in book[key]['placements'].items())
    old='1.1.0' if k=='MX' else '1.0.0'
    version=old[:-1]+'1'
    if k!='RT':
        for file in root.iterdir():
            if file.suffix in ('.py','.js','.html','.cjs','.md','.txt') and file.name!='Seller-check.md':
                s=file.read_text()
                v=re.sub(r'(?<![0-9.])'+re.escape(old)+r'(?![0-9.])',version,s)
                v=v.replace("'version': (1,0,0)","'version': (1,0,1)").replace("'version': (1, 0, 0)","'version': (1, 0, 1)").replace("'version': (1, 1, 0)","'version': (1, 1, 1)")
                if k=='LL' and file.name=='Listing-EN.md':
                    v=v.replace('about 4.74 million triangles',f"{newtri('Lakeside-Town'):,} triangles")
                if k=='MD' and file.name=='Listing-EN.md':
                    v=v.replace('Each large layout has about 0.84 million placed triangles',f"Hall Square has {newtri('Hall-Square'):,} placed triangles and Open Street has {newtri('Open-Street'):,}")
                if k=='MX' and file.name=='Listing-EN.md':
                    v=v.replace('about 4.19 million triangles',f"{newtri('Market-Town'):,} triangles")
                if v!=s:file.write_text(v)
    else:
        p=root/'listing.md';p.write_text(p.read_text().replace('about 1.45 million triangles',f"{newtri('Garden-Practice'):,} triangles"))
    p=root/'rebuild.py'
    t=p.read_text()
    if 'form_audit' not in t:
        if k=='RT':t=t.replace("recipes=b('recipes')","forms=b('form_audit','RT'),recipes=b('recipes')")
        if k=='LL':t=t.replace("('models',blend('build')),","('models',blend('build')),('forms',blend('form_audit','LL')),")
        if k in ('MD','MX'):t=t.replace("('build',command('build')),","('build',command('build')),('forms',command('form_audit','"+k+"')),")
        assert 'form_audit' in t
        p.write_text(t)
    shutil.copyfile(D/'repair/form_audit.py',root/'form_audit.py')
    p=root/'finish.py'; t=p.read_text().replace('cast.py hands.py fittings.py','cast.py hands.py tailoring.py form_audit.py fittings.py')
    if 'Form-audit.json' not in t:
        extra='''
def confirm_geometry():
    dest=Path(os.environ["MD_OUT"])
    data=json.loads((dest/'Verification'/'Form-audit.json').read_text())
    assert data["passed"] and data["parts"]==data["expected"] and not data["failures"]
    assert hashlib.sha256((dest/data['library']).read_bytes()).hexdigest()==data["sha256"]
confirm_geometry()
'''
        extra=extra.replace('def confirm_geometry():','def confirm_geometry():\n    import hashlib,json,os\n    from pathlib import Path')
        lines=t.splitlines()
        j=next(i for i,x in enumerate(lines) if x.startswith('def '))
        lines.insert(j,extra)
        t='\n'.join(lines)+'\n'
    p.write_text(t)
    print(k,version,[(x,newtri(x)) for x in ['Garden-Practice','Hall-Square','Lakeside-Town','Market-Town'] if x in book])

