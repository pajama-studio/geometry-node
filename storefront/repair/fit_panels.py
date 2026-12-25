import os
from pathlib import Path
base=Path(os.environ['D'])/'revisions'
def fix(g,name,a,b):
    p=base/g/(name+'.py')
    s=p.read_text()
    if b in s:return
    assert a in s,(g,name,a)
    p.write_text(s.replace(a,b))
for g,mod in [('LL','core'),('MX','market_day')]:
    fix(g,mod,'    def loft(self,mat,rows,smooth=False,cap=True):','''    def skin(self,mat,rows,smooth=False):
        """Solid band with the same diagonal on corresponding faces and matched end strips."""
        n=len(rows[0])
        m=n//2
        end=(len(rows)-1)*n
        assert n==2*m and m>1
        faces=[]
        for j in range(0,end,n):
            for i in range(n):
                a=j+i
                b=j+(i+1)%n
                if i>=m:faces.extend([(a,b,a+n),(b,b+n,a+n)])
                else:faces.extend([(a,b,b+n),(a,b+n,a+n)])
        for i in range(m-1):
            q=(i,i+1,n-2-i,n-1-i)
            faces.extend([q[::-1],tuple(end+k for k in q)])
        self.geometry(mat,[v for row in rows for v in row],faces,smooth)

    def loft(self,mat,rows,smooth=False,cap=True):''')
fix('MX','furnishings','b.loft(c,sectors)','b.skin(c,sectors)')
fix('MX','bounty','b.loft(mat,stations,True)','b.skin(mat,stations,True)')
fix('MX','bounty','x+u*.005-dz*d*a,w*v,z-.007*abs(v)+dx*d*a','x+(u*.005-d*a)*dz*d/.0011,w*v,z+(-u*.005+d*a)*dx*d/.0011')
fix('LL','botanical',"""b.loft('Zinc',[[(x,y,z) for y,z in [(-u,.081),(.0,.018),(u,.081),(u,.06),(0,.006),(-u,.06)]] for x,u in stations_between([(-.231,.004),(-.174,.072),(-.019,.069),(.036,.026)],10)])""","""sections=[]
    for x,u,rim in [(-.231,.007,.013),(-.215,.032,.018),(-.19,.059,.042),(-.148,.072,.058),(-.058,.072,.064),(-.019,.069,.052),(.036,.026,.023)]:
        sections.append([(x,u*t,.007+rim*t*t+h) for h in (.009,0) for t in ([ -1,-.5,0,.5,1] if h else [1,.5,0,-.5,-1])])
    b.skin('Zinc',sections,True)""")

