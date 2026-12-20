const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
  await p.goto('file:///home/user/ppt-master/projects/banmal_lesson/layout.html');
  await p.waitForTimeout(500);
  const pages = await p.$$('section.page');
  for (let i = 0; i < pages.length; i++) {
    const over = await pages[i].evaluate(el => { const r = el.getBoundingClientRect(); let m = 0; el.querySelectorAll('*').forEach(c => { if(!c.classList.contains('pnum')) m = Math.max(m, c.getBoundingClientRect().bottom - r.top); }); return Math.round(m); });
    console.log('page', i+1, 'content bottom', over, '/ 1123');
    await pages[i].screenshot({ path: `/home/user/ppt-master/projects/banmal_lesson/page_${i+1}.png` });
  }
  await b.close();
})();
