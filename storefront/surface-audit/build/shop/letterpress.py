"""Six inks, no fonts and no raster stock. Master art is in plan, in 300 units per deck width."""
from press import *
from contextlib import contextmanager
class Print:
 def __init__(self,p,up=False):
  self.p=p;self.h=p.L*150/p.W
  self.cy=0 if up else -p.shift*300/p.W
  self.fore=-self.h-self.cy;self.aft=self.h-self.cy
  self.space=(p.span/2-62)*300/p.W
  self.palette=p.palette+['EEC488','DCA864','F5D09A','242A2E','42474A','161E26']
  self.svg=[];self.top=up;self.n=p.n
 def ink(self,i):
  return 'none' if i is None else '#'+(self.palette[i] if isinstance(i,int) else i)
 def draw(self,node,k,line=None,width=1):
  st='' if line is None else f' stroke="{self.ink(line)}" stroke-width="{width}"'
  self.svg.append('<'+node+f' fill="{self.ink(k)}"'+st+'/>')
 def r(self,x,y,w,h,k,rad=0,l=None,t=1):self.draw(f'rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}"',k,l,t)
 def c(self,x,y,r,k,l=None,t=1):self.draw(f'circle cx="{x}" cy="{y}" r="{r}"',k,l,t)
 def o(self,x,y,w,h,k,l=None,t=1):self.draw(f'ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}"',k,l,t)
 def d(self,data,k,l=None,t=1):self.draw(f'path d="{data}"',k,l,t)
 def s(self,data,k,t=3):self.d(data,None,k,t)
 def l(self,x,y,u,v,k,t=3):self.s(f'M{x} {y}L{u} {v}',k,t)
 def bg(self,k):self.r(-177,-1280,354,2560,k)
 @contextmanager
 def at(self,x=0,y=0,a=0,f=1,g=None):
  self.svg.append(f'<g transform="translate({x:.3f} {y:.3f}) rotate({a:.3f}) scale({f:.4f} {(f if g is None else g):.4f})">')
  yield self
  self.svg.append('</g>')
 def spark(self,x,y,z,k):
  with self.at(x,y,0,z/12):self.d('M0 -17Q1 -2 12 0Q1 1 0 17Q-2 1 -12 0Q-2 -2 0 -17Z',k)
 def star(self,x,y,r,k,rot=0,n=5,inner=.48):
  with self.at(x,y,rot,r/100):
   self.d('M'+' '.join(f'{a*sin(i*pi/n):.1f},{-a*cos(i*pi/n):.1f}' for i in range(2*n) for a in [100*(1 if not i%2 else inner)])+'Z',k)
 def gull(self,x,y,f,k,a=0):
  with self.at(x,y,a,f):self.d('M-27 -4Q-11 -9 1 1Q11 -10 27 -6Q12 -5 1 8Q-8 -3 -27 -4Z',k)
 def cloud(self,x,y,f,k):
  with self.at(x,y,0,f):self.d('M-52 0Q-49 -12 -27 -9C-20 -33 8 -32 13 -17Q32 -22 35 -7Q51 -7 53 0Z',k)
 def waves(self,x,y,num,k,stroke=5,span=49):
  self.s(f'M{x} {y}'+f'q{span*.25} -12 {span*.5} 0t{span*.5} 0'*num,k,stroke)
 def rays(self,x,y,n,d,s,k,t=2.5,rot=0):
  for i in range(n):
   a=TAU*i/n+radians(rot)
   self.l(x+sin(a)*d,y-cos(a)*d,x+sin(a)*(d+s),y-cos(a)*(d+s),k,t)
 def ticks(self,x,y,n,k,span=7,ht=13,slant=-4):
  for i in range(n):
   self.l(x,y,x+slant,y+ht,k,2)
   x+=span
 def grain(self,k=6):
  self.bg(k)
  for i in range(-7,8):
   x=i*23;u=i%3
   self.s(f'M{x} -1200c-1 300 -19 500 1 810s-11 510 6 804q4 124 -7 630',7 if i%2 else 8,.8+u*.34)
   if i%4==0:self.s(f'M{x+5} -940q-9 396 1 550t-2 414q4 184 3 412',7,1.1)
 def number(self,x,y,f,k,num=None):
  ds=['M0 2L2 0H8L10 2V14L8 16H2L0 14Z','M2 3L6 0V16M1 16H10','M0 3L3 0H8L10 2V7L0 13V16H10','M0 0H8L10 2V6L7 8H3M7 8L10 10V14L8 16H0','M8 16V0L0 10V11H11','M10 0H0V7H8L10 9V14L8 16H0','M9 0H3L0 3V14L2 16H8L10 14V9L8 7H0','M0 0H10L4 16','M2 8Q0 8 0 5V2L2 0H8L10 2V6L8 8H2L0 10V14L2 16H8L10 14V10L8 8','M1 16H7L10 13V2L8 0H2L0 2V7L2 9H10']
  with self.at(x,y,0,f):
   for i,a in enumerate(num or self.p.ident):
    with self.at(i*16-21,-8):self.s(ds[int(a)],k,3.15)
 def mark(self,x,y,f,k):
  glyphs=['M0 0V20H8Q16 18 11 11L8 10Q15 7 11 2L8 0ZM0 10H8','M0 4L4 0H8L12 4V16L8 20H4L0 16Z','M0 20L5 0H7L12 20M3 14H9','M0 20V0H9L12 3V8L9 11H0M6 11L12 20','M0 0V20H7L12 15V5L7 0Z','M-1 0L2 20L6 13L10 20L13 0',None,'M0 0V20H11','M0 0V20M12 0L0 12M5 8L13 20']
  with self.at(x,y,0,f):
   for i,q in enumerate(glyphs):
    with self.at(i*19-82,-10):self.s(q or glyphs[2],k,3.9)
 def tide(self,y,pair,depth=27):
  for j,k in enumerate(pair):
   yy=y+j*depth
   self.d(f'M-178 {yy} q35 -22 70 0t70 0t70 0t70 0t80 0v1250h-360Z',k)
 def stamp(self,x,y,f,colour,accent):
  with self.at(x,y,0,f):
   self.c(0,0,30,None,colour,3);self.number(0,0,.95,colour)
   self.l(-10,-16,10,-16,accent,2);self.l(-10,16,10,16,accent,2)
 def xml(self):
  width=320 if self.top else 600
  height=round(width*self.p.L/self.p.W)
  return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="-150 {self.fore:.5f} 300 {2*self.h:.5f}" preserveAspectRatio="none" stroke-linejoin="round" stroke-linecap="round"><title>{self.p.label} | {"Grip" if self.top else "Underside"}</title>'+''.join(self.svg)+'</svg>'

