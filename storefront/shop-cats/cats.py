"""Shop Cats. Parameter book for one hundred made-to-fit miniature cats.
Construction units are centimetres. Scene, edit bones, and transfers use metres.
"""
from math import *
import os,json,sys
from dataclasses import dataclass,asdict
from pathlib import Path
from types import SimpleNamespace
D=Path(__file__).resolve().parent
W=Path(os.environ['W']);K=Path(os.environ['K']);F=Path(os.environ['F'])
OUT=Path(os.environ['OUT']);V=Path(os.environ['V']);M=Path(os.environ['M'])
for p in [W/'meta',W/'proof',W/'art',W/'thumbs',W/'check',W/'cache',W/'temp']:p.mkdir(exist_ok=True,parents=True)
NAMES="""Pip Marmalade Hob Nutmeg Toffee Finch Biscuit Gingersnap Maple Pepper
Boots Domino Olive Button Nori Tilly Pocket Fig Tux Soot
Misty Pebble Skip Smoke Nickel Dew Otis Penny Mouse Ripple
Patches Miso Poppy Apricot Bean Dottie Paintbox Salsa Tango Chutney
Mochi Cocoa Latte Waffle Brew Toast Almond Taro Chai Truffle
Blue Fern Juniper Basil Mint Drift Moss Bramble Robin Oat
Moon Rice Cloud Daisy Sugar Milk Cotton Snowdrop Chalk Pearl
Cinder Ink Onyx Plum Velvet Kettle Nightcap Coal Sable Liquorice
Freckle Pickle Wren Smudge Blot Jasper Dot Dash Honey Boba
Saffron Marbles Rusty Floss Crumb Cedar Clover Sprout Pumpkin Butterscotch""".split()
FAMILIES=['Marmalade','Tuxedo','Silver tabby','Calico','Point','Blue smoke','Van','Midnight','Spotted','Patch tabby']
BUILDS=['Round','Rangy','Plush','Petite','Cobby','Lithe','Kitten','Stocky','Longhair','Classic']
# Bone lengths, chest width, face width, face height, ear height, ear width, ear splay,
# tail length and thickness, eye radius and cheek fullness.
BASE=[
(1,1.02,1.02,.99,1,1,.14,1,1.09,1.04,1.14),
(1.125,.85,.93,1.06,1.23,1.04,.0,1.13,.79,.93,.88),
(.98,1.115,1.1,1.045,.93,1.13,.34,.94,1.4,1.09,1.35),
(.9,.91,.955,.94,1.03,.93,.17,.83,.82,1.075,.96),
(.9,1.13,1.1,.96,.77,1.05,.44,.66,1.25,.93,1.27),
(1.07,.94,.95,1.02,1.1,.89,-.035,1.17,.83,.985,.85),
(.79,.865,1.02,1.03,1.015,1.0,.12,.72,.89,1.18,1.15),
(1.055,1.1,1.07,1.0,.88,1.11,.29,.865,1.18,.96,1.31),
(1.025,1.08,1.09,1.14,1.17,1.08,.26,1.05,1.48,.985,1.39),
(1,.94,.99,1.02,1.045,.94,.08,.99,.99,1.03,1.)]
COATS=[
"e68c43 a64724 fff2d6 f4b958", "37383e 25242c fff6e7 68626a","a5a3a1 43424b f6f0dd d9c7ae","f7eddb 353139 fff9e4 e58843","eed5b5 664236 fff2e0 b88a61",
"81919c 475367 efefea bdc9ca","f9f3e7 bc6734 fff6e6 e49253", "37343d 211f27 978278 625873","deaf78 653b2e ffeece b7783c","cd713c 5b3933 fcecd6 eca654"]
EYES='83aba0 92b787 dbaf54 b9c178 7ab9cf c4954d 7dafa5 9dbb63 6eb5b4 d58a4f'.split()
TAPES='247875 ac3f30 dca43a 486a88 7b334b c35a36 395a51 487c7a 7d7183 bb673f'.split()
NOSES='c8665a ca7377 b8726b 7a444a b65854 c47563 533537 e09283 95514a e48277'.split()
TRINKETS=['Fish','Milk bell','Star','Letter','Daisy']
SHOPS=['Bakehouse','Record shop','Bookbinder','Paint shop','Tea room','Florist','Wash house','Clock shop','Toy shop','Sweet shop']
FRAMESETS=['Double take','Window watch','Counter walk','Arrive','Take a seat','Sitting','Back to work','Make biscuits','Ear to the door','Morning bow','Box inspection','Paper chase']
def toned(hexcode,j,k):
    if j==0:return hexcode
    v=[int(hexcode[i:i+2],16) for i in (0,2,4)]
    gain=[1,.87,1.13,.99,.8,1.055,.965,1.19,.94,1.08][j]
    return ''.join(f'{min(255,max(12,round((val*gain if k!=2 else val)+([5,2,-4][i])*cos(j*1.56+k)+[1,5,6][i]*sin((j+k)*.83)))):02x}' for i,val in enumerate(v))
