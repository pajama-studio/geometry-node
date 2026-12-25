from fit_parts import base,r
import re
r('atelier',("'Pewter',0,0,z,.009,.032","'Pewter',0,0,z-.0004,.009,.032"),("z=.048*j","z=.046*j"))
r('circle',("'Bronze',0,0,.024,.044","'Bronze',0,0,.0226,.044"),("z=i*.023):","z=i*.0213):"))
r('furniture',("h+.099,w-.01,.174,.197","h+.099,w-.01,.174,.2"))
r('garden',("(x,0,.177),(x,0,.294)","(x,0,.177),(x,0,.304)"))
r('objects',("(.014,r*.805)","(.0127,r*.805)"),("z+=a*.835","z+=a*.822"))
r('nest',(".837 if j==1 else .444",".8358 if j==1 else .4438"),('.071+j*.049,.107-.016*j,.026','.071+j*.0482,.107-.016*j,.0263'))
r('iris',("(0,-.014,.254),.006,.003","(0,-.011,.254),.006,.005"))
r('maple',("s*.029,-.053,.099","s*.029,-.053-.0029*s,.099"),(".002,w,d,.004,.005",".002,w,d,.00407,.005"),("disc(b,'Saffron',0,0,.001,.012,.001,17)","disc(b,'Saffron',0,0,-.00004,.012,.0011,17)"))
r('robin',(".029*i,.017,w*(.324",".029*i,.0164,w*(.324"))
r('listing',) if False else None
root=base/'RT'
for p in root.iterdir():
    if p.suffix in ('.md','.cjs','.js','.txt','.html','.py'):
        s=p.read_text()
        t=re.sub(r'(?<![0-9.])1[.]0[.]0(?![0-9.])','1.0.1',s)
        t=t.replace("'version': (1,0,0)","'version': (1,0,1)")
        if s!=t:p.write_text(t)
p=root/'finish.py'
s=p.read_text()
s=s.replace("1,451,998 placed triangles","{b['Garden-Practice']['placed_triangles']:,} placed triangles").replace("1,371,154 placed triangles","{b['Willow-House']['placed_triangles']:,} placed triangles").replace("        shutil.copyfile(ROOT/f,PARENT/'Listing'/target)","""        text=(ROOT/f).read_text().replace('about 1.45 million triangles',f"{b['Garden-Practice']['placed_triangles']:,} triangles")
        (PARENT/'Listing'/target).write_text(text)""")
p.write_text(s)
