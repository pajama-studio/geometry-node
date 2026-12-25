from pack import *
import subprocess as sp
M=L/'Media';P=W/'press'
def frame(n):return next(i for i in P.glob('%02d-*.png'%n) if 'small' not in i.name)
for n in range(1,18):
    try:p=frame(n)
    except StopIteration:continue
    dst=(M/p.name).with_suffix('.jpg')
    if dst.exists() and dst.stat().st_mtime>p.stat().st_mtime:continue
    sp.run(['sips','-s','format','jpeg','-s','formatOptions','92',str(p),'--out',str(dst)],check=True,stdout=sp.DEVNULL)
def ff(args,out):
    sp.run(['ffmpeg','-threads','2','-filter_threads','2','-filter_complex_threads','2','-v','error','-y',*args,'-frames:v','1','-q:v','2',M/out],check=True)
ff(['-i',frame(15),'-i',frame(16),'-i',frame(17),'-filter_complex','hstack=inputs=3,scale=1920:-2:flags=lanczos'],'18-Comparison.jpg')
order=['Songbirds','Toy-Works','Wrap-House','Cocoa-Cabin','Wren','Bram','Seat','Counter',
       'Snow-Fir','Winter-Lamp','Snowman','Sleigh','Gift','Tall-Gift','Long-Gift','Paint',
       'Bluebird','Robin','Delivery-Truck','Clock','Parts-Drawers','Cafe-Table','Cup','Park-Bench',
       'Bollard','Court-3x3','Snow-3x3','Walk-3x3','Corner-3x3','Road-3x6','Junction-6x6']
assert set(order)==set(D['library'])
q=W/'squares';q.mkdir(exist_ok=True)
for i,n in enumerate(order):shutil.copyfile(W/'icons'/(n+'.png'),q/('%02d.png'%i))
ff(['-i',q/'%02d.png','-vf','scale=238:238:flags=lanczos,tile=8x4:padding=3:margin=6:color=0xf6f3e9'],'19-Parts.jpg')
print(len(list(M.glob('*.jpg'))),'photos')

