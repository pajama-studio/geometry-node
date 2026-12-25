from pathlib import Path
import textwrap
here=Path(__file__).resolve().parent
root=here.parent/'revisions'
def inject(p,start,end,replacement):
    source=p.read_text()
    if start not in source:
        assert replacement in source, start
        return
    pos=source.index(start)
    p.write_text(source[:pos]+replacement+source[source.index(end,pos+len(start)):])
def edit(p,old,new):
    s=p.read_text()
    assert old in s or new in s,(p,old)
    if new not in s:p.write_text(s.replace(old,new))
for k in ('RT','LL','MD','MX'):
    d=root/k
    # Production sources are standalone even when copied into an archive.
    src=(here/'tailoring.py').read_text()
    extra=(here/'sleeve.inc').read_text()
    if k!='RT':
        src=src[:src.index('def stirrup(')]
        extra=extra[:extra.index('def pullover(')]
    (d/'tailoring.py').write_text(src+'\n'+extra)
    core=d/('core.py' if k in ('RT','LL') else 'market_day.py')
    p=core.read_text()
    if '# Close a cyclic' not in p:
        p=p.replace('        pts=[Vector(p) for p in path]\n        rows=[]', '        pts=[Vector(p) for p in path]\n'+(here/'seam.inc').read_text()+'        rows=[]')
        assert '# Close a cyclic' in p
        core.write_text(p)
    if k=='RT':
        p=d/'figures.py'
        inject(p,'        body(b,c,[(.58,','        if j in (0,3,6,7,11,16,20,21,22,23):',"""        tailoring.pullover(b,j,c,accent,width,standing)
""")
        inject(p,'            if j in (4,13,14,18,19):','            if j in (10,12):','')
        inject(p,'        b.oval(c,*a,.085','        hand(b,j,s,skin)',"""        tailoring.sleeve(b,a,e,w,c,c,accent,small=True)
""")
        # Keep the soft skin inside the collar even in rear views.
        edit(p,"b.rod(skin,(0,.017,.973),(0,-.021,1.17),.096,17)","body(b,skin,[(.978,.068,.069,-.02),(1.006,.076,.072,-.021),(1.08,.075,.073,-.021),(1.145,.084,.084,-.026)],24)")
        edit(p,"(s*.063,-.144,1.002),(s*.041,-.185,.871+.021*s)","(s*.063,-.165,1.026),(s*.041,-.185,.871+.021*s)")
    if k=='LL':
        p=d/'townspeople.py'
        edit(p,'def sleeves(b,j,s,part):','import tailoring\ndef sleeves(b,j,s,part):')
        inject(p,"    b.pipe(cloth,[a,a.lerp(e,.289)",'    hand(b,j,s,skin(j))',"""    facing='Linen' if j in (2,5,7,8,9,12,15,16,18,19,21,22) else cloth
    tailoring.sleeve(b,a,e,w,cloth,facing,LINING[j],puffed=j in (1,4,11,13,15,17,21),braid=j in (0,2,14))
""")
    if k in ('MD','MX'):
        p=d/'cast.py'
        edit(p,'def arm(b,j,side,elbow,palm,*_):','import tailoring\ndef arm(b,j,side,elbow,palm,*_):')
        inject(p,'    k=e+u*.043','    hand(b,j,side,skin)',"""    tailoring.sleeve(b,a,e,p,cloth,'Collar' if j!=2 else 'Rose')
""")
    if k=='MX':
        p=d/'newcast.py'
        edit(p,'def sleeve(b,j,s,spec):','import tailoring\ndef sleeve(b,j,s,spec):')
        inject(p,'    b.pipe(cloth,[a,a.lerp(e,.216)','    hand(b,j+4,s,skin(j))',"""    tailoring.sleeve(b,a,e,w,cloth,['Canvas','Navy','Cream','Kelp'][j],
        ['Maize','Linen','Wine','Celadon'][j],marine='Linen' if j==1 else None)
""")

