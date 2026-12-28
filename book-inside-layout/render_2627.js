// Renders output/inside_2627.html to the 26-27 book PDF (one page per card).
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'output', 'inside_2627.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(__dirname, 'output', 'Osho_Decor_New_Book_26-27_Inside_Spreads.pdf'),
                   preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
