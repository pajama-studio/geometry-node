from pathlib import Path
import re
p=Path('pilots.py');s=p.read_text()
s=re.sub(",colour=.*?code=([123])", "",s)
s=s.replace('''        pb.bone.color.palette='THEME04' if n.startswith('Left') else ('THEME01' if n.startswith('Right') else 'THEME09')''','')
def change(a,b,r):
    global s
    l=s.index(a)
    s=s[:l]+r+s[s.index(b,l):]
change("    return blend('Spine2','Neck'",'def arm(','''    if z<1.545:return blend('Spine2','Neck',ease((z-1.468)/.077))
    return blend('Neck','Head',ease((z-1.545)/.051))
def torso(m,p):
    # The smooth blank head, neck, chest and pelvis share the same edge flow.
    m.label='Trunk'
    rows=[
        (.858,0,.072,.052),(.871,.004,.121,.081),(.898,.008,.156,.104),
        (.934,.01,.172,.118),(.97,.008,.172,.118),(1.006,.005,.165,.113),
        (1.052,.001,.155,.106),(1.09,0,.151,.103),(1.126,0,.151,.103),
        (1.17,-.001,.157,.108),(1.219,-.003,.169,.117),(1.272,-.006,.18,.124),
        (1.33,-.008,.19,.13),(1.372,-.007,.193,.127),(1.41,-.003,.194,.119),
        (1.44,0,.183,.109),(1.462,0,.161,.096),(1.481,0,.122,.084),
        (1.496,0,.092,.073),(1.511,0,.073,.066),(1.53,.001,.061,.06),
        (1.548,.002,.057,.059),(1.558,-.001,.057,.061),
        (1.567,-.015,.06,.077),(1.578,-.021,.066,.091),(1.593,-.019,.072,.099),
        (1.615,-.012,.08,.108),(1.638,-.006,.086,.114),(1.66,-.003,.09,.117),
        (1.686,0,.092,.118),(1.708,.001,.092,.117),(1.73,.002,.089,.113),
        (1.751,.002,.082,.104),(1.769,.002,.072,.091),(1.783,.002,.057,.073),
        (1.793,.002,.039,.05),(1.798,.002,.022,.029),(1.8,.002,.009,.012)]
    m.loft([(z,0,y,rx,ry,'Graphite',.89 if z<1.49 else .98) for z,y,rx,ry in rows],28,w=spine_w)
''')
s=s.replace('    hot,dark,light=p.colour,p.shade,p.trim\n','').replace('The cut of the sleeve follows the shoulder. The top seam has more reach.','Distribute shoulder rotation through the deltoid.')
change("    m.label=n+' sleeve'",'    for name,(nodes,r) in hand_nodes(s).items():',"""    m.label=n+' arm'
    field=[(.139,.025),(.163,.059),(.19,.075),(.214,.079),(.236,.078),(.254,.076),
        (.282,.07),(.312,.066),(.348,.064),(.379,.061),(.411,.057),(.438,.053),
        (.456,.051),(.474,.049),(.491,.048),(.505,.048),(.519,.048),(.537,.05),
        (.557,.053),(.578,.054),(.599,.053),(.626,.05),(.651,.045),(.678,.04),
        (.698,.036),(.712,.034),(.725,.032),(.74,.031)]
    palm=[(.752,0,.031,.027),(.766,0,.034,.027),(.78,0,.039,.028),(.802,-.001,.044,.027),
        (.826,-.002,.048,.024),(.843,-.002,.047,.019),(.852,-.002,.04,.015),(.859,-.002,.03,.01)]
    profile=[(x*s,0,1.43,r*.94,r,'Graphite') for x,r in field]
    profile.extend((x*s,0,1.43+z,ry,rz,'Graphite',.84) for x,z,ry,rz in palm)
    m.loft(profile,16,'x',.97,w=aw)
""")
s=s.replace("mats.append('Denim' if t<.91 or 1.1<=t<1.89 else 'Ink')","mats.append('Graphite')").replace('n=side(s);hot=p.colour','n=side(s)')
s=s.replace("        return blend(n+'Foot',n+'Leg',ease((z-.101)/.115))","        if z>.116:return blend(n+'Foot',n+'Leg',ease((z-.105)/.108))\n        return blend(n+'Foot',n+'ToeBase',ease((-y-.112)/.05))")
change("    m.label=n+' trousers'",'        (.231,',"""    m.label=n+' shoe'
    rows=[
        (.132,0,.048,.061),(.145,.001,.045,.055),(.16,.002,.045,.053),
        (.183,.004,.046,.054),(.207,.006,.049,.057),
""")
s=re.sub(",'(?:Ink|Chalk|Midnight|Denim)'\\)",")",s)
change("    m.loft([(z,.099*s",'def build(index):',"""    def shoe(v):
        x,y,z=v
        t=clamp((-y-.137)/.067)
        return ((.099+x)*s,y,z+.014*t*t)
    boot=[(0,-.058,.055,.131),(.006,-.058,.061,.137),(.015,-.058,.063,.14),
        (.032,-.058,.063,.14),(.046,-.057,.061,.138),(.058,-.054,.059,.132),
        (.07,-.046,.057,.12),(.082,-.032,.055,.105),(.094,-.018,.054,.09),
        (.106,-.01,.052,.079),(.118,-.004,.05,.069)]
    m.loft([(z,0,y,rx,ry,'Graphite',.73+.23*ease(z/.17)) for z,y,rx,ry in boot+rows],20,w=lw,rotate=shoe)
""")
s=s.replace('torso(m,p);helmet(m,p)','torso(m,p)')
p.write_text(s)
p=Path('validate_rig.py');p.write_text(p.read_text().replace('torso(labels,p);helmet(labels,p)','torso(labels,p)'))
p=Path("common.py")
s=p.read_text()
s=s[:s.index('colors={')]+"""colors={
 'Graphite':'686868','White':'f3f3f3','Plane':'eaeaea','Measure':'b4b4b4','Mark':'676767',
 'Chalk':'f3f3f3','Cloud':'eaeaea','Milk':'ffffff','Canvas':'e9e9e9','Ash':'b8b8b8','Line':'dadada',
 'Ink':'4b4b4b','Midnight':'666666','Denim':'727272','Gunmetal':'626262','Pen':'8c8c8c',
 'Floor':'eeeeee','Void':'656565','Fog':'cecece','Shadow':'d3d3d3',
 'Grid':'d3d3d3','Deep':'535353','Edge':'bebebe','Board':'626262'
}
"""+s[s.index('def material('):]
s=s[:s.index("    if key=='Glass':")]+s[s.index('    return m\ndef reset('):]
s=s.replace('(.76,.87,1.,1.)','(1.,1.,1.,1.)').replace('(.114,.165,.212,1)','(.45,.45,.45,1)').replace('d.color=col','d.color=(1.,1.,1.)')
p.write_text(s)
