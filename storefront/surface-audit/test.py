from pathlib import Path
from subprocess import run
import numpy as np
A=[[0,0,0],[2,0,0],[0,2,0]]
B=[[0,0,.0001],[2,0,.0001],[0,2,.0001]]
C=[[2,2,0],[0,2,0],[2,0,0]]
D=[[.55,.55,0],[2,.55,0],[.55,2,0]]
E=[[0,0,.0004],[2,0,.0004],[0,2,.0004]]
F=[[0,0,0],[0,0,0],[1,1,0]]
R=[[0,-0.,-0.],[2,0,0],[0,2,0]]
G=[[0,0,0],[1,0,0],[0,0,2]]
cases=[(A,0),(A[::-1],1),(B,4),(B[::-1],5),(C,None),(D,2),(D[::-1],3),(E,None),(F,None),(A[1:]+A[:1],0),(R,0),(G,None)]
for i,(b,kind) in enumerate(cases):
 path=Path('build/meshes/fixture.flat')
 np.column_stack([np.array([A,b],dtype='f4').reshape(-1,9),np.zeros(2,dtype='f4')]).tofile(path)
 run(['build/find','build/meshes','build/results'],input=b'fixture\n',capture_output=True,check=True)
 result=Path('build/results/fixture.csv').read_text().strip()
 exact=run(['build/repeat','build/meshes'],input=b'fixture\n',capture_output=True,check=True).stdout.decode().strip().split(',')[1:]
 assert (kind is None and not result)or result.startswith(str(kind)+','),(i,result)
 assert list(map(int,exact))==[2,int(kind==0),int(kind==1),int(b==F)],(i,exact)
 if b==D:assert abs(float(result.split(',')[5])-.405)<1e-6
print(len(cases),'fixtures passed in both scanners.')
