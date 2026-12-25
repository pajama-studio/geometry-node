from fit import *
import subprocess
def pack(sc,where,phase=0):
 base=Mini(1,sc.lod,sc.name);base.info={}
 for row in sc.rows:
  b=row['b']
  for k,v in b.layers.items():
   if k in row.get('hide',[]):continue
   with base.at(row['at'],row['ang'],layer=row['tag']+' | '+k):
    verts=v.v
    if phase and b.axes.get(k,{}).get('motion'):
     pivot=b.axes[k];a=pivot['motion'];anchor=np.asarray(pivot['at'])
     theta=np.interp(phase,*zip(*angles(a)))
     q=vectorized('XYZ'.index(pivot['axis']),theta)
     verts=(((np.array(verts)-anchor)@q)+anchor).tolist()
    base.raw(verts,v.f,v.codes,v.smooth)
 return base
if __name__=='__main__':
 os.environ['TRACE']='1'
 qa_build(((str(j),pack(Display(j-1,int(os.environ.get('LW_L','0'))),'stage'))for j in seq(sys.argv[1:]or['1-5'])),'stage','012345')
