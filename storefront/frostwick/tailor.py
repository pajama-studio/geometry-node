from pathlib import Path
p=Path('crew.py');s=(Path('../juniper/crew.py').read_text().replace('from studio import *','from toys import *').replace('Original railway workers','Winter toy makers').replace('Rail jacket','Painter coat').replace('Porter stool','Workshop stool'))
s=s.replace('Heather=\'364A73\'','Heather=\'257566\'').replace('SilverCurl=\'D0BCA0\'','SilverCurl=\'C8773F\'').replace('SmokeCurl=\'958976\'','SmokeCurl=\'8F4628\'').replace("ApronJL='466979'","ApronJL='743C36'").replace("Sleeve='F5DDAC'","Sleeve='A3BEB3'")
s=s.replace('1.508,-.29,.094,-.057','1.514,.204,.215,-.083').replace('1.238,.063,.401,-.021','1.235,-.132,.49,.045')
s=s[:s.index('            with b.at(0,0,.093')]+'''            with b.at(0,.026,.1,az=.11,rx=-.087):
                form(b,'Dusk',[(-.046,.196,.19),(.016,.229,.224),(.092,.238,.213),(.163,.196,.16,.023),(.229,.124,.11,.079),(.259,.036,.039,.118)])
                form(b,'Redcoat',[(-.017,.226,.218),(.009,.243,.237),(.058,.239,.236),(.082,.229,.21)])
                hem(b,'Milk',.02,.244,.236,.011)
                b.oval('Shell',0,.124,.25,.078,.073,.066,13)
'''+s[s.index('            for s in (-1,1):\n                torus'):].replace('torus(b,','torus(b,')
s=s[:s.index('def cap')]+'''def cap(b):
    form(b,'Redcoat',[(.046,.187,.188),(.085,.235,.228),(.159,.225,.219,.008),(.23,.179,.161,.012,-.027),(.306,.06,.08,.036,-.102),(.32,.04,.035,.055,-.135)])
    form(b,'Shell',[(.034,.222,.214),(.05,.236,.233),(.114,.241,.234),(.135,.226,.226)])
    for i in range(26):
        with b.at(az=i*TAU/26):
            b.rod('Milk',(0,-.23,.056),(0,-.233,.113),.01,7)
    b.oval('Holly',-.132,.054,.33,.081,.082,.077,16)
    star(b,.001,-.24,.081,.063,'Gold')
'''+s[s.index('def shoe'):]
s=s.replace('(.427,-.094,1.155)','(.378,-.185,1.026)').replace('(.447,-.157,1.454)','(.399,-.444,1.175)').replace('(-.192,-.21,.933)','(.01,-.782,.62)').replace('(.09,-.98,-.25)','(-.11,-.62,-.79)').replace("-.382,-.476,1.009","-.391,-.499,.946").replace('-.343,-.157,1.02','-.345,-.169,.955')
s=s.replace("            b.pipe('Hide'", "            b.pipe('Cranberry'")
s=s[:s.index("            b.rod('Gold',(-.178")]+'''            form(b,'Poppy',[(1.187,.136,.151,-.017),(1.226,.176,.164,-.025),(1.282,.171,.161,-.022),(1.324,.122,.102,-.012)])
            b.pipe('Redcoat',[(.138,-.046,1.256),(.135,-.147,1.151),(.081,-.17,1.021),(.139,-.191,.952)],.041)
            for i in range(4):
                x=.139+.017*(i-2)
                b.rod('Gold',(x,-.19,.957),(x+.017,-.19,.894+i*.003),.005)
            b.box('Biscuit',0,-.145,.831,.215,.037,.168,-.016)
            for i in range(3):
                b.oval(['Redcoat','Holly','Gold'][i],.062*(i-1),-.165,.829+.018*i,.016,.009,.018,9)
'''+s[s.index("    else:\n        with b.section('Braces"):]
s=s[:s.index('        with b.at(*GRIPS')]+'''        with b.at(*GRIPS[0]),b.section('Wet paint'):
            b.rod('Saddle',(-.181,0,0),(.181,0,0),.0135,22)
            for s in (-1,1):
                b.pipe('Brass',[(.162*s,0,0),(.174*s,0,-.042),(.173*s,0,-.192),(.119*s,0,-.222)],.009,10)
            with b.at(0,0,-.411):paintcan(b)
    else:
        with b.section('Toy inspection'):
            b.rod('Ash',(-.35,-.579,.846),(.35,-.579,.846),.01452,20)
            with b.at(0,-.579,.846,rx=.08):
                b.box('Birch',0,0,-.025,.402,.21,.037,-.009)
                with b.at(.013,0,-.008,matrix=Matrix.Translation((.01,0,-.008))@Matrix.Diagonal((.753,.753,.753,1))):blocktoy(b)
                for x in (-.155,.155):b.box('Gold',x,0,-.031,.024,.215,.036,-.004)
    return b
'''+s[s.index('def stool'):]
p.write_text(s)
