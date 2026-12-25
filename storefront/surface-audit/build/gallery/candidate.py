from ship import *
ids=[13, 17, 19, 20, 21, 24, 29, 32, 34, 35, 40, 46, 55, 59, 60, 61, 63, 65, 66, 67, 68, 69, 70, 72, 73, 75, 76, 77, 79, 81, 82, 83, 87, 89, 90, 91, 94, 96, 100]
for d in catalog():
 if not d.id in ids:continue
 clean()
 b=make(d)
 g=col(d.file)
 root=install(b,g,tag=d.file);root['Item']=d.file
 selection(list(g.objects))
 glb(TOWERS/(d.file+'.glb'),True)
