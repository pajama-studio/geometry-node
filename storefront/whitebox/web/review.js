'use strict';
// First Play, offline session review. See SOFTWARE.txt.
const columns = 'input,course,version,variable,choice,tester,result,route,seconds,jumps,last_jump_m,run_mps,gravity,jump_mps,radius_m,height_m,step_m,camera_m,no_arrows'.split(',');
const courses = ['01-Fork','02-Cadence','03-Profile','04-Crosscut','05-Reach','06-Workshop','07-Circuit'];
const variants = [['Gap width','2.50 m','3.50 m'],['Step assist','0.18 m','0.28 m'],['Extra radius','0 cm','+5 cm'],['Camera reach','3.10 m','5.10 m'],['Jump velocity','6.20 m/s','7.80 m/s'],['Cover position','Left','Centre'],['Last gate','1.85 m','1.65 m']];
function readSession(s) {
    if (typeof s !== 'string' || s.length > 8*1024*1024) throw Error('Choose a First Play CSV under 8 MB.');
    const lines = s.replace(/^\ufeff/,'').trim().split(/\r?\n/);
    if (lines.shift() !== columns.join(',')) throw Error('Choose an original First Play CSV saved with K.');
    if (!lines.length) throw Error('There are no events in this file.');
    if (lines.length>25000) throw Error('Use a session with at most 25,000 events.');
    return lines.map((line,i) => {
        // First Play writes only single-line, comma-free fields.
        const fields=line.split(',');
        const invalid=() => {throw Error('Unexpected data in row '+(i+2)+'. Export a fresh file with K.');};
        if (fields.length!==columns.length || fields.some(v=>v.length>160 || !v.length)) invalid();
        const r = Object.fromEntries(columns.map((c,j)=>[c,fields[j]]));
        const test = variants[courses.indexOf(r.course)];
        if (!test || !['A','B'].includes(r.version) || r.variable!==test[0] || (r.choice!==test[r.version==='A'?1:2] && !(r.course==='06-Workshop' && r.version==='B' && r.choice==='Right')) ||
            !['Example','Live','Replay'].includes(r.input) || !['Pip','Pace','Rook'].includes(r.tester) ||
            !['false','true'].includes(r.no_arrows) || !/^[a-z ]+$/.test(r.result)) invalid();
        for(const c of columns.slice(8,18)){
            if(!/^\d+(?:\.\d+)?$/.test(r[c]) || !Number.isFinite(+r[c])) invalid();
            r[c]=Number(r[c]);
        }
        if (!Number.isInteger(r.jumps) || r.seconds<=0 || r.height_m<=0 || r.run_mps<=0 || r.radius_m<=0) invalid();
        return r;
    });
}
function median(values){
    if (!values.length) return null;
    const a = values.slice().sort((a,b)=>a-b);
    const m = Math.floor(a.length/2);
    return a.length%2?a[m]:(a[m-1]+a[m])/2;
}
function summarise(rows) {
    const groups = new Map();
    const ignored={example:0,replay:0,other:0};
    let count=0;
    for (const row of rows){
        if (row.input!=='Live'){ignored[row.input.toLowerCase()]++;continue;}
        if (row.result!=='finish' && row.result!=='fall'){ignored.other++;continue;}
        count++;
        // Compare equivalent settings after removing the deliberate A/B offset.
        const b=row.version==='B', course=courses.indexOf(row.course);
        const settings=[row.run_mps,row.gravity,row.jump_mps-(course===4 && b?1.6:0),row.radius_m-(course===2 && b ? 0.05 : 0),row.height_m,row.step_m-(course===1 && b ? 0.10 : 0),row.camera_m-(course===3 && b?2:0)].map(n=>Number(n.toFixed(4)));
        const key=[row.course,row.tester,row.no_arrows,...settings].join('/');
        if(!groups.has(key)) groups.set(key,{title:row.course, tester:row.tester, paint:row.no_arrows==='false', settings, test:variants[course], A:[],B:[]});
        const group=groups.get(key);
        if(row.course==='06-Workshop' && row.version==='B') group.test=['Cover position','Left',row.choice];
        group[row.version].push(row);
    }
    return {groups:Array.from(groups.values()),ignored,count};
}
function score(rows) {
    const times = rows.filter(r=>r.result==='finish').map(r=>r.seconds);
    const middle=median(times);
    return {total:rows.length, finishes:times.length, falls:rows.length-times.length, median:middle};
}
if (typeof module !== 'undefined') module.exports={readSession,summarise,score,median};
if (typeof document !== 'undefined') {
    const byId=id=>document.getElementById(id);
    const file=byId('csv'), view=byId('results'), status=byId('status');
    const tag=(parent,kind,text)=>{
        const el=document.createElement(kind);
        if(text!==undefined) el.textContent=text;
        parent.appendChild(el);
        return el;
    };
    function render(csv,label) {
        view.replaceChildren();
        let rows, report;
        try {rows=readSession(csv);report=summarise(rows);}
        catch(e){status.textContent=e.message;return;}
        const n=report.ignored;
        const plural=(amount,word)=>amount+' '+word+(amount===1?'':'s');
        status.textContent=label+'   ·   '+plural(report.count,'completed live attempt')+'. Excluded '+plural(n.example,'example')+', '+plural(n.replay,'replay')+' and '+plural(n.other,'interrupted run')+'.';
        if (!report.count) tag(view,'p','Try a live run. Cross the finish or fall into a gap, then press K again.');
        for(const group of report.groups.slice(0,100)) {
            const article=tag(view,'article');
            tag(article,'h3',group.title+'   /   '+group.tester+'   /   '+group.test[0]);
            const s=group.settings;
            tag(article,'p','A baseline   ·   '+s[0]+' m/s run   ·   '+s[1]+' m/s² gravity   ·   '+s[2]+' m/s jump   ·   '+s[3]+' m radius   ·   '+s[5]+' m step   ·   '+s[6]+' m camera   ·   paint '+(group.paint?'on':'off')).className='fine';
            const wrap=tag(article,'div');
            wrap.className='table-wrap';
            const grid=tag(wrap,'table');
            const h=tag(tag(grid,'thead'),'tr');
            for (const title of ['Version','Attempts','Finishes','Falls','Median finish']) tag(h,'th',title).scope='col';
            const body=tag(grid,'tbody');
            for(const v of ['A','B']) {
                const a=score(group[v]),row=tag(body,'tr');
                tag(row,'th',v+' · '+group.test[v==='A'?1:2]).scope='row';
                for (const val of [a.total, a.finishes, a.falls, a.median===null?'—':a.median.toFixed(3)+' s']) tag(row,'td',val);
            }
            const routes = Array.from(new Set([...group.A,...group.B].map(r=>r.route)));
            if(routes.length>1 || (routes.length===1 && routes[0]!=='open')){
                const summary=['A','B'].filter(v=>group[v].length).map(v=>{
                    const totals=new Map();
                    for(const run of group[v]) totals.set(run.route,(totals.get(run.route)||0)+1);
                    return v+'   ·   '+Array.from(totals).slice(0,15).map(([route,n])=>route+' × '+n).join(', ');
                });
                tag(article,'p','Routes taken   /   '+summary.join('     /     ')).className='fine';
            }
            if (!group.A.length || !group.B.length) tag(article,'p','Press Q to try the other version with the same settings.').className='fine';
        }
        if(report.groups.length>100) tag(view,'p','The first 100 combinations are displayed. The CSV contains all rows.');
        const replayRows=rows.filter(r=>r.input!=='Live');
        if(replayRows.length){
            const aside=tag(view,'details');
            aside.open=!report.count;
            tag(aside,'summary','Examples and replays ('+replayRows.length+')');
            tag(aside,'p','These runs are excluded from the live comparison. A fall time is the moment the controller reset.'+(replayRows.length>100?' Showing the most recent 100 rows.':'')).className='fine';
            const wrap=tag(aside,'div');wrap.className='table-wrap';
            const t=tag(wrap,'table');
            const h=tag(tag(t,'thead'),'tr');
            for(const k of ['Input','Course','Runner','Version','Route','Outcome','Time'])tag(h,'th',k).scope='col';
            const body=tag(t,'tbody');
            for(const r of replayRows.slice(-100)){
                const tr=tag(body,'tr');
                tag(tr,'th',r.input).scope='row';
                const val=r.course==='04-Crosscut'?r.camera_m.toFixed(2)+' m':r.course==='05-Reach'?r.jump_mps.toFixed(2)+' m/s':r.choice;
                for(const cell of [r.course,r.tester,r.version+' · '+val,r.route,r.result,r.seconds.toFixed(3)+' s'])tag(tr,'td',cell);
            }
        }
    }
    let change=0;
    file.addEventListener('change',async()=>{
        const cur=++change, chosen=file.files[0];
        if(!chosen) return;
        view.replaceChildren();
        if(chosen.size>8*1024*1024){status.textContent='Choose a CSV under 8 MB.';file.value='';return;}
        try {
            const text=await chosen.text();
            if(cur===change) render(text,chosen.name);
        }catch(e){if(cur===change) status.textContent='Could not read this file.';}
        finally{if(cur===change) file.value='';}
    });
    byId('demo').onclick=()=>{change++;file.value='';render(byId('sample').textContent,'Scripted example');};
    byId('clear').onclick=()=>{change++;view.replaceChildren();file.value='';status.textContent='No file selected.';};
    byId('print').onclick=()=>window.print();
    const notes=document.querySelectorAll('textarea');
    for(const note of notes) note.addEventListener('input',()=>{note.style.height='auto';note.style.height=note.scrollHeight+4+'px';});
    byId('save').onclick=()=>{
        const sections=Array.from(view.querySelectorAll('details'));
        const previous=sections.map(el=>el.open);
        for(const el of sections)el.open=true;
        const lines=['FIRST PLAY   /   PLAYTEST NOTES','',status.textContent,view.innerText];
        sections.forEach((el,i)=>{el.open=previous[i];});
        for(const note of notes) lines.push('',note.labels[0].querySelector('span').textContent,note.value);
        const url=URL.createObjectURL(new Blob([lines.join('\n')+'\n'],{type:'text/plain;charset=utf-8'}));
        const link=document.createElement('a');
        link.href=url; link.download='First-Play-notes.txt';link.click();
        setTimeout(()=>URL.revokeObjectURL(url),1000);
    };
}
