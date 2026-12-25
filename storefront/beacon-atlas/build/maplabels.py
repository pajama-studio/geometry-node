from pathlib import Path
def patch(f,*changes):
 p=Path(f);s=p.read_text()
 for a,b in changes:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s)
patch('start.html',('<div class="waypoint"','<div id="mapPins" hidden aria-label="Numbered lights"></div>\n  <div class="waypoint"'))
patch('app.js',(' world.onrender=pin;', ''' const markers=pieces.slice(0,100).map(m=>{
   const el=document.createElement('button');el.className='mapPin';el.textContent=m.code;
   el.title=m.code+' · '+m.name;el.setAttribute('aria-label','Visit '+m.name);
   el.onclick=()=>choose(m.id,false);$('mapPins').append(el);return el;
 });
 function north(){
   const chart=$('mapPins');
   chart.hidden=!state.map||state.fallback||!state.ready;
   if(chart.hidden)return;
   const px=stage.clientWidth/world.width(),w=stage.clientWidth,h=stage.clientHeight;
   let font=Math.min(12,Math.max(8,3.13*px+3.74));
   const hits=[];
   for(let i=0;i<100;i++){
     const el=markers[i],m=pieces[i];
     const [x,y]=world.project(m.at);
     const off=x<13||y<9||x>w-13||y>h-9;
     let tiny=px<1.2 || hits.some(p=>Math.abs(p[0]-x)<font*2.47&&Math.abs(p[1]-y)<font*1.57);
     if(!tiny)hits.push([x,y]);
     el.hidden=off;el.classList.toggle('mini',tiny);
     el.style.cssText='font-size:'+font+'px;left:'+x+'px;top:'+y+'px';
   }
 }
 world.onrender=pin;'''),
 (' function pin(){',' function pin(){\n   north();'),
 ('  const m=pieces[state.id-1],solo=state.solo;', '  const m=pieces[state.id-1],solo=state.solo;\n  $("mapPins").hidden=!state.map||!state.ready||state.fallback;'),
 ('"Click a light to visit it"', '"Zoom for numbers · Click to visit"'),
 ('"The interactive atlas needs JavaScript."', '"The interactive atlas needs JavaScript."') if False else ('"Open the illustrated guide for the numbered map."', '"See the numbered map in the guide."'))
patch('atlas.css',('#model.grabbing{cursor:grabbing}', '''#model.grabbing{cursor:grabbing}
#mapPins{position:absolute;inset:0;pointer-events:none}
.mapPin{position:absolute;pointer-events:auto;transform:translate(-50%,-50%);color:#fffae9;background:#1b4146;border:1px solid #fff7d8;line-height:1.4;padding:0 .24em;font-family:ui-monospace,monospace;font-weight:650;border-radius:1em;box-shadow:0 1px 4px #3c281b44}
.mapPin.mini{width:8px;height:8px;overflow:hidden;color:transparent;background:#a93a26}
.mapPin:hover,.mapPin:focus-visible{background:#ae402b;color:#fff;z-index:3;min-height:18px;width:auto;height:auto;font-size:12px!important}
.mapPin:hover:not(:disabled){color:white}'''))

