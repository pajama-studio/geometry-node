from pathlib import Path
def patch(name,changes):
 p=Path(name+'.py');s=p.read_text()
 for a,b in changes:
  if a not in s:print('absent',a)
  s=s.replace(a,b)
 p.write_text(s)
patch('lights',[
 ('(0,-.073,.351+.304*k),(2.444,.046,.042)','(0,-.036,.351+.304*k),(2.444,.201,.047)'),
 ('b.bar(p,(p[0]*.25,p[1]*.25,top-.186)','b.bar(plus(p,(0,0,.129)),(p[0]*.25,p[1]*.25,top-.186)'),
 ('xy(u-.063,TAU*j/n,lim+1.533)','xy(u-.095,TAU*j/n,lim+1.533)'),
 ('if st in (\'course\',\'bell\',\'iron\',\'steps\',\'column\',\'gothic\',\'turret\',\'quay\',\'oct\',\'pier\',\'crown\') or','if st in (\'course\',\'bell\',\'iron\',\'steps\',\'column\',\'gothic\',\'turret\',\'quay\',\'oct\',\'pier\',\'crown\') and "+" not in d.mark or'),
 ('if st==\'course\':','if st==\'course\':'),
 ('if st==\'stage\':rad=.48','if st==\'stage\':rad=.57'),
 ('for i in range(8):\n   a','for i in range(8):\n   a'),
 ('body(b,d,.313,lim-.307,rad,rad,16)','body(b,d,.313,lim-.307,rad,rad,16)'),
 ('if h>10:\n    z=lerp','if h>10 and d.ref!=\'NJ12\':\n    z=lerp'),
 ('if not back','if not back'),
 ('if d.ref==\'EN69\' and','if d.ref==\'EN69\' and'),
 ('if d.wing==\'gate\' else 2.351','if d.wing==\'gate\' else 2.351'),
 ('if st==\'battery\':a=min(u+.622,r-.63)',"if st=='battery':a=min(u+.622,r-.63)"),
 ('if d.ref==\'FR32\' and', "if d.ref=='FR32' and"),
 ("if n>8 and j%2:continue","if n>8 and j%2:continue"),
 ("if not j",'if not j'),
 (' if st in (\'can\',\'block\'', ' if st in (\'can\',\'block\''),
 ("  if i==3 and d.wing", "  if i==3 and d.wing"),
 ("  if st=='iron' and ':' not in d.mark:", "  if st=='iron' and '+' not in d.mark:"),
 ('  if st==\'block\' or d.id%2:',"  if st=='block' or d.id%2:"),
 ('  elif d.wing==\'apron\':\n   with b.at((0,-r-.485,0)):door(b,0,.338,1.02,1.747,col,\'Milk\',step=2,port=1)',"  elif d.wing=='apron':\n   with b.at((0,-r-.55,0)):door(b,0,.338,1.02,1.747,'Bottle','Milk',step=2,port=1)"),
 (' if d.cap in (\'gable\',\'cap4\'):n=4'," if d.cap in ('gable','cap4'):n=4"),
 ("   n=4 if s%2 else 8", "   n=4 if s%2 or d.ref in ('ME20','MI6') else 8")
])
patch('variants',[
 ("(.0,.0,.261)", "(.0,.0,.263)"),
 ("(0,0,.261),r+.39,.526","(0,0,.263),r+.39,.526"),
 ("start*t+.37),(.071,.088,.878)","start*t+.422),(.071,.088,.844)"),
 ("(0,0,.166),.058,.034","(0,0,.142),.058,.091"),
 ("(0,-.027,0),(.826,.119,2.728)","(0,-.018,0),(.826,.127,2.728)")
])
patch('quays',[("s*A*.313","s*A*.303"),("k*A*.507","k*A*(.451 if j<0 else .497)")])
patch('life',[('15.932,3.816','15.932,3.799')])
patch('terrain',[('1-(1-gr)**1.75','gr**1.156'),('1-(1-gr)**1.36','1-(1-gr)**1.164'),('wave*.817','wave*.637')])
patch('ecology',[("range(228)","range(329)"),("range(1777)","range(1611)"),("if abs(surf.height(x+.676,y)-z)>1.252:continue","if max(abs(surf.height(x+u,y+v)-z) for u,v in [(.898,0),(-.898,0),(0,.898),(0,-.898)])>.754:continue"),("if slope>1.02:","if 1.02<slope<2.991:"),("(.09,1.017+v*.113),(.74,1.134),(.993,.697),(1.285,.318)","(.09,.946+v*.086),(.57,.913),(.905,.708),(1.023+.196*v,.38)"),('b.layer=\'Stone\'',"b.layer='Stone'")])
