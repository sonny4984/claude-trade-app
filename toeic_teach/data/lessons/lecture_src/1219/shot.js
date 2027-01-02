const {chromium}=require('playwright');const fs=require('fs');
const S=JSON.parse(fs.readFileSync('scenes.json'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(let i=0;i<S.length;i++){const s=S[i];
const html=`<html><head><meta charset="utf-8"><style>body{margin:0;width:1280px;height:720px;background:#fff;font-family:"WenQuanYi Zen Hei";position:relative;overflow:hidden}
.top{height:64px;background:#123c8c;color:#fff;font-size:30px;line-height:64px;padding-left:36px}.n{position:absolute;right:30px;top:0;color:#bcd}
svg{position:absolute;top:64px;left:0}svg text{font-family:"WenQuanYi Zen Hei"}
.sub{position:absolute;bottom:0;left:0;right:0;height:72px;background:rgba(20,30,50,.9);color:#fff;font-size:28px;line-height:72px;text-align:center}</style></head>
<body><div class="top">${s.title}<span class="n">전자공학 기초 4.6 · ${i+1}/${S.length}</span></div>
<svg width="1280" height="584" viewBox="0 0 1280 620">${s.svg}</svg><div class="sub">${s.sub}</div></body></html>`;
await p.setContent(html);await p.screenshot({path:`f${i}.png`});}
await b.close();})();
