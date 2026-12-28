// Renders missing_codes_form.html to an A4 PDF.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'missing_codes_form.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, 'output', 'Missing_Shade_Codes_Form_Ecoluxe_Dimout.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
