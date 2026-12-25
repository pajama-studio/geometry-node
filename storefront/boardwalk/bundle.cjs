const fs=require('fs'),path=require('path'),esbuild=require('esbuild'),{K,W}=process.env;
const guide=path.join(K,'Guide');
fs.mkdirSync(guide,{recursive:true});
const theme=fs.existsSync('pajama-ui/bundle.cjs')?'./pajama-ui/bundle.cjs':'../pajama-ui/bundle.cjs';
require(theme).buildTokens(guide,path.join(W,'type'));
for(const [src,name] of [['start.html','START.html'],['boardwalk.css','Guide/Boardwalk.css']])fs.copyFileSync(src,path.join(K,name));
esbuild.buildSync({entryPoints:['bench.js'],outfile:path.join(guide,'Bench.js'),platform:'browser',nodePaths:[path.join(W,'webdev/node_modules')],format:'iife',bundle:true,legalComments:'inline',target:['es2021'],minify:true,sourcemap:false,charset:'utf8',banner:{js:'/* Boardwalk | MIT viewer. Three.js and program notices in SOFTWARE-LICENCE.txt. */'}});
console.log('Local viewer bundle',fs.statSync(path.join(guide,'Bench.js')).size)
