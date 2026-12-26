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
  // PDF 책갈피용: 차례 항목 → 쪽 번호(0부터)
  const outline = await p.evaluate(() => {
    const pages = [...document.querySelectorAll('.pagedjs_page')];
    return [...document.querySelectorAll('.toc li')].map(li => {
      const a = li.querySelector('a'); const id = a.getAttribute('href').slice(1);
      const el = document.getElementById(id);
      const pg = el ? pages.indexOf(el.closest('.pagedjs_page')) : -1;
      return { lv: li.classList.contains('t1') ? 1 : 2, title: li.querySelector('.tn').textContent.trim() + ' ' + li.querySelector('.tt').textContent.trim(), page: pg };
    });
  });
  require('fs').writeFileSync(pdf.replace('.pdf', '_outline.json'), JSON.stringify(outline));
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