def profile(i):
    assert 1<=i<=100
    f,j=divmod(i-1,10);b=(j*7+f*3)%10
    h,w,fw,fh,eh,ew,lean,tl,tw,er,ch=BASE[b]
    ph=(f*2.325+j*.9)
    v=0 if i==1 else 1
    h*=1+v*.028*sin(ph*3.2);w*=1+v*.045*cos(ph*2.3)
    fw*=1+v*.037*sin(ph*1.9);fh*=1+v*.03*cos(ph)
    tl*=1+v*.082*sin(ph);tw*=1+v*.067*sin(ph*1.39)
    ew*=1+v*.047*cos(ph*.49);eh*=1+v*.062*cos(ph*1.49);lean+=v*.13*sin(ph*2.47)
    er*=1+v*.036*sin(ph*2);ch*=1+v*.045*sin(ph*1.61)
    # Match body scale to stature but preserve a kitten's proportionally larger head.
    length=1+(h-1)*.68
    X=11.35*fw;Y=9.56*(.9+.1*fh);Z=10.12*fh
    mid=(0,-19.23*length,22.3*h+9.92)
    tint=[toned(c,j,k) for k,c in enumerate(COATS[f].split())]
    if f==6 and j%3==1:tint[1]='43505b'
    if f==3 and j%3==2:tint[1]='65524a'
    if f==4 and j%3==0:tint[1]='534041'
    if f==7 and j%3==1:tint[:2]=['49474b','262528']
    eye=EYES[[0,4,3,2,6,5,7,1,9,8][(f+j*3)%10]] if f!=4 else ['60aacb','76bfd1','749fb9'][j%3]
    tape=TAPES[(j*3+f*7)%10]
    colors=tint+[eye,tape,NOSES[(2*j+f)%10]]
    title=NAMES[i-1]
    return SimpleNamespace(i=i,f=f,j=j,b=b,name=title,code=f'{i:03d}',label=f'{i:03d}-{title}',shop=SHOPS[f],family=FAMILIES[f],build=BUILDS[b],ph=ph,
       h=h,w=w,L=length,X=X,Y=Y,Z=Z,mid=mid,eh=eh,ew=ew,lean=lean,tl=tl,tw=tw,er=er,ch=ch,
       charm=(j*3+f)%5,colors=colors,blink=(i*7)%13,stripe=(i*3)%7,tilt=.95+v*.27*sin(ph),sway=1+.23*sin(ph*1.725),
       pace=.86+.14*h,turn=(-1 if (f+j)%2 else 1),eye_gap=4.48*fw+.2*sin(ph),eye_level=.12+.35*sin(ph*2.15))
def measure(p):
    return dict(id=p.code,name=p.name,label=p.label,shop=p.shop,build=p.build,coat=p.family,tag=TRINKETS[p.charm],colors=['#'+q for q in p.colors],centre=[round(x*.01,6) for x in p.mid],length=p.L,stature=p.h)
def mix(a,b,t):return a+(b-a)*t
def safe(x):return max(0,min(1,x))
def ease(t):return t*t*(3-2*t)
def S(a,b,x):return ease(safe((x-a)/(b-a)))
def lr(s):return '.L' if s>0 else '.R'
def put(path,data):path.parent.mkdir(exist_ok=True,parents=True);path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':
 assert len(set(NAMES))==100
 put(W/'cats.json',[measure(profile(n+1)) for n in range(100)])

