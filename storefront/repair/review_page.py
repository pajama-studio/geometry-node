"""Render a local evidence index. References are resolved against the final files."""
import html,json,os,re,sys,shutil,hashlib
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import quote,unquote
from PIL import Image,ImageOps
R=Path(os.environ['R'])
F=R/'Final'
D=Path(os.environ['D'])
doc=json.loads((R/'Quality-summary.json').read_text())
counts=doc['counts']
rpath=Path(__file__).resolve().parent
out=R/'Review'/'Cards';out.mkdir(exist_ok=True)
pictures={}
def h(x):return html.escape(str(x),quote=True)
def reference(path):
    p=R/path
    if not p.exists():raise ValueError(str(p))
    return quote(str(p.relative_to(R)),safe='-._/')
def link(name,item,css=''):
    return '<a class="'+css+'" href="'+reference(item)+'">'+h(name)+'</a>'
def image(path,label,style='',size=960):
    f=R/path
    key=hashlib.sha256((str(f.relative_to(R))+str(size)).encode()).hexdigest()[:15]
    t=out/(key+'.jpg')
    with Image.open(f)as im:
        w,h0=im.size
        if not t.exists() or t.stat().st_mtime < f.stat().st_mtime:
            aim=ImageOps.exif_transpose(im).convert('RGB')
            aim.thumbnail((size,int(size*1.5)),Image.Resampling.LANCZOS)
            aim.save(t,quality=92,subsampling=0,optimize=True)
    pictures[str(t.relative_to(R))]=str(f.relative_to(R))
    return f'<a class="photo {style}" href="{reference(path)}"><img alt="{h(label)}" width="{w}" height="{h0}" src="{reference(t)}"><span>{h(label)}</span></a>'
def oldcase(label):return json.loads((F/'Reports'/(label+'.json')).read_text())
def read(path):return json.loads((R/path).read_text())
def stage(k):return next(row for row in doc['editions'] if row['code']==k)
tips={
'RT':'重建了 24 个人物的裤装，其中 16 位是坐姿。袖口和手掌分别检查。七处搭在腿上的手与布面间隔约 0.13 至 0.15 毫米。画笔、美术架、沙发和道具也重新检查。',
'LL':'检查八处建筑、两套街区与 24 个人物。修正了袖筒、肘弯、拎包侧的背带和蝴蝶结。留意人物背面、前台摆件及可拆楼层。',
'MX':'完整市集版，256 件。修正上衣背面、工作裙和围裙交叉带。咖啡师的杯盘与手一起复核。八个人里包含初版的四人。',
'MD':'保留旧用户能直接打开的 47 件版。四人的肘弯和取物姿态与扩充版一起检查。榨汁机前的桶和秤旁的砝码是独立落地的物件。',
'QB':'八种完整建筑，两个街区排布。对檐口、窗扇、屋面泛水、带窗背门、楼上陈设和工作台逐件检查。直售版含美术许可和完整旧店铺。屋顶小窗及装饰横窗部分有内衬。',
'Q1':'历史单店版，供兼容与复查。合并转角模块时保留门框的磨损位置，统一鞋底与石板高度。Blender 3.6.4 与 5.0.1 各测九组参数。另测重复延长后的八条拼缝。此版本已随街区版提供。',
'QF':'免费渡口样品。补齐灯具、班次牌、旗座、票据、书本和连接处。保留独立原生文件、GLB 和 16 张不同方向的透明精灵图。',
'QH':'在修正后的街区 A 上重新布置黄昏光照。四台相机，246 组装配。顶点、索引、材质槽分配与世界变换的几何摘要和日景一致。仅提供 Blender 文件。'}
art={'RT':'RT/Listing/Media/12-Conversations.jpg','LL':'Final/LL/Listing/Media/12-All-24-characters.jpg','MX':'Final/MX/Listing/Media/12-People.jpg','MD':'Final/MD/Listing/Media/19-Hands-at-work.jpg','QB':'Final/QB/Listing/Media/01-Block-A.png','Q1':'Final/Q1/Listing/Media/08-Jules.png','QF':'Final/Bonus/Quayside/Studio/Ferry-Front.png','QH':'Final/Bonus/Quayside/Studio/Evening-verified.png'}
nav=''
for a in doc['editions']:
    nav+=f'<a href="#{a["code"]}">{h(a["title"])}</a>'
m=[]
for key,title in [('distinct_cast','位不同人物'),('glb','个 GLB 文件'),('blend','个 Blender 文件'),('guide_links','处本地引用')]:
    m.append(f'<div><strong>{counts[key]:,}</strong><span>{title}</span></div>')
