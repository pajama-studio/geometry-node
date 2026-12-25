'use strict';
const get=id=>document.getElementById(id);
function plan(){
 const x=+get("x").value,y=+get("y").value,r=+get("r").value,f=+get("f").value,w=2*r+3*x,d=2*r+3*y,dist=6*(x+y)+2*Math.PI*r;
 get("nx").value=x;get("ny").value=y;get("nf").value=f+" / "+(f/24).toFixed(1)+" s";
 const box=get("map");box.setAttribute("viewBox",[-4,-4,w+8,d+8].join(" "));
 for(const rail of box.querySelectorAll("rect")){
   const off=+rail.getAttribute("data-off");for(const [key,val] of Object.entries({x:-off,y:-off,width:w+2*off,height:d+2*off,rx:r+off}))rail.setAttribute(key,val);
 }
 get("corner").setAttribute("transform","translate(0 "+d+")");
 get("origin").setAttribute("transform","translate("+w/2+" "+d+")");
 const text=get("maptext");text.setAttribute("x",w/2);text.setAttribute("y",d/2+.45);text.textContent=w+" × "+d+" m";
 get("result").textContent="4 bends · "+2*(x+y)+" straights · "+dist.toFixed(2)+" m per lap · "+(24*dist/f).toFixed(2)+" m/s at 24 fps";
}
for(const id of ["x","y","r","f"])get(id).addEventListener("input",plan);
for(const id of ["default","circle","wide"])get(id).onclick=()=>{
 const vals={default:[3,3,6,480],circle:[0,0,6,240],wide:[6,2,9,720]}[id];
 ["x","y","r","f"].forEach((k,i)=>get(k).value=vals[i]);plan();
};
plan();
const buttons=Array.from(document.querySelectorAll("[data-image]"));
buttons.forEach(b=>b.onclick=()=>{
 buttons.forEach(q=>{q.classList.toggle("on",b===q);q.setAttribute("aria-pressed",String(b===q))});
 get("compare").src=b.dataset.image;get("compare").alt=b.dataset.note;get("carriage").textContent=b.dataset.note;
});
function search(){
 let n=0;
 const key=get("query").value.trim().toLowerCase().replaceAll("-"," "),filter=get("group").value;
 document.querySelectorAll("#parts article").forEach(c=>{
 c.hidden=!!((filter&&c.dataset.group!==filter)||!c.innerText.toLowerCase().replaceAll("-"," ").includes(key));if(!c.hidden)n++;
 });
 get("count").textContent=n+" / 43";get("empty").hidden=n>0;
}
get("query").oninput=search;get("group").onchange=search;
get("clear").onclick=()=>{get("query").value="";get("group").value="";search()};search();
