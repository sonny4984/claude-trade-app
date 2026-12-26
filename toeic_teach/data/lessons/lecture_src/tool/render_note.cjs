// node render_note.js in.html out.pdf  → out.pdf + <out>_p{i}.png (794x1123)
const {chromium}=require('playwright');const {pathToFileURL}=require('url');
(async()=>{const [,,i,o]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto(pathToFileURL(require('path').resolve(i)).href);
await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true});
let k=0;for(const e of await p.$$('.page')){k++;const over=await e.evaluate(x=>x.scrollHeight-x.clientHeight);if(over>1)console.log('OVERFLOW p'+k,over);await e.screenshot({path:o.replace(/\.pdf$/,`_p${k}.png`)});}
await b.close();})();