knee=image('Review/Knee.jpg','坐姿膝盖，同机位对照。左边为旧下载，右边为修正版。','hero',1970)
closeups=''.join(image('Review/'+p+'.jpg',t) for p,t in [('Front','膝盖正面'),('Rear','膝窝和座面'),('Sleeve','肘弯与袖口')])
views=''.join([image('Review/new/Balcony.png','阳台玻璃、窗帘和二楼陈设'),image('Review/new/Upstairs.png','取下屋顶后的同一房间'),image('Review/new/Flashing.png','斜脊、金属收边与屋顶小窗'),image('Final/Bonus/Quayside/Studio/Ferry-Inside.png','渡口票亭内侧与售票台')])
rows=''
for item in doc['editions']:
    k=item['code']
    if item['contact_items']:
        rows+='<tr><td>'+h(item['title'])+'</td><td>'+str(item['contact_items'])+'</td><td>'+str(item['flagged_before'])+'</td><td>'+str(item['flagged_after'])+'</td></tr>'
ed=''
for item in doc['editions']:
    k=item['code'];folder=Path(item['zip']).parent
    title=h(item['title']);label=h(item['edition'])
    cover=image(art[k],item['title']+' · 实际渲染','cover',870)
    files=link('修正版 ZIP',item['zip'],'green')+link('打开说明',item['guide'])
    reports=link('包内清单',item['archive_report'])+link('重开记录',item['blender_report'])
    if item['contact_items']:reports+=link('原生网格',item['form_report'])
    if k in ('Q1','QB'):
        reports+=link('鞋底复测','Final/Reports/after-'+k+'-support.json')
        if k=='QB':reports+=link('窗景复测','Final/QB/Verification/window-report.json')
    if k in ('QF','QH'):reports+=link('原生记录','Final/Reports/after-'+k+'-solid.json')
    if k=='QF':reports+=link('透明精灵图','Final/Bonus/Quayside/Studio/Sprite-check.json')
    if k in ('RT','LL','MX','MD','QB','Q1'):
        base=folder if k!='QB'else folder.parent
        reports+=link('商品资料',base/'Listing/Listing-EN.md')
    cast=''
    if item['portraits']:
        panels=''.join(image(p,'人物正反面 · 第 '+str(i+1)+' 页') for i,p in enumerate(item['portraits']))
        cast=f'<details><summary>正反面检查图，共 {len(item["portraits"])} 页</summary><div class="panels">{panels}</div></details>'
    ed+=f'''<article id="{k}">
    <div class="record">{cover}<div>
    <p class="tag">{label} &nbsp; / &nbsp; {item["files"]:,} 个文件 · {item["blend"]} BLEND · {item["glb"]} GLB</p>
    <h3>{title}</h3><p>{h(tips[k])}</p>
    <nav>{files}<span>{item["bytes"]/1048576:.2f} MiB</span></nav>
    <div class="refs">{reports}</div>
    <p class="hash">SHA-256 &nbsp; {item["sha256"]}</p>
    </div></div>{cast}</article>'''
