'use strict';
const fs=require('fs');
const path=require('path');
const assert=require('assert').strict;
const base=path.join(process.env.W,'Extract','First-Play');
const file=(...parts)=>fs.readFileSync(path.join(base,...parts),'utf8');
const R=path.join(process.env.O,'Verification');
const Run=require(path.join(base,'Guide','review.js'));
const Filter=require(path.join(base,'Guide','parts.js'));
let count=0;
function eq(a,b){assert.deepEqual(a,b);count++;}
const data=fs.readFileSync(path.join(R,'Replay.csv'),'utf8');
const sample=file('Guide','Review.html').split('id="sample">')[1].split('</script>')[0];
eq(data.trim(),sample.trim());
const rows=Run.readSession(data);
eq(rows.length,7);
const summary=Run.summarise(rows);
eq(summary.count,2);eq(summary.ignored,{example:1,replay:3,other:1});
eq(summary.groups.length,1);
eq(Run.score(summary.groups[0].A),{total:1,finishes:1,falls:0,median:5.117});
eq(Run.median([4,1,9,2]),3);
eq(Run.median([4,1,9]),4);
eq(Run.median([]),null);
eq(Run.score([]).median,null);
eq(Run.readSession('\ufeff'+data.replaceAll('\n','\r\n')),rows);
for(const bad of ['','not first play',data.replace('Live,','Live;'),data.replace('5.117','NaN'),data.replace('5.117','-1'),data.replace('5.117','Infinity'),data.replace('Example,','Invalid,'),data.replace('true','YES'),data.replace('Pace','<img>'),data.split('\n')[0],data.replace('01-Fork','09-Custom'),data.replace('01-Fork','01-Fork,extra'),data.replace('Pace','Rookie'),data.replace('2.50 m','3.50 m')]){
    assert.throws(()=>Run.readSession(bad));count++;
}
const schema=data.trim().split('\n')[0];
const csvFor=arr=>schema+'\n'+arr.map(r=>schema.split(',').map(k=>r[k]).join(',')).join('\n');
const edited=JSON.parse(fs.readFileSync(path.join(R,'Workshop.json'))).runs.filter(r=>r.row).map(r=>r.row);
const groups=Run.summarise(Run.readSession(csvFor(edited)));
eq(groups.count,6);eq(groups.groups.length,3);
for(const g of groups.groups){eq(g.test[2],'Right');eq(g.A.length,1);eq(g.B.length,1);}
const maps=JSON.parse(file('Data','Courses.json'));
for(let i=0;i<maps.length;i++){
    const map=maps[i];
    const pair=[0,1].map(v=>({...rows[2],course:map.key,version:v?'B':'A',choice:map.choices[v],variable:map.experiment,step_m:i===1?(.18+.1*v):.235,radius_m:i===2?.3+.05*v:.3,jump_mps:i===4?6.2+1.6*v:7.3,camera_m:i===3?3.1+2*v:4.2,result:v?'fall':'finish'}));
    const original=Run.summarise(Run.readSession(csvFor(pair)));
    eq(original.groups.length,1);
    eq(Run.score(original.groups[0].B),{total:1,finishes:0,falls:1,median:null});
    for(const changed of [{tester:'Rook'},{no_arrows:'false'},{run_mps:5.5},{gravity:19},{camera_m:pair[1].camera_m+.25},{jump_mps:pair[1].jump_mps+.2}]){
        const moved=[pair[0],{...pair[1],...changed}];
        eq(Run.summarise(Run.readSession(csvFor(moved))).groups.length,2);
    }
}
const cards=Array.from(file('Guide','Parts.html').matchAll(/<article class="part" data-group="([^"]+)" data-solid="([^"]+)" id="([^"]+)">([\s\S]*?)<\/article>/g));
eq(cards.length,121);
function select(q='',g='',s=''){
   return cards.filter(([,family,solid,id,content])=>Filter(content.replace(/<[^>]*>/g,' ')+' '+family,family,solid,q,g,s)).map(a=>a[3]);
}
eq(select().length,121);
eq(select('','', 'solid').length,109);
eq(select('','', 'paint').length,12);
eq(select('RISE 0.150','Stairs','solid'),['Rise-15']);
eq(select('1.45 CLEAR','Passages','solid').includes('Height-145'),true);
eq(select('1.45 CLEAR','Passages','paint'),[]);
eq(select('xxxzzz'),[]);
eq(select('','Stairs','solid').length,8);
eq(select('gap','Signals','paint').length,6);
const report={checks:count,session:'pass',rejected_bad_files:14,recipe_sessions:groups.count,tested_pairs:maps.length,part_cards:cards.length,filters:'pass'};
fs.writeFileSync(path.join(R,'Guide.json'),JSON.stringify(report,null,2)+'\n');
console.log(report);
