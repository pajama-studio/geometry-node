const path=require('node:path'),fs=require('node:fs'),esbuild=require('esbuild');
const K=path.join(process.env.H,'Tidemarch'),G=path.join(K,'Guide');
const three=path.dirname(path.dirname(require.resolve('three')));
const guide=fs.existsSync('web/guide.html')?fs.readFileSync('web/guide.html','utf8'):'<p>Field guide.</p>';
fs.writeFileSync(path.join(K,'START.html'),fs.readFileSync('web/START.html','utf8').replace('<!-- FIELD GUIDE -->',guide));
fs.copyFileSync('web/styles.css',path.join(G,'styles.css'));
esbuild.buildSync({entryPoints:['web/worktable.mjs'],minify:true,bundle:true,legalComments:'inline',format:'iife',target:'es2022',outfile:path.join(G,'worktable.js'),nodePaths:[path.dirname(three)],define:{'process.env.NODE_ENV':'"production"'}})
