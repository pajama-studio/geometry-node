"""Joint acceptance for the revised editions. Inputs are tied to the replacement hashes."""
from pathlib import Path
import json,os
def inspect(root):
    report=Path(root)/'Final/Reports/Shared-streets'
    def doc(k):return json.loads((report/(k+'.json')).read_text())
    data=json.loads((Path(root)/'Quality-summary.json').read_text())
    approved={r['code']:r['sha256']for r in data['editions']}
    cases=[]
    for key in ['MD','MX','LL']:
        inputs=doc(key+'-Inputs')
        assert all(row['sha256']==approved[code] for code,row in inputs.items())
        rows=doc(key+'-Shared-street')
        if key=='LL':
            for k,x in rows.items():
                west='MD'if k=='Market Day'else'QB'
                assert x['source_unchanged']and x['sha256']in inputs[west]['extracted'].values()
                assert x['separation_between_non_ground_parts_m']>5.
                cases.append(dict(west=west,east=key,layout='LL1-R0',offset=x['left_to_right_m'],roads_removed_from_east=x['west_road_modules_omitted'],
                    m=x['dimensions_m'],cells=x['cells'],traffic=x['traffic_cells'],checked=x['samples'],joint=x['joint_m'],road_step=x['road_step_m'],paving=x['kerb_step_m']))
        else:
            append=doc(key+'-East-append')
            for row in rows:
                assert row['sha256_west'] in inputs['QB']['extracted'].values()
                assert row['missing_samples']==0 and row['translation_m']==[39,0,0]
                a=append[row['east_scene']]
                assert a['blend_reopened'] and a['source_digests_unchanged']and a['external_data_libraries']==0
                assert len(a['omitted_west_roads'])==len(row['removed_from_east'])
                cases.append(dict(west='QB',east=key,layout=row['east_scene'],offset=39,roads_removed_from_east=len(row['removed_from_east']),
                    m=row['combined_size_m'],cells=row['cells'],traffic=row['road_cells'],checked=row['sample_pairs'],joint=row['seam_x_m'],
                    road_step=row['road_to_road_difference_m'],paving=row['road_to_kerb_step_m'],appended_and_reopened=True))
    assert len(cases)==8
    assert all(q['m']==[84,45]and q['cells']==420 and q['traffic']==178 and q['offset']==39 and q['roads_removed_from_east']==13 and q['checked']==165 and q['joint']==36 for q in cases)
    largest=max(abs(x)for q in cases for x in q['road_step'])
    assert largest<=.006
    item=dict(tested=len(cases),total_sample_pairs=sum(c['checked']for c in cases),worst_absolute_road_step_mm=largest*1000,
        scope='Only the eight listed combinations of corrected ZIP files. Dimensions use metres. Remove the western edge road modules on the eastern district only.',cases=cases)
    (report/'Junctions.json').write_text(json.dumps(item,indent=2))
    return item
if __name__=='__main__':
    result=inspect(Path(os.environ['R']));print(result['tested'],result['total_sample_pairs'],result['worst_absolute_road_step_mm'])
