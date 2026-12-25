from plates import *
def draw(a):
 group=(a.n-1)//5
 globals()["boats diner water birds music space garden fruit shops tidal mountain pool race wildlife transport weather earth sky arcade late".split()[group]](a)
if __name__=='__main__':
 for p in BOOK:
  if len(sys.argv)>1 and str(p.n) not in sys.argv[1:]:continue
  for up in (False,True):
   a=Print(p,up)
   if up:grip(a)
   else:draw(a)
   folder=W/('tops' if up else 'prints')
   folder.mkdir(exist_ok=True,parents=True)
   (folder/(p.slug+'.svg')).write_text(a.xml())
