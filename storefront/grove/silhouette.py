"""Keep the six dimensions and directional support points identical through all levels."""
import numpy as np
from math import sin,cos,tau
def extremities(x):
 # Extremal positions survive at every distance, down to the actual vertex.
 dirs=[]
 for d in (-.5,0,.5,1.24):
  for j in range(16):
   a=tau*j/16
   dirs.append([cos(a),d,sin(a)])
 dirs.extend([[0,1,0],[0,-1,0]])
 return sorted(set(map(int,np.argmax(x@np.array(dirs,dtype='f4').T,axis=0))))
def promote(s):
 st,_,parts,_=s.m.finalize(s.h,s.r*2)
 ids=extremities(st['POSITION'])
 owners=np.repeat(np.arange(len(parts)),[p[3] for p in parts])
 everything=sum(s.m.layers,[]);markers=sum(s.m.draw,[])
 keep=set(owners[i] for i in ids)
 grow=set()
 for i in keep:
  key,_,_,_,a,_=everything[i]
  if a is not None and key in ('Petal','Stamen','Flower eye','Flower stalk'):grow.add(a)
 lifted=set(keep)
 for j,(key,v,tri,col,a,closed) in enumerate(everything):
  if key in ('Petal','Stamen','Flower eye','Flower stalk') and a in grow:lifted.add(j)
 m=s.m
 layers=[[],[],[]];tags=[[],[],[]];owners=[[],[],[]]
 for j,(orig,rec,tag,who) in enumerate(zip(parts,everything,markers,sum(m.owners,[]))):
  z=0 if j in lifted else orig[1]
  layers[z].append(rec);tags[z].append(tag);owners[z].append(who)
 m.layers=layers;m.draw=tags;m.owners=owners
