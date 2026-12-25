'use strict';
// First Play, offline part browser. See SOFTWARE.txt.
function filterPart(text, family, collision, words, group, solid) {
    if (group && family !== group) return false;
    if (solid && collision !== solid) return false;
    return words.toLowerCase().trim().split(/\s+/).every(word=>text.toLowerCase().includes(word));
}
if(typeof module !== 'undefined') module.exports=filterPart;
if (typeof document !== 'undefined') {
    const search = document.querySelector('#search');
    const family = document.querySelector('#family');
    const solid = document.querySelector('#collision');
    const status = document.querySelector('#count');
    const parts = Array.from(document.querySelectorAll('.part')).map(el=>({
        el, text:el.textContent.replace(/\s+/g,' ')+' '+el.dataset.group
    }));
    function apply(){
        let n=0;
        for (const {el,text} of parts) {
            const show=filterPart(text,el.dataset.group,el.dataset.solid,search.value,family.value,solid.value);
            el.hidden=!show;
            if(show)n++;
        }
        status.textContent=n ? n+' of '+parts.length+' parts' : 'No matches. Try a shorter term or reset the filters.';
    }
    for(const el of [search,family,solid]) el.addEventListener('input',apply);
    document.querySelector('#reset').onclick=()=>{search.value=family.value=solid.value='';apply();search.focus();};
    apply();
}
