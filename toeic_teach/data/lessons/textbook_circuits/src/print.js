// Paged.js 조판이 끝날 때까지 기다린 뒤 PDF + 지정 페이지 PNG
const { chromium } = require('playwright');
(async () => {
  const [, , src, pdf, shots] = process.argv;
  const b = await chromium.launch({args:['--allow-file-access-from-files']});
  const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  await p.goto('file://' + src);
  await p.waitForFunction(() => window.__paged_done === true, null, { timeout: 300000 });
  const n = await p.$$eval('.pagedjs_page', e => e.length);
  console.log('pages', n);
  if (shots) {
    const want = shots === 'all' ? [...Array(n).keys()].map(i => i + 1) : shots.split(',').map(Number);
    const pages = await p.$$('.pagedjs_page');
    for (const k of want) {
      if (pages[k - 1]) await pages[k - 1].screenshot({ path: pdf.replace('.pdf', `_p${k}.png`) });
    }
  }
  await p.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
