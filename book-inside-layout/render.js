// Renders output/inside_original.html and inside_new.html to PDFs (one page per book).
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  for (const [v, name] of [['original', 'Sample_Book_Inside_ORIGINAL_Layout.pdf'],
                           ['new', 'Sample_Book_Inside_NEW_Layout_Big_Box_Up.pdf']]) {
    const page = await browser.newPage();
    await page.goto('file://' + path.join(__dirname, 'output', `inside_${v}.html`));
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(__dirname, 'output', name), preferCSSPageSize: true, printBackground: true });
    await page.close();
  }
  await browser.close();
})();
