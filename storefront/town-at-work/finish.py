"""Combined private record. Never add the Listing or Verification tree to the paid download."""
from seal import *
def finish():
    archive=load(CHECK/'Archive.json')
    assert archive['sha256']==digest(ZIP)==load(CHECK/'Readback.json')['zip_sha256']
    actual=load(CHECK/'Unpacked-scenes.json')['scenes']
    glbs=load(CHECK/'Unpacked-GLB.json')['models']
    rig=load(CHECK/'GLB-buffers.json');assert len(actual)==23 and len(glbs)==len(rig)==200
    for file,x in {**actual,**glbs}.items():
        assert digest(KIT/file)==x['sha256']
        if file in rig:assert x['sha256']==rig[file]['sha256']and x['triangles']==rig[file]['triangles']
    fit=load(CHECK/'Unpacked-builder.json');doc=load(CHECK/'Unpacked-guide.json')
    assert fit['hashes']==load(CHECK/'Fitting-room.json')['hashes']
    assert doc['sha256']==digest(KIT/'START.html') and doc['offline']and doc['playback']['seconds']==8 and not doc['failures']
    assert all(digest(KIT/'Builder'/f)==h for f,h in fit['hashes'].items())
    assert len(fit['files'])==8 and not fit['failures'] and not fit['requests']
    assert fit['files']=={k:{t:v[t]for t in ('recipe','triangles','sha256')}for k,v in load(CHECK/'Browser-clicks.json')['tests'].items()}
    assert digest(KIT/'Guide/Duck-Crossing.mp4')==digest(ROOT/'Listing/Media/Duck-Crossing.mp4')
    assert len(list((ROOT/'Listing/Media').glob('*.jpg')))==16
    for f in [ROOT/'Listing/Listing-EN.md',ROOT/'Listing/Seller-notes.md']:assert f.is_file()and not re.search(r'[\u3400-\u9fff]',f.read_text())
    proof=load(CHECK/'Report.json')
    path=CHECK/'Source';path.mkdir(exist_ok=True)
    for f in KITDIR.iterdir():
        if f.is_file() and f.suffix in {'.md','.py','.txt','.css','.js','.cjs','.html'}:
            shutil.copy2(f,path/f.name)
    marker=CHECK/'Notes.md'
    marker.write_text(f'''# Town at Work · edition 1.0.0

One ZIP for customers, {archive["bytes"]:,} bytes. SHA-256 {archive["sha256"]}.

## Release checks

- {archive["files"]} files verified against source after extraction. All archive CRCs matched and {archive["links"]} relative HTML references resolved. No concealed dependencies were required. Every Blender file reopened and every GLB loaded in Blender 5.0.1. Assimp independently read 200 GLBs.
- 100 unique role and equipment names. 23 native files. 100 individual character GLBs with two clips apiece. 100 additional static prop GLBs duplicate the held objects at their sockets. The 100 are counted once.
- 57 deform joints including 30 finger joints per actor, plus 11 native controls. Up to four influences per vertex. No missing normals or invalid triangles in the supplied GLB buffers. Equipped triangle range {proof["triangles"]["minimum"]:,}–{proof["triangles"]["maximum"]:,}. The single-actor files add up to {proof["triangles"]["equipped"]:,} triangles.
- 500 two-way IK and FK pose tests. Worst observed surface shift {proof["ik_fk"]["worst_mm"]:.5f} mm. The add-on was installed in a scratch profile, tested, disabled and its resulting file reopened without the source library. Eight actors retained their saved poses.
- 9,700 moment and 3,300 walk actor-frames, including each repeated boundary, plus 768 towpath actor-frames and four 33-frame demo walks. No outstanding flags under motion_test.py and walk_test.py. Worst flat-stance slip across the 100 walking actions was {proof["walk"]["worst"]["support_slip_mm"]:.6f} mm after the specified forward translation. This metric excludes heel and toe roll.
- Both clips on all 100 character GLBs were reimported. For 13,000 sampled frames we compared transformed joint endpoints. We checked vertex positions for another 1,400 frame comparisons across those same clips. The largest joint and surface differences were {proof["imported"]["joint_mm"]:.6f} and {proof["imported"]["surface_mm"]:.6f} mm, respectively.
- 2,658 same-grip pairings in the work pose, 10,000 head and hair checks and 10,000 coat and body checks. 100 full native remixes saved and reopened. The browser assembly code generated 107 comparison cases including cross-handed flags and missing equipment. Five surface checks per assembly. A second pass tested eight actual downloads from the shipped interface against matching Blender poses.
- The English guide and fitting room ran offline in desktop Chromium with eight tested viewport widths. The video played. All 111 guide image elements decoded and the tested catalogue download matched the original. Chromium can report an aborted navigation when a download replaces it. The test verifies the downloaded bytes separately. The example scene is eight seconds of keyed motion with no audio.

## Scope

The matched and sampled values describe these particular tests. No claim covers every pose, mix, material renderer or target engine. The native rig has no facial controls. A custom motion may require hand, clothing or prop adjustments. Faces and hats are individually swappable, and headwear follows the hair mesh. The base sleeves, trousers and shoes retain their shapes. The walks are in place. Each art licence covers finished commercial and personal projects, excluding the resale or sharing of source artwork. The optional software is separate under GPL-3.0-or-later.

See Visual for contact sheets, Report.json for aggregates and Source for the local rebuild procedure. Production records are private. Buyer files contain the illustrated guide, art and tool sources, grant and checksums.
''')
    target=CHECK/'Edition.sha256'
    files=sorted(f for f in ROOT.rglob('*') if f.is_file() and f!=target and all(not v.startswith('.') for v in f.relative_to(ROOT).parts))
    target.write_text(''.join(digest(f)+'  '+f.relative_to(ROOT).as_posix()+'\n'for f in files))
    print('Final index',len(files),len(list(path.iterdir())))
if __name__=='__main__':finish()

