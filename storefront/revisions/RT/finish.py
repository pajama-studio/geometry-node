"""Create the private acceptance record and production source archive."""
from atlas import *
import zipfile,shutil,re
from collections import Counter

def confirm_geometry():
    import hashlib,json,os
    from pathlib import Path
    dest=Path(os.environ["MD_OUT"])
    data=json.loads((dest/'Verification'/'Form-audit.json').read_text())
    assert data["passed"] and data["parts"]==data["expected"] and not data["failures"]
    assert hashlib.sha256((dest/data['library']).read_bytes()).hexdigest()==data["sha256"]
confirm_geometry()

def load_temp(name):return json.loads((WORK/(name+'.json')).read_text())
def main():
    b=read('Build')
    code=read('Package')
    practice=read('Circulation')
    master=read('Reopen-and-import')
    other=read('Independent-import')
    switches=read('Studio-exports')
    exports=read('Studio-reimport')
    pages=read('Studio-interface');guide=read('Guide-interface')
    addon=read('Install-test')
    shots=read('Photography')
    for f,target in [('listing.md','Listing-EN.md'),('seller.md','Seller-notes.md')]:
        text=(ROOT/f).read_text().replace('about 1.45 million triangles',f"{b['Garden-Practice']['placed_triangles']:,} triangles")
        (PARENT/'Listing'/target).write_text(text)
    geo=load_temp('geometry-check')
    hands=load_temp('fingers')
    assert len(geo)==400 and len(hands)==48
    assert all(not v['nonmanifold'] and b['library'][k]['triangles']==v['triangles'] and b['library'][k]['signature']==v['signature'] for k,v in geo.items())
    signatures={v['signature'] for v in geo.values()}
    assert len(signatures)==400
    prior=set()
    if os.getenv('PREVIOUS'):
        prior={v['signature'] for v in json.loads(Path(os.environ['PREVIOUS']).read_text())['library'].values()}
        assert not signatures.intersection(prior)
    assert all(v['closed'] and v['euler_characteristic']==2 and v['nail_patches']==5 and v['self_crossing_pairs']==v['unwanted_outfit_intersections']==0 for v in hands)
    assert all((v['purpose']=='Free')==(not v['intersection_at_materials']) for v in hands)
    assert len({v['name'] for v in hands})==24
    assert len(b['keys'])==len(master['scenes'])==13 and len(master['glb'])==len(other['shipped'])==413
    assert len(exports)==len(other['trials'])==len(switches['samples'])==78
    assert all(not v.get('intersections') for v in exports.values())
    assert len(guide['all'])==400 and not guide['errors'] and not pages['errors']
    assert not guide['blocked'] and not pages['externalRequests']
    assert addon['installed'] and addon['reopened_after_disable'] and addon['libraries_required']==0
    assert len(practice)==2 and all(p['rooms_reached']==8 and p['exit_connected'] for p in practice)
    audits=load_temp('joins')+load_temp('envelopes')
    assert len(audits)==20
    assert all(not t['degenerate_triangles'] and not t['overlap_pairs'] and not t['outside'] and not t['verify_support'] for t in audits)
    assert all((MEDIA/r['file']).stat().st_size==r['bytes'] for r in shots) and len(shots)==33
    assert len({r['file'] for r in shots})==33
    assert all((WORK/('icons' if f.startswith('@') else 'UI' if f.startswith('$') else 'shoot')/(f.lstrip('@$')+'.png')).exists() for r in shots for f in r['frames'])
    assert hashfile(PARENT/code['file'])==code['sha256'] and code['bytes']==(PARENT/code['file']).stat().st_size
    for k,data in [('Geometry',geo),('Contacts',audits),('Hands',hands)]:save(k,data)
    summary=dict(edition=b['version'],source_poses=len(hands)//2,unique_shapes=len(geo),prior_shapes_tested=len(prior),
        matches_to_other_pack=len(signatures.intersection(prior)),triangles=sum(r['triangles'] for r in geo.values()),
        checked_contacts=len(audits),full_practices=len(practice),remix_checks=sum(1 for r in exports.values() if 'intersections' in r),
        people_holding_items=sum(1 for r in hands if r['intersection_at_materials']),cast_count=len({r['name'] for r in hands}),
        panel_presets=len(addon['room_presets']),native=len(master['scenes']),glbs=len(master['glb']),exports=len(exports),
        csv_trials=addon['verified_tables'],buyer_file=code['file'],delivery_bytes=code['bytes'],delivery_sha256=code['sha256'])
    summary['hands_holding_items']=summary.pop('people_holding_items')
    save('Acceptance',summary)
    text=f"""# Room to Talk 1.0.1 · verification

The single buyer download is {code['file']} ({code['bytes']:,} bytes).
SHA-256 {code['sha256']}

The archive passed CRC checks and independent extraction. The extracted folder has {code['files']} files and {code['sha256_matches']} verified SHA-256 entries. The checksum file excludes itself. Both HTML pages reference local files only. All {code['links']['urls']} links and resources resolved. English text, paths, allowed extensions and native files were checked for unwanted private references. Production scripts are separate.

## 3D deliverables

- All 13 compressed Blender scenes reopened in Blender {b['blender']} with scripts disabled. No missing external files were found. All 400 marked collections had previews in nine catalogs. Every collection was appended, saved as local data and reopened in a clean file.
- Blender and Assimp {other['assimp']} imported all 413 provided GLBs. The largest measured Assimp bounds delta was {other['maximum_bounds_error_m']:.7f} m. Mesh costs and bounds appear in Build.json and the customer guide.
- The catalogue contains {summary['triangles']:,} triangles in 400 geometrically distinct parts. The comparison hashes sorted vertex positions rounded to 10 microns relative to their lower bound. {len(prior)} prior signatures were checked with zero identical matches. This test does not measure broader visual similarity.
- The largest supplied arrangement, Garden Practice, has 524 placements, 378 distinct models and {b['Garden-Practice']['placed_triangles']:,} placed triangles. Willow House has 462 placements, 377 distinct models and {b['Willow-House']['placed_triangles']:,} placed triangles. The two other examples are First Visit and an outdoor open day.
- The posed cast includes 24 figures. All 48 separate hand meshes were closed and had no detected self-crossings or unintended outfit crossings. Ten hands contact carried props. Testing covered the supplied poses only.

## Fitting and application checks

- Eight furnished cutaways, eight enclosed rooms with door panels, two smaller scenes and both full practices passed the inter-module overlap check. The test slightly contracts each connected surface around its center to disregard resting faces. Decorative details within a module can intentionally overlap.
- Both practices have a sampled 0.60 m wide path from the entry to each interior and to the exit with optional door leaves omitted. The 5 cm grid tests geometry through 1.871 m height and ignores threshold details below 44 mm. This is an art layout test only.
- The local layout engine matched 12 source arrangements to within {switches['maximumDiscrepancyM']*1000:.3f} mm of their rounded CSV positions. It exercised {switches['options']:,} control combinations and {switches['changed']} single-room replacements. All 400 individual selections were serialized. Blender and Assimp each loaded {len(exports)} extra binary samples from the layout tool. {summary['remix_checks']} additional enclosures or edited plans passed a component intersection check.
- The single-file panel was installed, enabled and removed in an isolated Blender profile. All 12 presets, snapped insertion, independent meshes, door and figure switches and {addon['verified_tables']} placement tables were tested. The saved composite reopened with {addon['roots']:,} model roots and no required linked libraries.
- Browser tests in Chromium {guide['browser']} used local files only. All 400 thumbnails decoded and two guide-driven downloads passed inspection, including the parts tray. The guide was tested again from a clean extraction. A desktop and narrow viewport were checked.
- 33 listing images are accounted for in Photography.json. Their sources are the supplied geometry, its previews and the Studio interface.

## Scope

The models are static and unrigged. Single-story interiors are furnished sets. GLB viewers may handle alpha blending differently. GLBs do not include procedural paint, scene lights, authored UV maps or cameras. There is no game project, clinical service or accessibility certification. Optional software is GPL-3.0-or-later. The artwork uses the enclosed direct-sale licence.
"""
    (CHECK/'Verification.md').write_text(text)
    source_files=[p for p in sorted(ROOT.iterdir()) if p.is_file() and p.suffix in ['.py','.md','.html','.js','.cjs','.css','.txt'] and not p.name.startswith('.')]
    assert {'REBUILD.md','rebuild.py','finish.py','room_to_talk.template.py','guide.template.html','listing.md'}<=set(p.name for p in source_files)
    with zipfile.ZipFile(CHECK/'Source.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for file in source_files:z.write(file,'Room-to-Talk-source/'+file.name)
    with zipfile.ZipFile(CHECK/'Source.zip') as z:
        assert z.testzip() is None
        for file in source_files:assert file.read_bytes()==z.read('Room-to-Talk-source/'+file.name)
    allfiles=sorted(p for p in PARENT.rglob('*') if p.is_file() and p.name!='Manifest.sha256' and not p.name.startswith('.'))
    (PARENT/'Manifest.sha256').write_text(''.join(hashfile(p)+'  '+str(p.relative_to(PARENT))+'\n' for p in allfiles))
    print('Acceptance',summary,'Source files',len(source_files))
if __name__=='__main__':main()

