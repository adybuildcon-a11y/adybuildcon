// Renders osho_nda.html to an A4 PDF with a running footer.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'osho_nda.html'));
  await page.pdf({
    path: path.join(__dirname, 'Osho_International_NDA_with_Witnesses.pdf'),
    format: 'A4',
    preferCSSPageSize: true,
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate:
      '<div style="width:100%;text-align:center;font-family:Arial,sans-serif;font-size:7.5pt;color:#666;">' +
      'Page <span class="pageNumber"></span> of <span class="totalPages"></span>' +
      '&nbsp;&nbsp;|&nbsp;&nbsp;Confidential — Osho International&nbsp;&nbsp;|&nbsp;&nbsp;oshodecor@gmail.com' +
      '&nbsp;&nbsp;|&nbsp;&nbsp;Initials: ________</div>',
  });
  await browser.close();
})();
