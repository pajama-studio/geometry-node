"""Tileable physical material maps. All UV distances originate in the manufactured part.
Weft and warp cross on alternating picks. Lengthwise teak grain bends round a single eye.
"""
import math,zlib,struct,functools,numpy as np
from pathlib import Path
def packet(name,data):
 return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data))
def silk(lin):
 g=np.round(255.*np.clip(1.055*np.maximum(0.,lin)**(1/2.4)-.055,0.,1.)).astype('uint8')
 h,w=g.shape
 bits=b''.join(b'\x00'+np.repeat(row,3).tobytes() for row in g)
 return b'\x89PNG\r\n\x1a\n'+packet(b'IHDR',struct.pack('>2I5B',w,h,8,2,0,0,0))+packet(b'IDAT',zlib.compress(bits,9))+packet(b'IEND',b'')
def texture_grid(w,h):
 return np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h)
@functools.lru_cache(None)
def bitmap(mat):
 pi=np.pi
 if mat=='Canvas':
  x,y=texture_grid(128,128)
  u,v=x*8+.037*np.sin(y*2*pi),y*8+.031*np.sin(x*4*pi+.83)
  a,b=np.sin(pi*u),np.sin(pi*v)
  # Alternating two-ply cotton, with a narrow groove between the strands.
  yarn=np.where(a*b>=0,abs(a)**.75,abs(b)**.75)
  warp=np.where(a*b>=0,np.cos(6*pi*u+1.5*np.sin(2*pi*v)),np.cos(6*pi*v-1.5*np.sin(2*pi*u)))
  val=.75+.221*yarn+.013*warp+.013*np.sin(x*6*pi+y*2*pi)
 elif mat=='QuarterSawn':
  u,v=texture_grid(256,128)
  eye=(np.sin(pi*(v-.31))**2*1.47+np.sin(pi*(u-.568))**2)
  phi=u+.006*np.sin(v*2*pi+.2)+.006*np.sin(v*4*pi+u*6*pi)+.025*np.exp(-eye*8.2)
  primary=2*pi*(phi*11+.26*np.sin(2*pi*phi*2)+.095*np.sin(v*2*pi+phi*2*pi))
  pores=2*pi*(phi*29+.35*np.cos(2*pi*(3*phi+v)))
  val=.965-.034*np.cos(primary)-.088*np.exp(8*(np.cos(primary+1.32)-1))-.048*np.exp(4.6*(np.cos(pores)-1))-.032*np.exp(-eye*36)
 else:raise ValueError(mat)
 return silk(val)
def material(label):
 return 'QuarterSawn'if label=='Teak'else 'Canvas' if label in ('Cloth','Tape')else None
def uv(name,v):
 x,y,z=v
 if name=='TeakPan':return ((x*.884-z*.651)/.214+.21,(y-.32*z)/.898+.51)
 if name in ('PortCheek','StarboardCheek'):
  return ((x*.85+z*.91)/.183+(.17 if name=='PortCheek'else .58),(y+x*.27)/.865+.49)
 if name=='Cushion':
  t=max(0.,.122-z)
  return (x*(1+t/.249)/.0215+.7,y*(1+t/.31)/.0215+.59)
 if name=='Tie':return ((y+.148)/.0148+.125,(x*.72-z-.225)/.0148)
 raise ValueError(name)