def grip(a):
 p=a.p;h=a.h;t=-p.shift*300/p.W;span=p.span*150/p.W
 n=(p.n+2*(p.n//5))%10
 k=[9,0,11,9,0,0,11,9,0,0][n]
 c=[4,3,5,6,4,6,4,5,1,5][n]
 a.bg(k)
 if p.code=='mini':
  for i in range(-42,43):
   t0=i*22
   a.l(-180,t0-180,180,t0+180,10,2)
   a.l(-180,t0+180,180,t0-180,10,2)
  a.r(-31,-85,62,170,c,30)
  a.r(-28,-82,56,164,k,28)
  with a.at(0,0,-90):a.mark(0,0,.82,1)
 elif n==0:
  a.grain();a.r(-152,-h-2,304,h-28,k);a.r(-152,0,304,h+3,k)
  a.r(-152,7,304,8,c);a.mark(0,-14,.77,k)
 elif n==1:
  a.r(-16,-h-1,32,2*h+2,6)
  a.r(-7,-h-1,14,2*h+2,4)
  a.c(0,17,41,k);a.stamp(0,17,1,c,6)
 elif n==2:
  with a.at(0,span*.5,17):
   for x,w,z in [(-44,8,c),(-31,29,6),(7,5,3)]:a.r(-210,x,420,w,z)
  a.mark(0,-62,.79,1)
 elif n==3:
  a.r(-52,-h-1,9,2*h+2,c);a.r(-38,-h-1,4,2*h+2,4)
  a.stamp(31,0,1.13,c,4)
 elif n==4:
  for i in (-1,1):
   with a.at(0,t+span*.48*i,180 if i<0 else 0):
    a.d('M-170 0L0 48L170 0V13L0 66L-170 13Z',6)
    a.d('M-170 -15L0 34L170 -15V-10L0 39L-170 -10Z',c)
  a.stamp(0,t,1.23,1,c)
 elif n==5:
  with a.at(0,t+span*.56,-14):
   a.r(-210,-24,420,17,c);a.r(-210,-38,420,5,4)
  a.number(0,0,1.32,c)
 elif n==6:
  a.r(-9,-h-4,18,2*h+8,6)
  a.c(0,0,72,k);a.c(0,0,52,None,4,3)
  a.d('M-45 10L-16 -23L-2 -8L19 -31L46 10Z',6);a.waves(-32,22,2,4,4,32)
 elif n==7:
  a.r(-60,-h-1,120,2*h+2,6)
  a.r(-48,-h-1,96,2*h+2,k);a.r(-40,-h-1,7,2*h+2,c)
  with a.at(4,0,-90):a.mark(0,0,1,1)
 elif n==8:
  a.r(-157,t+span*.47,314,30,6,1);a.mark(0,t+span*.47+15,.71,9)
  a.number(0,t+span*.47-21,.71,6)
 else:
  for i in range(4):
   with a.at(0,t+span*.492-18*i,-9):a.r(-170,-3,340,7,6 if i else c)
  a.gull(0,-80,1.33,c)
 if p.code!='mini':
  if p.n%3==0:a.number(0,h-78,.69,1)
  elif p.n%3==1:a.d(f'M-12 {-h+73}l12 -18 12 18 -12 -5Z',4)

