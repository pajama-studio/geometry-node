"""Local, read-only references for clean scenes and individual objects."""
from library import *
import csv
from plans import SERIES
refs=[
('Q','Quayside · Model Boat Works','湖畔船模修复铺','2.0.2'),
('M','Market Day','湖畔市集','1.0.2'),
('X','Market Day','湖畔市集扩充版','1.1.2'),
('L','Lakeside Life','湖畔生活','1.0.2'),
('B','Quayside · Ferry Stop','渡口票亭','bonus'),
('W','Wheelhouse · Cycle Works','湖畔单车坊','1.0.0'),
('F','Bellwater · Fire & Rescue','铃湾消防救援站','1.0.0'),
('J','Juniper Line','杜松线','1.0.0'),
('D','Shop Cats','店铺猫咪','1.0.0'),
('C','Shop Cats · Stories','店猫日常','editorial'),
('H','Beacon Atlas','灯塔图集','1.0.0')]
originals={r[0]:dict(name=r[1],zh=r[2],revision=r[3],path=roots[r[0]])for r in refs}
def write_reference():
    x=ART/roots['X']
    rows=list(csv.DictReader((x/'PARTS.csv').open()))
    assert len(rows)==256
    objects=[]
    for r in rows:
        f=x/r['Standalone GLB']
        im=x/f"Guide/Index/{r['Module']}.jpg"
        assert im.is_file() and f.is_file()
        objects.append(dict(key='market-day/'+r['Module'],version='1.1.2',sourceId=int(r['ID']),module=r['Module'],family=r['Family'],glb=rel(f),preview=rel(im),sizeM=[float(r[a+' span m']) for a in 'XYZ'],glbSha256=digest(f)))
    assert len(set(it['key']for it in objects))==len(objects)
    store(POST/'References'/'Market-Day-objects.json',objects)
    rows=['| '+str(idx+1)+' | '+str(10*idx+1).zfill(3)+'–'+str(10*idx+10).zfill(3)+' | '+cn+' | '+en+' |' for idx,(cn,en) in enumerate(SERIES)]
    tab=['| '+code+' | '+zh+' | '+en+' | '+rev+' | '+'['+roots[code]+'](../'+roots[code]+'/) |' for code,en,zh,rev in refs]
    for code,_,_,_ in refs:assert (ART/roots[code]).is_dir()
    body="""# Bellwater Post · 铃湾百景

Pajama Miniatures 原创场景库，供制作团队在本机对照。原素材路径相对本目录的上一级 §outputs/§。中文为本套游戏资源的短名，英文物件名及大小写沿用对应资产库。

[浏览本地集邮册](Album.html) · [整套总览](overview.jpg) · [游戏文件包](Delivery/Bellwater-Post-100.zip) · [中英名称与场景表](References/Scene-crosswalk.csv) · [逐帧来源](sources.json) · [验收](Verification/CHECKS.md)

## 同一个场景的两种用法

本地打开 Album.html，按标题、编号或系列查找。Stamp 显示成票，Scene 显示无票框图。半黑圆按钮切换底色，左右方向键切换图片。链接可加三位编号，例如 [053 窗外的客人](Album.html#053)。游戏只需要下载包里的贴图和索引。

- 游戏收藏用 §001.webp§ 到 §100.webp§。512 × 512 RGBA，纸边和齿孔已入图。游戏里直接用 alpha，避免再加白底、圆角或第二层边框。
- 缩略图用系列色、图标和主体区分。小尺寸下建议从索引读取编号、名称，避免依赖票铭小字。512 × 512 RGBA 未压缩占 1 MiB，整套同时解码需约 100 MiB，不含 mipmap 和图形驱动开销。
- 原画用 §Masters/001.png§ 到 §Masters/100.png§。同一次相机渲染的 9∶8 无票框母图，无后加文字、票铭、边框或齿孔。店招、钟面和价签等布景保留。它们含场景背景，不是透明单体词图。
- §index.json§ 给客户端，§sources.json§ 给制作人员。前者的 §id§ 是邮票编号，§series§ 是组号。它们都不同于商品库物件编号。
- 词图请用单体模型单独布光并打开透明胶片。收藏场景可以引用无框原画。共享键建议使用 §包名/英文物件名§，版本另存，显示文案或译名不作为文件键。

| 组号 | 编号 | 中文 | English |
|---|---|---|---|
"""+'\n'.join(rows)+"""

## 原创场景库

| 代码 | 本套中文名 | Original name | Revision | 相对根目录 |
|---|---|---|---|---|
"""+'\n'.join(tab)+"""

船模铺可看 [转角全景](../Quality-2026-12-15/Final/QB/Listing/Media/02-Boat-corner.png)、[店铺](../Quality-2026-12-15/Final/QB/Listing/Media/05-Boat-Works.png) 和 [室内](../Quality-2026-12-15/Final/QB/Listing/Media/10-Workshop.png)。邮票从单体建筑、完整街区或原店内景直接选机位。灯塔图集中的 Beacon Hill 为岛景，Bellwater Post 是这十个系列的游戏名。

店猫有两套来源。051、052、053、055、056、059、060 来自 [七个特写布景](../012-Shop-Cats-Stories/Source/Scenes/)，另有 [21 幅原有故事剧照](../012-Shop-Cats-Stories/Media/Stills/)。054、057、058 取自 [Shop Cats 的五个零售示例](../012-Shop-Cats/Shop-Cats/Scenes/) 中的 Side-A、If-It-Fits、Make-Biscuits。七个特写布景是单独做的演示，不属于原五个场景。单猫模型在 [Shop-Cats/GLB](../012-Shop-Cats/Shop-Cats/GLB/)，源文件在 [Shop-Cats/Blender](../012-Shop-Cats/Shop-Cats/Blender/)。

拍摄时保留原始造型与材质。跨场景调入的单体、加铺的地砖、临时隐藏的前景和切换的动画帧都可在 [逐帧来源](sources.json) 中追溯。市集第 016 枚取自 Honey-Gardens，顾客借自 The Green 的 Lina-Sundae。第 022 枚是 Ferry-Landing 的临水布景，票亭借自 Ferry-Stop。新增布景只存在于临时渲染场景，原套件保持原样。

## 市集单体与词图

[Market Day 1.1.2 物件对照表](References/Market-Day-objects.json) 给出 256 个本地单体的稳定键、版本、原编号、尺寸、GLB 和预览路径、源文件摘要。核对用 [原始 PARTS.csv](../Quality-2026-12-15/Final/MX/Market-Day/PARTS.csv) 和 [Modules.blend](../Quality-2026-12-15/Final/MX/Market-Day/Scenes/Modules.blend)。Harvest 有 36 件，Larder 有 32 件，另有 Goods 下的 Apple 和 Pear 等单件。

- [Orange](../Quality-2026-12-15/Final/MX/Market-Day/GLB/Parts/Harvest/Orange.glb) 是原编号 89 的整只橙子，对应 *une orange*。[预览](../Quality-2026-12-15/Final/MX/Market-Day/Guide/Index/Orange.jpg) 有背景。88 是 Lemon，90 是 Citrus-half。未发现明确命名的 Peach 或 Mandarin，不能用 Orange 或 Plum 代替 *une mandarine* 或 *une pêche*。§Apricot§ 是猫名，§Clementine§ 是滑板名。
- §market-day/Apple§ 和 §market-day/Pear§ 是单果。§Apples§ 和 §Pears§ 是不同的成组物件。先核实单复数和轮廓，再决定词条。
- 原有 GLB 和场景仅供获准的内部制作。网站和游戏使用导出的扁平图像，保留内部索引和来源记录，避免把模型、下载包或本机目录发到公开站点。

## 视觉口径

保留原模型的木纹、陶土、金属和带弧度的边。观察视线、手指与物件的实际接触，脚底、轮子和台面要有合理支撑。近距离只讲一个动作。偏暖的左前上方主光、较冷的天光和一条窄暖边光，重点是轮廓和接触阴影。取景前先清理遮挡，尽量避免切断耳尖、鞋底、轮轴或指尖。物件词图可用三分之四正交视角，主体占正方形长边约 75–84%，缩到 64 像素检查。

市集原标定使用 Cycles、AgX、Medium High Contrast、曝光 −0.025。线性世界底色 (0.694, 0.805, 1.0)，强度 0.505。太阳从 (−6.85, −8.52, 12.12) 指向主体，能量 3.47，角宽 0.118 rad，颜色 (1, 0.797, 0.572)。若以主体周围的取景宽度除以 13 得到 s，三盏圆面灯的位置偏移及直径乘 s，功率乘 s²。天光 (6, −5, 8) / 7.5 / 485 W，暖边 (1, 6, 7) / 5.3 / 516 W，补光 (−5, −5, 4) / 5.7 / 139 W。已有场景用场内灯，夜景与室内可适当调整。以上为原市集参考值。游戏界面保留 Pajama Studio 暖白、墨黑、深紫和青柠，物体本身保留自然材色。
"""
    (POST/'SOURCES.md').write_text(body.replace('§',chr(96)))
if __name__=='__main__':write_reference()
