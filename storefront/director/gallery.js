
// SPDX-License-Identifier: GPL-3.0-or-later
// Find a two-person story by cast, role, equipment or timing cue.
(()=>{
  const by=id=>document.getElementById(id);
  const search=by('pairSearch'),reset=by('clearSearch'),items=[...by('scene-grid').querySelectorAll('article')];
  const strip=s=>s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[’']/g,'');
  const lines=Scenes.map((take,i)=>{
    const names=[take.left,take.right].map(n=>Ensemble[n-1]);
    return strip([String(i+1).padStart(2,'0'),take.title,take.story,...names.flatMap(p=>[String(p.number).padStart(3,'0'),p.person,p.job,p.kit,p.moment,p.note])].join(' '));
  });
  function update(){
    const raw=strip(search.value.trim()).replace(/\s+/g,' ');
    const keys=raw.split(' ').filter(Boolean);
    const title=keys.length>1&&Scenes.some(t=>strip(t.title).replace(/^(a|an|the) /,'')===raw);
    let found=0;
    for(const [i,row] of items.entries()){
      row.hidden=title?!strip(Scenes[i].title).includes(raw):!keys.every(word=>lines[i].includes(word));
      if(!row.hidden)found++;
    }
    by('pairCount').textContent=found?found+' of '+items.length+(found===1?' match':' matches'):'No matches. Try a first name or a prop.';
    reset.disabled=!search.value;
  }
  reset.onclick=()=>{search.value='';update();search.focus()};
  search.addEventListener('input',update);
  search.addEventListener('keydown',event=>{
    if(event.key==='Enter'){
      const hit=items.find(item=>!item.hidden);
      if(hit){event.preventDefault();hit.querySelector('button').click();by('scene').focus({preventScroll:true})}
    }
  });
  update();
})();

