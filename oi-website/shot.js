// Screenshots of the site for checking: desktop full page and phone.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const base = 'file://' + path.join(__dirname, 'site');
  const out = process.argv[2];
  let p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  await p.goto(base + '/index.html'); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out + '/web-desktop.png', fullPage: true });
  await p.goto(base + '/privacy-policy.html');
  await p.screenshot({ path: out + '/web-privacy.png', fullPage: true });
  p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto(base + '/index.html'); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out + '/web-mobile.png', fullPage: true });
  const overflow = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
  console.log('mobile horizontal overflow:', overflow);
  await b.close();
})();
