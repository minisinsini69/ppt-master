const { chromium } = require('playwright');
(async () => {
  const [file, prefix] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
  await p.goto('file://' + file); await p.waitForTimeout(500);
  const pages = await p.$$('section.page');
  for (let i = 0; i < pages.length; i++) {
    const m = await pages[i].evaluate(el => { const r = el.getBoundingClientRect(); let m = 0; el.querySelectorAll('*').forEach(c => { if(!c.classList.contains('pnum') && !c.closest('.track')) m = Math.max(m, c.getBoundingClientRect().bottom - r.top); }); return Math.round(m); });
    console.log('page', i+1, m);
    await pages[i].screenshot({ path: `${prefix}${String(i+1).padStart(2,'0')}.png` });
  }
  await b.close();
})();
