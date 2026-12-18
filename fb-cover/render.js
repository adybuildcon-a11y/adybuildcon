// Renders cover.html to PNG: 1640x624 (Facebook cover size) and a 2x version.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  for (const [scale, name] of [[1, 'Osho_Decor_Facebook_Cover_1640x624.png'],
                               [2, 'Osho_Decor_Facebook_Cover_HD_3280x1248.png']]) {
    const page = await browser.newPage({ viewport: { width: 1640, height: 624 }, deviceScaleFactor: scale });
    await page.goto('file://' + path.join(__dirname, 'cover.html'));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(__dirname, 'output', name) });
    await page.close();
  }
  await browser.close();
})();
