# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Pajama Miniatures. Shared by the native builder and the release tools.
from math import radians, sin, cos
import re
from collections import namedtuple

TownStep=namedtuple('TownStep','code x y yaw z plot zone')
PRIMARY='LL1-M0I0R0-B1G0P3-V0T0F0'
SECOND='LL1-R1B3-G0I2'
BEARINGS=('South','East','North','West')
PITCH=39
OMIT=((0,0),(27,0),(27,27),(0,27))
STREET_SIZES={'Street-3x6':(3,6),'Junction-6x6':(6,6)}

def parse_layout(text):
    code=text.strip().upper()
    if not code.startswith('LL1-'):raise ValueError('Start a town code with LL1-')
    rows=code[4:].split('-')
    if not 1<=len(rows)<=3 or len(set(map(len,rows)))!=1:
        raise ValueError('Use one to three equal rows, south first')
    if not all(re.fullmatch('(?:[GRPBVMFTI][0-3]){1,3}',s) for s in rows):
        raise ValueError('Use one to three district pairs per row, e.g. LL1-R0G1')
    return [[(s[i],int(s[i+1])) for i in range(0,len(s),2)] for s in rows]

def compose(text,recipes,people=(),no_people=False,traffic=True):
    roads=set()
    steps=[]
    for j,row in enumerate(parse_layout(text)):
        for i,(ch,q) in enumerate(row):
            dx,dy=OMIT[q]
            dx+=PITCH*i
            dy+=PITCH*j
            label=chr(65+i)+str(1+j)+' '+ch+str(q)
            for key,x,y,a,z,zone in recipes[ch]:
                if no_people and key in people:continue
                if not traffic and zone=='Traffic':continue
                u,v=((x,y),(-y,x),(-x,-y),(y,-x))[q]
                u+=dx
                v+=dy
                d=a+q*90
                if key in STREET_SIZES:
                    w,h=STREET_SIZES[key]
                    t=radians(d)
                    centre=(key,round(2*u+w*cos(t)-h*sin(t)),round(2*v+h*cos(t)+w*sin(t)))
                    if centre in roads:continue
                    roads.add(centre)
                steps.append(TownStep(key,u,v,d,z,label,zone))
    return steps
