const path=require("path"),fs=require("fs"),sharp=require("sharp");
const {K,W,M}=process.env;
const ls=JSON.parse(fs.readFileSync(path.join(W,'atlas-index.json'))).catalog.slice(0,100);
const w=2740,h=2410,scale=w/473;
const pins=ls.map(({code,at:[x,y]})=>{
 const cx=w/2+x*scale,cy=h/2-(y-19)*scale;
 return '<g transform="translate('+cx.toFixed(2)+','+cy.toFixed(2)+')"><circle r="20.9" fill="#fffcf0" stroke="#143b40" stroke-width="2.35"/><text y="6.2" text-anchor="middle" font-weight="700" font-family="Arial, sans-serif" font-size="18" fill="#173c3f">'+code+'</text></g>';
});
const svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+pins.join('')+'<g transform="translate(126 114)" fill="#163b40"><rect x="-21" y="-29" rx="17" width="497" height="131" fill="#fbf7e9"/><text font-family="Georgia,serif" x="4" y="36" font-size="56">Beacon Hill</text><text font-family="Arial,sans-serif" font-weight="600" letter-spacing="2.2" font-size="19" x="6" y="76">LIGHTHOUSE INDEX   /   001–100</text></g><g transform="translate(2559 184)" fill="#15373c"><circle r="76" fill="#fff9e8"/><path d="M0-25 24 39 0 22 -24 39Z"/><text text-anchor="middle" y="-37" font-size="26" font-family="Georgia,serif">N</text></g><g transform="translate(127 2244)" stroke="#15373c" stroke-width="4" fill="none"><rect stroke="none" x="-20" y="-55" width="355" height="87" rx="16" fill="#faf5e6"/><path d="M0-10v16h'+(scale*50).toFixed(1)+'v-16M'+(scale*25).toFixed(1)+'-8v14"/><text x="0" y="-18" fill="#163b40" stroke="none" font-family="Arial,sans-serif" font-size="23">0</text><text x="'+(scale*25-12).toFixed(1)+'" y="-18" fill="#163b40" stroke="none" font-family="Arial,sans-serif" font-size="23">25</text><text x="'+(scale*50-31).toFixed(1)+'" y="-18" fill="#163b40" stroke="none" font-family="Arial,sans-serif" font-size="23">50 m</text></g></svg>';
const src=path.join(W,'plates/07-Beacon-Hill-map.png');
const out=path.join(K,'Guide/Numbered-map.jpg');
sharp(src).composite([{input:Buffer.from(svg)}]).jpeg({quality:94,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(out)
.then(()=>{fs.copyFileSync(out,path.join(M,'21-Numbered-map.jpg'));console.log('Chart',ls.length,fs.statSync(out).size)})
.catch(e=>{console.error(e);process.exit(1)})
