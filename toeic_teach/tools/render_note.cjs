const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto('file://'+process.argv[2]);await p.pdf({path:process.argv[3],format:'A4',printBackground:true});
const pages=await p.$$('.page');for(let i=0;i<pages.length;i++){await pages[i].screenshot({path:process.argv[3].replace('.pdf',`_p${i+1}.png`)});}
await b.close();})();
