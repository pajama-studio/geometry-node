// Original vector marks, drawn on a forty-unit grid for Bellwater Post.
const colors=[
 ['#165051','#eabb67','#f9eed4'],['#9e4130','#f3bb67','#faecd2'],
 ['#244f78','#92d3d1','#f7eed8'],['#2e6442','#cbd278','#f6f0d8'],
 ['#63324a','#e8ac67','#f9ead0'],['#954a24','#f3ba61','#faedd2'],
 ['#9b2930','#ffd082','#faecd4'],['#135872','#accfbe','#f7efd7'],
 ['#564273','#efac85','#f6ebd7'],['#233554','#edc366','#f9efd6']
]
function token(c,s,x,y,w,fg,gold){
 c.save();c.translate(x,y);c.scale(w/40,w/40);c.lineJoin='round';c.lineCap='round'
 const path=(points,col=fg,wide=2.3,fill=false)=>{
   c.beginPath();for(let k=0;k<points.length;k++){let q=points[k];if(!k)c.moveTo(...q);else if(q.length===4)c.quadraticCurveTo(...q);else if(q.length===6)c.bezierCurveTo(...q);else c.lineTo(...q)}
   if(fill){c.closePath();c.fillStyle=col;c.fill()}else{c.strokeStyle=col;c.lineWidth=wide;c.stroke()}
 }
 function circ(x,y,r,col=fg,w=2.45,solid=false){
  c.beginPath();c.arc(x,y,r,0,Math.PI*2)
  if(solid){c.fillStyle=col;c.fill()}else{c.strokeStyle=col;c.lineWidth=w;c.stroke()}
 }
 const patch=(pts,col)=>path(pts,col,1,true)
 const spot=(x,y,r,col=fg)=>circ(x,y,r,col,1,true)
 const wave=(y,d=15)=>path([[-d,y],[-d*.71,y-3,-d*.45,y],[-d*.16,y+2.7,d*.04,y],[d*.31,y-2.8,d*.56,y],[d*.85,y+2.5,d,y]],gold,1.95)
 if(s===1){
   patch([[-2,-16],[-2,3.3],[-16,3.3]],fg);patch([[.65,-11],[14,3.3],[.65,3.3]],gold)
   patch([[-18,6],[18,6],[11,11],[-12,11]],fg);wave(14)
 }else if(s===2){
   patch([[0,-6],[-14,-14,-19,2,-10,13],[-6,18,-4,15,0,15],[5,15,6,18,10,13],[19,2,14,-14,0,-6]],fg)
   path([[0,-4],[-1,-13,-6,-16]],gold,2.5);patch([[1,-9],[1,-16,6,-18,13,-17],[11,-10,7,-8,1,-9]],gold)
 }else if(s===3){
   patch([[-17,2],[-9,3],[0,1],[10,3],[17,2],[12,9],[-11,9]],fg)
   path([[-11,-1],[-11,-8],[11,-8],[11,-1]],gold,2.4)
   path([[-15,-9],[15,-9]],fg,2.8);path([[-3,-12],[-3,-17],[3,-17],[3,-12]],gold,2.2)
   for(let a of [-4,4])path([[a,-7],[a,-2]],gold,2)
   wave(13)
 }else if(s===4){
   path([[-8,16],[0,6,4,-8]],gold,2.1)
   patch([[3,-5],[2,-14,8,-18,15,-18],[15,-9,11,-5,3,-5]],fg)
   patch([[-1,1],[-12,1,-15,-7,-16,-13],[-7,-13,-1,-9,-1,1]],fg)
   patch([[-3,9],[1,0,9,-2,16,0],[12,9,4,11,-3,9]],gold)
 }else if(s===5){
   path([[-16,-14],[-3,-14]],fg,2.5);path([[-12,-12],[-12,1]],fg,3.3)
   patch([[-15,2],[-14,-3],[8,-3],[8,-6],[15,-6],[15,7],[-15,7]],fg)
   patch([[-4,-4],[-5,-14],[1,-14],[0,-4]],gold)
   path([[5,-7],[5,-12],[15,-12],[15,-6]],fg,2.45);path([[2,-13],[17,-13]],fg,2.1)
   for(let X of [-11,0,11])circ(X,12,3,gold,2.5)
 }else if(s===6){
   for(const [a,b,r] of [[-13,-3,-.43],[-5,-11,-.18],[5,-11,.18],[13,-3,.43]]){
    c.beginPath();c.ellipse(a,b,3.45,4.85,r,0,2*Math.PI);c.fillStyle=gold;c.fill()
   }
   patch([[0,-3],[-5,-3,-12,5,-12,10],[-12,18,-5,15,0,14],[5,15,12,18,12,10],[12,5,5,-3,0,-3]],fg)
 }else if(s===7){
   circ(0,0,15,fg,4.5);circ(0,0,8.9,fg,2.88)
   for(let j=0;j<4;j++){
     c.rotate(Math.PI/2);path([[-4,-16],[-2,-9],[2,-9],[4,-16]],gold,3.5,true)
   }
 }else if(s===8){
   circ(-11,6,7.55,fg,2.1);circ(11,6,7.55,fg,2.1)
   path([[-11,6],[-7,-5],[6,-5],[-1,6],[-11,6]],gold,1.9)
   path([[-1,6],[-7,-7],[-8,-10]],gold,2);path([[11,6],[4,-11],[10,-11]],gold,2.35)
   path([[-12,-10],[-5,-10]],fg,2.4)
 }else if(s===9){
   path([[-16,-10],[-16,12],[16,12],[16,-10],[-16,-10]],fg,2.4)
   path([[-15,-9],[0,3],[15,-9]],fg,2.45);path([[-15,11],[-6,2]],gold,1.9);path([[15,11],[6,2]],gold,1.9)
   spot(0,3,3.18,gold)
 }else if(s===10){
   patch([[-6,15],[-3,-4],[3,-4],[6,15]],fg)
   path([[-8,16],[8,16]],fg,2);path([[-6,-5],[6,-5]],fg,2.2)
   patch([[-6,-12],[0,-18],[6,-12]],fg);spot(0,-9,2.53,gold)
   for(let j of [1,-1])patch([[6*j,-9],[17*j,-14],[17*j,-5]],gold)
 }
 c.restore()
}
module.exports={colors,token}

