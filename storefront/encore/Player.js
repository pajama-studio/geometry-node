// One More Turn · Copyright 2026 Pajama Miniatures
// SPDX-License-Identifier: GPL-3.0-or-later
(()=>{'use strict';
 const one=id=>document.getElementById(id);
 const movie=one('player'),buttons=Array.from(document.querySelectorAll('[data-angle]')),cues=Array.from(document.querySelectorAll('[data-frame]'));
 const frame=one('frame'),rate=one('rate'),status=one('screen-status');
 const files={edit:'Film/One-More-Turn.mp4',wide:'Film/The-Landing.mp4'};
 const fps=24,count=216;
 let active='edit',pending=false,mark=1,counter=null;
 function current(){return Math.max(1,Math.min(count,Math.floor(movie.currentTime*fps+.00001)+1))}
 function go(n){return (Math.round(n)-1+.16)/fps}
 function display(){
    const i=pending?mark:current();
    frame.textContent=String(i).padStart(3,'0')+' / 216';
    for(const q of cues)q.setAttribute('aria-pressed',String(Number(q.dataset.frame)===i));
    const q=cues.filter(x=>+x.dataset.frame<=i).pop();
    status.textContent=q?q.getAttribute('aria-label'):'The landing';
 }
 function tick(){
   display();
   if(!movie.paused&&!movie.ended)counter=requestAnimationFrame(tick);else counter=null
 }
 function play(){movie.play().catch(()=>{one('fallback').hidden=false})}
 function seek(n){
   if(pending)return;
   movie.pause();mark=((n-1+count)%count)+1;
   movie.currentTime=go(mark);
   display();
 }
 function choose(button){
   const next=button.dataset.angle;
   if(active===next||pending)return;
   const running=!movie.paused&&!movie.ended;
   mark=current();pending=true;active=next;
   movie.pause();
   for(const b of buttons)b.setAttribute('aria-pressed',String(b===button));
   movie.setAttribute('aria-label',next==='edit'?'Short film with camera cuts':'Continuous wide view of the same action');
   movie.addEventListener('loadedmetadata',()=>{
      movie.playbackRate=+rate.value;
      movie.currentTime=go(mark);
      pending=false;
      if(running)play();else display();
   },{once:true});
   movie.src=files[active];
   movie.load();
 }
 movie.addEventListener('play',()=>{if(counter!==null)cancelAnimationFrame(counter);tick()});
 for(const event of ['loadedmetadata','seeked','pause','ended'])movie.addEventListener(event,display);
 movie.addEventListener('error',()=>{one('fallback').hidden=false;pending=false});
 for(const b of buttons)b.addEventListener('click',()=>choose(b));
 for(const cue of cues)cue.addEventListener('click',()=>seek(+cue.dataset.frame));
 one('back').onclick=()=>seek(current()-1);
 one('forward').onclick=()=>seek(current()+1);
 one('again').onclick=()=>{seek(1);play()};
 rate.addEventListener('change',()=>{movie.playbackRate=Number(rate.value)});
 for(const el of document.querySelectorAll('[data-js]'))el.hidden=false;
 display();
})();
