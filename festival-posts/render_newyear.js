// Renders the three New Year 2027 posts in new-year-2027.html to 1080x1350 PNGs.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1500 } });
  await page.goto('file://' + path.join(__dirname, 'new-year-2027.html'));
  await page.waitForSelector("body[data-ready='1']");
  await page.waitForTimeout(300);
  for (const [id, name] of [['od', '10-osho-decor-new-year-2027'], ['sig', '11-osho-signature-new-year-2027'],
                            ['os', '12-onestep-new-year-2027']]) {
    await page.locator('#' + id).screenshot({ path: path.join(__dirname, 'output', name + '.png') });
  }
  await browser.close();
})();
