// Renders output/agenda.html to an A4 PDF with page numbers.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'output', 'agenda.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: path.join(__dirname, 'output', 'Osho_International_Marketing_Meeting_Agenda.pdf'),
    format: 'A4', preferCSSPageSize: true, printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate:
      '<div style="width:100%;text-align:center;font-family:Arial,sans-serif;font-size:7pt;color:#8a90a0;">' +
      'Osho International  |  Weekly Marketing Team Meeting  |  Page <span class="pageNumber"></span> of <span class="totalPages"></span></div>',
  });
  await browser.close();
})();
