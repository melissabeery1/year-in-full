// Opens a Year in Full page from disk in Chrome's and Safari's engines and checks two things:
// it works offline (fonts, the cloud film, pictures or paintings load with no errors from the page's own policy),
// and it can't reach the internet (an outside picture and an outside request are both blocked).
//
//   npm install playwright && npx playwright install chromium webkit
//   node tests/page_offline_check.js path/to/year-in-full.html
const { chromium, webkit } = require('playwright');
const path = require('path');
const page = path.resolve(process.argv[2] || 'year-in-full.html');

(async () => {
  let failed = false;
  for (const [name, engine] of [['Chrome engine', chromium], ['Safari engine', webkit]]) {
    const browser = await engine.launch();
    const p = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    const outside = [];
    p.on('requestfinished', r => { if (/^https?:/.test(r.url())) outside.push(r.url()) });
    await p.addInitScript(() => { window.__blocked = []; document.addEventListener('securitypolicyviolation', e => window.__blocked.push(e.violatedDirective)) });
    await p.goto('file://' + page);
    await p.waitForTimeout(2500);
    const r = await p.evaluate(async () => {
      await document.fonts.ready;
      const ownBlocks = window.__blocked.slice();
      const broken = [...document.images].filter(i => !(i.complete && i.naturalWidth > 0)).length;
      const v = document.querySelector('video.sky');
      const img = new Image(); img.src = 'https://example.com/x.png'; document.body.append(img);
      let fetchBlocked = false;
      try { await fetch('https://example.com/') } catch (e) { fetchBlocked = true }
      await new Promise(res => setTimeout(res, 1500));
      return { ownBlocks, broken, video: !!(v && v.readyState >= 2), fetchBlocked };
    });
    const ok = !r.ownBlocks.length && !r.broken && r.video && r.fetchBlocked && !outside.length;
    failed = failed || !ok;
    console.log(`${ok ? 'PASS' : 'FAIL'} ${name}: page's own files blocked ${r.ownBlocks.length}, broken pictures ${r.broken}, ` +
      `cloud film ${r.video ? 'plays' : 'missing'}, outside request ${r.fetchBlocked ? 'blocked' : 'ALLOWED'}, outside loads ${outside.length}`);
    await browser.close();
  }
  process.exit(failed ? 1 : 0);
})();
