// Vector geometry for the project seal. Keep the wordmark legible on light and dark pages.
const fs=require('fs'),path=require('path'),sharp=require('sharp');
const out=path.join(process.env.LAUNCH,'Quayside','Studio');
const sail='<path fill="#f5dbaf" d="M31 8v29H11Z"/><path fill="#f09256" d="M35 14v23h17Z"/><path fill="#ffedc9" d="M7 41h50l-7 9H14Z"/><path fill="none" stroke="#96c6bc" stroke-width="3" d="M13 55q5 -2 10 0t10 0t10 0t10 0"/>';
const icon='<rect x="0" y="0" width="64" height="64" rx="13" fill="#163c3c"/>'+sail;
const mark='<rect width="960" height="224" rx="38" fill="#143a38"/><rect x="7" y="7" width="946" height="210" rx="33" stroke="#f4dcaf" stroke-width="5" fill="none"/><g transform="translate(32,17) scale(2.9)">'+sail+'</g><text x="265" y="150" font-family="Georgia,serif" fill="#fff1cd" font-size="134" letter-spacing="8">Quayside</text><path stroke="#d6ac6d" stroke-width="4" d="M228 46V178"/>';
async function make(name,w,h,v,content){
 const str='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+v+'">'+content+'</svg>';
 fs.writeFileSync(path.join(out,name+'.svg'),str);
 await sharp(Buffer.from(str)).png().toFile(path.join(out,name+'.png'));
}
(async()=>{await make('Boat-mark',192,192,'64 64',icon);await make('Wordmark',960,224,'960 224',mark)})()