from streets import inspect as inspect_street
combined=inspect_street(R)
boundary=Path('Final/Reports/Shared-streets')
street_photos=image(boundary/'MD-Shared-street.png','原版市集与船模街，共用中间一条路')+image(boundary/'MX-Street-joint.png','扩充版市集与船模街的路口接缝')
street_reports=''.join(link(label,boundary/(nm+'.json'))for nm,label in [('Junctions','八种互拼结果'),('MD-East-append','原版市集追加'),('MX-East-append','扩充版追加'),('LL-Shared-street','生活街区两套组合')])
allchecks=link('汇总数据','Quality-summary.json')+link('八个 ZIP 的 SHA-256','Replacement-files.sha256')+link('回归检查手册','Checks/QA.md')+link('手掌与膝面实测','Reports/fitted-rests.json')+link('托船双手实测','Final/Reports/Quayside-contacts.json')
a=read('Final/Reports/before-QB-solid.json')['totals'];b=read('Final/Reports/after-QB-solid.json')['totals']
w=read('Final/QB/Verification/window-report.json')['06-Blue-Rowhouse']['blend']['through_panes']
rays='、'.join(str(p['visible_upper_furnishing_hits'])for p in w if 'visible_upper_furnishing_hits'in p)
corner=[read('Final/Reports/'+when+'-Q1-parts.json')['C6-Corner']['contact_groups'] for when in ('before','after')]
kiosk=[read('Final/Reports/'+when+'-QF-parts.json')['Ferry-Stop']['contact_groups'] for when in ('before','after')]
page=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>微缩模型旧版复查 · Pajama Miniatures</title>
<style>
*{{box-sizing:border-box}}body{{margin:auto;width:92%;max-width:1190px;background:#f8f5ee;color:#1f4038;font-family:"Avenir Next","PingFang SC","Microsoft YaHei",sans-serif;line-height:1.7}}
header,footer{{padding:22px 0;display:flex;align-items:center;justify-content:space-between;gap:18px;border-bottom:2px solid #23463e}}
h1,h2,h3,p{{margin:0}}h1{{font-size:clamp(34px,5vw,58px);letter-spacing:-.05em;line-height:1.23;margin:24px 0 12px}}h2{{font-size:clamp(25px,3vw,32px);margin:34px 0 12px}}h3{{font-family:Georgia,'PingFang SC',serif;font-size:clamp(24px,2.5vw,34px);line-height:1.25;margin:6px 0 12px}}
a{{color:#1f4038;text-decoration-thickness:1px;text-underline-offset:4px}}a:hover{{color:#863818}}.tag{{font-size:13px;color:#883f27;font-weight:700;letter-spacing:.07em}}.intro{{max-width:70ch;margin:16px 0}}.hash{{font-size:11px;color:#546862;margin-top:12px;overflow-wrap:anywhere;font-family:ui-monospace,monospace}}
.metrics,.three,.four,.panels{{display:grid;gap:14px;margin:18px 0}}.metrics{{grid-template-columns:repeat(4,1fr);padding:17px 0;border-block:1px solid #bab9ac}}.metrics div{{display:flex;gap:13px;align-items:baseline}}.metrics strong{{font-family:Georgia,serif;font-size:39px;line-height:1.2}}.three{{grid-template-columns:repeat(3,1fr)}}.four,.panels{{grid-template-columns:repeat(2,1fr)}}
nav,.refs{{display:flex;gap:12px 18px;align-items:center;flex-wrap:wrap;margin:12px 0}}nav.quick{{font-size:15px;padding-bottom:14px;border-bottom:1px solid #b6b3a8}}.refs{{font-size:14px}}.green{{background:#1f4038;color:#fffdf9;text-decoration:none;border:1px solid #1f4038;border-radius:6px;padding:6px 15px}}.green:hover{{color:white;background:#36695b}}
.photo{{color:#476056;text-decoration:none;display:block;font-size:14px;min-width:0}}.photo img{{display:block;height:auto;width:100%;background:#ece6d7;margin-bottom:7px;object-fit:contain}}.four img{{aspect-ratio:4/3;height:auto;max-height:435px;background:#eee9dd}}.cover img{{max-height:356px;max-width:100%;object-fit:contain;background:transparent}}.cover span{{display:none}}
table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}th,td{{border-bottom:1px solid #c1c1b7;padding:9px 13px;text-align:right}}th:first-child,td:first-child{{padding-left:0;text-align:left}}th{{background:#e7ebde}}tfoot td{{font-weight:750}}.small{{font-size:14px;color:#475e57;max-width:90ch;margin:12px 0}}
article{{border-top:1px solid #bdc3b8;padding:30px 0;scroll-margin-top:18px}}.record{{display:grid;grid-template-columns:minmax(0,41%) minmax(0,1fr);align-items:center;gap:4%}}.record>div{{min-width:0}}details{{margin-top:16px}}summary{{font-weight:700;cursor:pointer}}footer{{font-size:14px;align-items:baseline;border-top:2px solid #23463e;border-bottom:0;margin:10px 0 25px}}
@media(max-width:790px){{.metrics{{grid-template-columns:repeat(2,1fr)}}.metrics strong{{font-size:31px}}.record,.three,.panels,.four{{grid-template-columns:1fr;gap:16px}}.cover img{{max-height:300px}}th,td{{font-size:13px;padding:7px 4px}}header{{font-size:13px}}.metrics div{{display:block}}.metrics span{{display:block;font-size:14px}}.four img{{aspect-ratio:auto}}}}
</style><body><header id="top"><b class="tag">PAJAMA MINIATURES</b><span>内部复查　·　原包保留　·　未替换线上文件</span></header>
<h1>旧版模型复查与修正</h1><p class="intro">从咨询室里的一处膝盖接缝开始，逐项检查六个历史版本和两个附加下载。下面只列通过复测的最新本地文件。人物为原有静态模型，新售的 Town at Work 独立验证。</p>
<div class="metrics">{''.join(m)}</div>
<p class="small">人数按人物身份去重，文件数含版本之间的重复。街区含旧店铺，市集扩充版含初版人物。这里的八个下载并非八件新增商品。</p>
<nav class="quick"><a href="#characters">人物</a><a href="#structure">房屋和街具</a><a href="#join">跨包连接</a><a href="#downloads">全部下载</a><a href="#records">复测范围</a></nav>
<h2 id="characters">布料跟着腿弯曲</h2>{knee}<div class="three">{closeups}</div>
<p>原版坐姿膝盖由两段相交的裤腿拼成。修正版从裤脚、膝盖到臀部连续成形。相机、光照和观察方向保持一致。检查手掌与膝面的同时，也从背面看袖带、腰带、头发和衣摆。</p>
<h2>从原始网格回查</h2><table><thead><tr><th>目录</th><th>条目数</th><th>原本未通过</th><th>复测未通过</th></tr></thead><tbody>{rows}</tbody>
<tfoot><tr><td>合计</td><td>{counts['contact_items']:,}</td><td>{counts['flagged_before']}</td><td>{counts['flagged_after']}</td></tr></tfoot></table>
<p class="small">这里只统计采用统一目录结构的四版。一个条目有多个问题也只计一次。人物测试检查手掌、袖筒、裤装的连续性和单个表面内部的非相邻三角面相交。道具按实际用途检查，秤砣、玻璃内的水、活动积木和一组画笔可以彼此分离。</p>
<h2 id="structure">从屋脊看到窗帘后面</h2><div class="four">{views}</div>
<p>对三扇阳台窗，从同一机位透过玻璃采样。Blender 与回导 GLB 中分别有 {rays} 条视线到达二楼陈设。两种街区排布均覆盖 225 个地面格，104 格道路连通，四个路口接合。</p>
<p class="intro">街区原生模块库内，面积过小的三角面由 {a["flat"]:,} 个降至 {b["flat"]}，单一连通表面内的异常相交对由 {a["folds"]:,} 降至 {b["folds"]}。门口单独落地的花盆仍可分开使用。转角件的接触组数由 {corner[0]} 个变为 {corner[1]} 个，渡口小屋由 {kiosk[0]} 个变为 {kiosk[1]} 个。</p>
<p class="small">接触组数用来定位离开支撑物的零件，不能单凭这个数字判断是否有缺陷。检查还包括材料分界、不同高度的玻璃和窗扇、地面射线及渲染画面。薄玻璃、布帘、旗面和展示地面允许开放边界。</p>
<h2 id="join">两块街区共用一条路</h2>
<div class="panels">{street_photos}</div>
<p>从修正版 ZIP 中提取场景，实测 {combined['tested']} 种拼法。船模街分别接上初版市集的两套布局、扩充市集的四套布局。生活街区的车站区又分别接到船模街和初版市集。两版市集里有重复布局。</p>
<p class="intro">把东边街区沿 X 轴移 39 米，省去它西侧的 13 件路面，留下西边街区原有的路。每次拼好后覆盖 84 × 45 米，共 420 格，178 格道路连通。共核验 {combined['total_sample_pairs']:,} 对高程采样，通车部分最大高度差 {combined['worst_absolute_road_step_mm']:.1f} 毫米。路缘与人行道之间保留台阶。</p>
<nav class="refs">{street_reports}</nav>
<h2 id="downloads">修正版与人物检查图</h2>
<nav class="quick">{nav}</nav>
{ed}
<h2 id="records">复测范围与复现</h2>
<p>按 ZIP 的实际内容核对大小、SHA-256、CRC、英文文本、脚本和本地引用。用 Blender 5.0.1 关闭自动脚本重开原生文件，检查导入后的外形、材质及引用。参考照片、生产脚本和商店资料分开保存。所有旧下载保留原样。</p>
<p class="intro">该复查不代表所有组合和任意旋转都不会穿插，也不证明实体水密、可打印或兼容任何游戏引擎。更新线上下载前需要另行备份和发布授权。</p>
<nav class="refs">{allchecks}</nav>
<footer><span>私有验收资料，请勿作为买家附件上传。</span><a href="#top">回到顶部</a></footer></body></html>'''
class Verify(HTMLParser):
    def __init__(self):super().__init__();self.targets=set();self.ids=set();self.paths=[]
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if a.get('id'):assert a['id']not in self.ids;self.ids.add(a['id'])
        for k in ('src','href'):
            if k not in a:continue
            path=unquote(a[k])
            if path.startswith('#'):self.targets.add(path[1:]);continue
            f=(R/path).resolve()
            assert f.is_relative_to(R.resolve()) and f.is_file(),f
            self.paths.append(path)
            if k=='src':
                with Image.open(f)as image:image.verify()
q=Verify();q.feed(page)
assert q.targets<=q.ids and len(q.paths)>70
(R/'Review.html').write_text(page)
(R/'Review-links.json').write_text(json.dumps(dict(relative_links=len(q.paths),images=pictures,anchors=sorted(q.targets),errors=[]),indent=2,ensure_ascii=False))
print('Checked',len(q.paths),'local references,',len(pictures),'pictures,',len(q.targets),'anchors')
