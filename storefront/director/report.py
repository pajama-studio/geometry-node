"""Derive the Studio record from the sealed archive, extraction tests, and references."""
from pathlib import Path
import os,json,sys,hashlib,shutil,zipfile,re,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import qa,root,extra,album,work,out,data,digest,base_sources
def get(name):return data(qa/(name+'.json'))
def trial(name):
    record=get(name+'-extracted')
    if name!='Installer':assert record['extracted']
    return record
def paired(k):
    a,b=get(k),get('Stories/'+k)
    return a,b
def vs_reference():
    original=data(album/'Surface-test/Summary.json')
    assert original['archive']==base_sources()[0][-1] and original['frames']==13000
    for f,_,_,_,sha in base_sources():assert digest(f)==sha
    one=data(extra/'Verification/Interchange.json')
    assert one['sha256']==digest(root/'One-More-Turn'/'One-More-Turn.blend') and one['frames']==217
    return original,one
def main():
    arc=get('Archive');tag=arc['sha256'];assert digest(out)==tag
    temp=work/'extracted'/root.name
    manifest=temp/'SHA256SUMS.txt'
    items={line.split('  ',1)[1]:line.split('  ',1)[0]for line in manifest.read_text().splitlines()}
    assert len(items)==arc['manifest_entries']==688
    assert set(p.relative_to(temp).as_posix()for p in temp.rglob('*')if p.is_file()and p.name!='.DS_Store')==set(items)|{manifest.name}
    for k,v in items.items():assert digest(temp/k)==v==digest(root/k)
    assert digest(root/manifest.name)==digest(manifest)
    with zipfile.ZipFile(out)as z:assert not z.testzip() and len(z.infolist())==arc['files']
    original,one=vs_reference()
    native=trial('Blender')
    assert native['archive']==tag and not native['script_loading']
    assert native['sources']==get('Blender')['sources']
    assert native['interchange']==get('Blender')['interchange']
    gltf=trial('Independent')
    assert gltf['files']==get('Independent')['files'] and gltf['animations']==255
    for key,report in native['interchange'].items():
        assert items[key]==gltf['files'][key]['sha256']==report['sha256']
    for key,report in native['sources'].items():
        assert items[key]==report['sha256'] and report['local']
    count=sum(len(d['scenes'])for d in native['sources'].values())
    assert count==75 and len(native['sources'])==26 and len(native['interchange'])==256
    install=trial('Installer')
    assert install['verified']and install['coexistence']and install['rollback']and install['rigs_reopened']==6 and install['reopened_max_mm']==0
    assert install['walk_panel']['source']==items['Town-at-Work/Walk-Cycles.blend']
    assert install['hash']==items['Director/town_duets.py']
    view,stage=trial('Studio'),trial('Story-viewer')
    assert view['entry']==items['START.html']and stage['entry']==items['Duets/START.html']
    assert not view['errors']and not view['external']and not stage['errors']and not stage['requests']
    assert view['people']==100 and view['episodes']==16 and view['animatedPairs']==16 and len(view['movies'])==4 and all(f['started'] and f['closed'] for f in view['movies'])
    assert stage['passed']and stage['actors']==100 and stage['downloads']==50 and stage['castSearches']==300
    assert len(view['views'])==21 and len(stage['widths'])==17
    m=get('Decoded');assert m['archive']==tag and m['mp4']==41 and m['decoded']==7536 and m['wav']==20
    d=get('Duet-film');assert d['film']['sha256']==items['Town-at-Work-16-Duets.mp4']and d['film']['frames']==1536
    contact=paired('Contacts');cam=paired('Camera-rays');back=[data(album/'Duet-checks/Readback.json'),get('Stories/Readback')]
    for key,c,v,r in zip(['Duets/Duets.blend','Duets/Rehearsals.blend'],contact,cam,back):
        assert c['archive_source']==items[key]==v['source']==r['source']
        assert not c['flags']and r['loop_mm']==0 and not any(s['events']for s in v['scenes'])
    assert not any(s['events']for s in get('Cast-camera')['items'])
    code=get('Director-match')
    assert code['sha256']==install['hash']and code['duets_frames']==9700 and code['loop_mm']==0
    steps=trial('Stride');feet=trial('Imported-soles');stats=get('Soles')
    assert steps['exact_count']==100 and steps['peak_mm']==0 and stats['passed']and not get('Subframes')['issues']
    assert steps['studio']==stats['results']['after']['source']==items['Town-at-Work/Walk-Cycles.blend']
    assert feet['samples']==25700 and abs(feet['including_inbetweens']-get('Imported-soles')['including_inbetweens'])<.00001
    before,after=(stats['results'][i]['worst'] for i in ['before','after'])
    art=get('Blocking-viewer')
    assert art['passed']and art['poses']==200 and art['links']==50 and digest(qa/'A-beat-apart.html')==art['sha256']
    assert all(items['Duets/'+k]==v for k,v in get('Blocking')['assets'].items())
    nested={k:get('Nested/'+k)for k in ('Unpacked-guide','Unpacked-builder','Offline-player','Motion-interface-extracted')}
    for rec in nested.values():
        assert rec['offline']and not any(rec.get(k)for k in ('remote','requests','external','errors','failures','issues'))
    assert items['Town-at-Work/START.html']==nested['Unpacked-guide']['sha256']
    assert items['One-More-Turn/START.html']==nested['Offline-player']['sha256']
    assert len(nested['Motion-interface-extracted']['frames'])==100
    assert all(items['Town-at-Work/Builder/'+k]==v for k,v in nested['Unpacked-builder']['hashes'].items())
    mixed=get('Nested/Mixed-cast')
    assert mixed['plugin_sha256']==items['Town-at-Work/Add-on/town_at_work.py']
    recipes=mixed['results'];from_user=get('Nested/Browser-clicks');from_code=get('Nested/Builder-assemblies')
    assert from_user['code']==from_code['code']==items['Town-at-Work/Builder/cast.js']
    assert len(recipes)==100 and len(from_user['tests'])==8 and len(from_code['tests'])==107
    assert all(not v['rest']and not v['trial']and v['moved_mm']>5 and v['return_mm']<.01 for v in recipes.values())
    for k,v in recipes.items():assert v['recipe']==from_code['tests'][k]['recipe']
    peak=max(t['worst_mm']for src in (from_user,from_code)for t in src['tests'].values())
    mixed_report=dict(remixes=100,reset_mm=max(v['return_mm']for v in recipes.values()),builder_glbs=107,browser_remixes=8,readback_frames=5,max_error_mm=peak)
    source=get('Source')
    assert digest(album/'Source/Source.sha256')==source['production']['sha256']
    assert digest(extra/'Verification/Source/Source.sha256')==source['encore']['sha256']
    for name in ['Studio-extracted-width-1440','Studio-extracted-width-391','Studio-extracted-actor-7','Studio-extracted-duet-01','Story-stage-28','Story-width-390']:
        path=work/'previews'/(name+'.jpg')
        assert path.exists(),name
        shutil.copyfile(path,qa/path.name)
    summary={
      'edition':'Town at Work • Studio', 'status':'Local assembly only', 'archive':arc,'source':source,
      'native':dict(version=native['blender'],files=len(native['sources']),scenes=count,script_loading=False,external_dependencies=0),
      'portable':dict(files=len(gltf['files']),tested_in=[native['blender'],gltf['engine']+' '+gltf['version']],clips=gltf['animations'],folders=gltf['by_folder']),
      'offline':dict(browser=view['browser'],studio_widths=len(view['views']),duet_widths=len(stage['widths']),matched_duet_downloads=stage['downloads'],search_checks=stage['castSearches'],unwanted_requests=0),
      'media':{k:m[k]for k in ['mp4','wav','blobs','decoded','compared_chapters','min_audio_correlation','stereo']},
      'duets':dict(scenes=sum(r['scenes']for r in back),duet_frames=sum(r['duet_frames']for r in back),surface_comparisons=sum(r['surface_comparisons']for r in back),peak_mm=max(r['max_mm']for r in back),actor_samples_48Hz=sum(c['actor_samples']for c in contact),closest_lateral_gap_mm=min(c['closest_side_gap_mm']for c in contact),support_zones=min(c['minimum_support_zones']for c in contact),peak_floor_error_mm=max(c['max_floor_error_mm']for c in contact),loop_error_mm=0),
      'director':{k:code[k]for k in ['examples','duets_frames','samples','worst_mm','hands_mm','loop_mm']},
      'walks':dict(whole_key_points=steps['points'],changed_points=0,native_192Hz_samples=stats['results']['after']['samples'],native_worst_mm=after['ground'][0],prior_worst_mm=before['ground'][0],native_flat_stance_slip_mm=after['slip'][0],prior_flat_stance_slip_mm=before['slip'][0],portable_24Hz_mm=feet['integer_max'],portable_192Hz_mm=feet['including_inbetweens']),
      'separate_proofs':dict(poses=art['poses'],original_clips=original['clips'],short_frames_including_loop=one['frames']),
      'customization':mixed_report,'verified':True}
    (qa/'Summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False))
    render(summary)
    table={}
    for f in sorted(qa.rglob('*')):
        assert not f.is_symlink()
        if not f.is_file()or f.name in ('Verification.sha256','.DS_Store'):continue
        name=f.relative_to(qa).as_posix()
        assert '\n'not in name and not name.startswith('.')
        table[name]=digest(f)
    (qa/'Verification.sha256').write_text(''.join(h+'  '+k+'\n'for k,h in table.items()))
    checked=subprocess.run(['shasum','-a','256','-c','Verification.sha256'],cwd=qa,check=True,text=True,capture_output=True)
    assert checked.stdout.count(': OK')==len(table)
    print('REPORTS',len(table),digest(qa/'Verification.sha256'))
    print('VERIFIED',tag,count,summary['portable']['files'],summary['media']['decoded'])


def render(s):
    m=s['media'];a=s['archive'];p=s['portable'];u=s['duets'];w=s['walks'];c=s['director']
    md=f'''# Town at Work · Studio review

**Local edition only.** The existing 1.0.0 download is unchanged. The three input archives remain intact. The Studio assembly has its own outer digest and inner file list. There is no store upload, payment or remote backup in this build.

[Open Studio](../Town-at-Work-Studio/START.html) · [Buyer archive](../Town-at-Work-Studio.zip) · [SHA-256](../Town-at-Work-Studio.zip.sha256) · [Machine record](Summary.json)

## Start with the acting

- [One More Turn](../Town-at-Work-Studio/One-More-Turn/START.html) is a nine-second original scene. A kitten named Biscuit taps the wheel of a toy paddle boat. Compare the firefighter’s delayed boot lift with the preschool teacher’s glance at the blocks. Switch cameras on one frame. The release contains two edits of the same event.
- [Sixteen duets](../Town-at-Work-Studio/Town-at-Work-16-Duets.mp4) runs for 64 seconds with stereo sound. Try **The last bar** at 00:00, **The smallest crossing** at 00:08 and **A beat of silence** at 00:20. The sound files and picture clips are independent.
- [The full cast](../Town-at-Work-Studio/Town-at-Work-All-100.mp4) shows all 100 original work actions over 80 seconds, in silent groups of five. [Choose a performer](../Town-at-Work-Studio/In-Motion/Index.html).
- [A beat apart](A-beat-apart.html) is a private sheet of 200 unretouched viewport captures. Each of the 50 pairs has a lead-in, two chronological cues and a release. Search for **spare wheel** or **pocket comet**. The first 16 arrangements have films with audio. The other 34 are interactive and silent. The arrangements reuse the work takes, with different timing, direction and spacing. Their little stories are prompts for interpretation. No new background or passing objects are implied.
- [Rehearsal room](../Town-at-Work-Studio/Duets/START.html) lets the user pair any two different actors, change timing and save a combined GLB. [Duet director](../Town-at-Work-Studio/Director/Guide.txt) recreates the pair with editable Blender rigs.

## Clean extraction

The archive has {a['files']:,} files, {a['bytes']:,} bytes compressed and {a['unpacked_bytes']:,} bytes extracted. All {a['manifest_entries']} payload entries match their SHA-256 values and original file bytes, including the inner Town-at-Work and Duets manifests. All {a['static_links']} static references in {a['resources']} HTML files resolve. Buyer text and interfaces are English. The source snapshot and this record are outside the buyer archive.

**SHA-256**  {a['sha256']}

| Test | Measured result | Record |
| --- | --- | --- |
| Blender {s['native']['version']} | 26 native files, 75 scenes, scripts off, no external dependencies | [Reopen](Blender-extracted.json) |
| Exchange models | {p['files']} GLBs imported into Blender and Assimp {p['tested_in'][1].split()[-1]}, {p['clips']} animation entries including assembled clips | [Independent read](Independent-extracted.json) |
| Offline studio | 100 cast cues, 16 clips, 4 film selections, 21 viewport widths | [Player](Studio-extracted.json) |
| Offline stage | 300 cast queries, 17 widths, 50 byte-matched downloads and fallback without WebGL | [Stage](Story-viewer-extracted.json) |
| Nested interfaces | All 100 solo cues, 20 groups, 26 camera and frame checks, 8 guide widths and 8 fitting layouts | [Cast](Nested/Motion-interface-extracted.json) · [Short](Nested/Offline-player.json) · [Guide](Nested/Unpacked-guide.json) · [Builder](Nested/Unpacked-builder.json) |
| Customization | 100 native remixes, {s['customization']['reset_mm']:.5f} mm maximum displacement after resetting the pose, 107 scripted GLBs and 8 browser exports reimported over five poses each, {s['customization']['max_error_mm']:.5f} mm peak | [Native edits](Nested/Mixed-cast.json) · [Built files](Nested/Builder-assemblies.json) · [Real downloads](Nested/Browser-clicks.json) |
| Picture and sound | {m['mp4']} MP4 files, {m['decoded']:,} decoded frames, {m['compared_chapters']} exact video chapter matches, {m['stereo']} stereo streams, 20 WAV files, {m['blobs']} stills | [Decode](Decoded.json) |
| Add-on installation | Both tools in an isolated profile, invalid inputs and rollback tested, 6 rigs reopened without installed tools | [Installer](Installer-extracted.json) |
| Native pairs | {u['scenes']} pairings, {u['duet_frames']:,} native frames including returns, {u['surface_comparisons']:,} surface comparisons, {u['peak_mm']:.5f} mm peak | [First 16](../../Review/Duet-checks/Readback.json) · [Next 34](Stories/Readback.json) |
| Placement | {u['actor_samples_48Hz']:,} actor samples at 48 Hz, minimum horizontal gap {u['closest_lateral_gap_mm']:.2f} mm, at least {u['support_zones']} grip support regions, maximum floor error {u['peak_floor_error_mm']:.5f} mm | [First 16](Contacts.json) · [Next 34](Stories/Contacts.json) |
| Pair reconstruction | {c['examples']} inputs, {c['duets_frames']:,} frames, {c['samples']:,} comparisons, {c['worst_mm']:.5f} mm peak and {c['hands_mm']:.5f} mm at hands, zero closure error | [Director](Director-match.json) |
| Native walks | {w['whole_key_points']:,} sampled vertices at 3,300 original frames remain identical after curve edits | [Full frames](Stride-extracted.json) |

## Native walk interpolation

[{w['native_192Hz_samples']:,} samples per edition at 192 Hz](Soles.json) put the worst distance of the lowest shoe surface from the floor at **{w['native_worst_mm']:.5f} mm**, down from {w['prior_worst_mm']:.5f} mm. Flat stance slip after matching forward travel went from {w['prior_flat_stance_slip_mm']:.5f} to {w['native_flat_stance_slip_mm']:.5f} mm. The [original control](Subframes-original.json) documents the earlier issue. The [revised tests](Subframes.json) check the 200 takes at half frames. The new curve handles apply only to the native walk library.

The GLBs retain the 24 Hz keys. [Blender import](Imported-soles-extracted.json) measured a {w['portable_24Hz_mm']:.5f} mm maximum at these keys and {w['portable_192Hz_mm']:.5f} mm including subframes. Use the native curves for close, slow shots. Results depend on the importer and interpolation.

## What the tests cover

The humans have fixed facial expressions. The walks are in place. GLBs contain baked skin animation and simplified material equivalents. The native controls, lights and constraints stay in Blender. The four-second pairs do not include autonomous interactions. Staging an extra pair or moving a hand still requires checking acting, clearance and grip. The 29,700 angle and ordered pair cases use measured extents. Only the cases recorded above have full surface comparisons. This is not a game engine or retargeting certification.

The camera tests cover the centres of the painted eyes and mouth against the same actor’s hands and equipment. Inspect framing and intent in the [rehearsal sheet](A-beat-apart.html) and [screening room](../Town-at-Work-Studio/START.html). The sound test compares decoded tracks against original 48 kHz mixes and checks for timing drift. The lowest per-channel correlation is {m['min_audio_correlation']:.5f}.

[Art and code licences](../Town-at-Work-Studio/LICENCE.txt) · [Private build notes](../../Review/Source/README.md) · [Source checksums](../../Review/Source/Source.sha256)
'''
    for dest in re.findall(r'\]\(([^)]+)\)',md):
        assert (qa/dest).is_file(),dest
    (qa/'Review.md').write_text(md)
if __name__=='__main__':main()

