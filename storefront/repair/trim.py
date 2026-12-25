"""Final back-view adjustments for the Market Day and Lakeside Life revisions."""
from pathlib import Path
import re
D=Path(__file__).resolve().parents[1]/'revisions'
for module,minor in [('LL',0),('MD',0),('MX',1)]:
    folder=D/module
    old=f'1.{minor}.1';new=f'1.{minor}.2'
    for f in folder.iterdir():
        if f.suffix not in ('.py','.md','.js','.cjs','.txt','.html'):continue
        text=f.read_text()
        # Match filenames too. The dot that begins .zip is not a version digit.
        now=re.sub(r'(?<![0-9.])'+re.escape(old)+r'(?![0-9]|\.[0-9])',new,text)
        now=re.sub(r"('version':\s*\(1,\s*"+str(minor)+r",\s*)1\)",r'\g<1>2)',now)
        now=now.replace('Hall Square has 960,880 placed triangles and Open Street has 963,950','Hall Square and Open Street each have about 0.96 million placed triangles')
        now=now.replace('4,227,854 triangles','about 4.23 million triangles').replace('4,813,746 triangles','about 4.82 million triangles')
        if now!=text:f.write_text(now)
    if module in ('MD','MX'):
        f=folder/'cast.py';s=f.read_text()
        s=s.replace('(.86,.101,.119,-step,-.035*s)','(.792,.085,.086,-step,-.042*s) if j==1 else (.86,.101,.119,-step,-.035*s)')
        s=s.replace('(.792,.085,.086,-step,-.042*s) if j==1 else (.792,.085,.086,-step,-.042*s) if j==1 else','(.792,.085,.086,-step,-.042*s) if j==1 else')
        f.write_text(s)
    if module=='MX':
        f=folder/'newcast.py';s=f.read_text()
        s=s.replace('(s*.161,.019,1.258),(s*.136,.133,1.138),(s*.081,.173,.931)',"""(s*.161,.019,1.258),(s*.139,.105,1.218),(s*.128,.143,1.176),
                      (s*.113,.166,1.112),(s*.104,.169,1.056),(s*.094,.169,1.011),(s*.081,.181,.934)""")
        s=s.replace('(s*.161,.02,1.257),(s*.124,.144,1.103),(s*.083,.166,.889)',"""(s*.161,.02,1.257),
                      (s*.128,.099,1.203),(s*.117,.136,1.15),(s*.11,.154,1.076),
                      (s*.092,.151,.966),(s*.083,.158,.878)""")
        f.write_text(s)
    if module=='LL':
        f=folder/'townspeople.py';s=f.read_text()
        s=s.replace('(.149*s,.041,1.259),(.133*s,.124,1.171),(.118*s,.151,.818)',"""(.149*s,.041,1.259),
                    (.139*s,.096,1.216),(.133*s,.133,1.171),(.124*s,.151,1.082),
                    (.114*s,.15,.98),(.108*s,.148,.916),(.107*s,.169,.857),(.107*s,.172,.829)""")
        s=s.replace("""[(-.174,.055,1.244),(-.139,-.106,1.231),(-.043,-.176,1.114),(.192,-.167,.827),(.19,.12,.786),(-.077,.144,1.174),(-.174,.055,1.244)]""","""[(-.157,.052,1.277),(-.153,-.05,1.274),(-.118,-.128,1.221),
                (-.063,-.178,1.14),(.005,-.196,1.066),(.09,-.17,.97),(.164,-.156,.881),
                (.21,-.079,.83),(.241,-.009,.814),(.221,.114,.803),(.145,.17,.867),
                (.084,.159,.953),(.007,.184,1.046),(-.064,.17,1.132),(-.111,.133,1.201),
                (-.157,.052,1.277)]""")
        f.write_text(s)

