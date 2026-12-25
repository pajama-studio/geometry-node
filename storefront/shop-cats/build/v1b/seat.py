from proof import *
for ix in sys.argv[sys.argv.index('--')+1:]:
 p=profile(int(ix));fresh();obs=make_cat(p);root=bind(p,obs);fitted(p,root,obs);print("FIT",p.i,p.drop,p.curl);perform(p,root,5,0)
 co=deformed(obs[0])*100;raw=np.array([x.co for x in obs[0].data.vertices])*100
 vs=[]
 for j in range(0,22):
  ids=np.where((co[:,1]>=j)&(co[:,1]<j+1)&(co[:,0]>=0))[0]
  if len(ids):
    i=ids[np.argmin(co[ids,2])]
    vs.append([j,*co[i],*raw[i]])
 if len(sys.argv[sys.argv.index('--')+1:])==1:print(np.round(vs,2))
 else:
  print('SEAT',ix,'min',np.min(co[raw[:,2]>6,2]),'tail',np.min(deformed(obs[1])[:,2])*100,'bad',len(detect(obs[0],co.tolist())))
