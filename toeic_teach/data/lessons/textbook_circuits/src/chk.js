const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({args:['--allow-file-access-from-files']});
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2]);
  await p.waitForFunction(() => window.__paged_done, null, {timeout: 300000});
  const r = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('.pagedjs_page').forEach((pg, i) => {
      const ab = pg.querySelector('.pagedjs_page_content').getBoundingClientRect();
      const ns = [...pg.querySelectorAll('.mn')].map(n => n.getBoundingClientRect()).sort((a,b)=>a.top-b.top);
      ns.forEach((r, k) => {
        if (r.height > 300) out.push(`p${i+1} tall note ${r.height|0}`);
        if (r.bottom > ab.bottom + 1) out.push(`p${i+1} below bottom`);
        if (r.top < ab.top - 1) out.push(`p${i+1} above top`);
        if (k && r.top < ns[k-1].bottom + 2) out.push(`p${i+1} overlap`);
      });
      // overflowing figures / content wider than area
      pg.querySelectorAll('.fig svg, table, .keq, .eq').forEach(e => { const q = e.getBoundingClientRect(); if (q.right > ab.right + 2 || q.left < ab.left - 2) out.push(`p${i+1} wide ${e.tagName}.${e.className} ${(q.width|0)}`); });
    });
    return out;
  });
  console.log(r.length ? r.join('\n') : 'all clean');
  await b.close();
})();
