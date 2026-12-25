// Sample Book sticker: transparent 300-dpi PNGs of each sticker, and an A4 print PDF
// (10 rectangles 85x50 mm), with light cut guides.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const out = path.join(__dirname, 'output');

(async () => {
  const browser = await chromium.launch();
  // PNGs at 300 dpi (CSS px are 96 dpi)
  const page = await browser.newPage({ viewport: { width: 1200, height: 600 }, deviceScaleFactor: 300 / 96 });
  await page.goto('file://' + path.join(__dirname, 'sticker.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.locator('#rect').screenshot({ path: path.join(out, 'Osho_Decor_Sample_Book_Sticker_Rectangle.png'), omitBackground: true });

  // A4 sheets built from the same markup
  const html = fs.readFileSync(path.join(__dirname, 'sticker.html'), 'utf8');
  const rect = html.match(/<div class="rect" id="rect">[\s\S]*?<\/div>\n<\/div>|<div class="rect" id="rect">[\s\S]*?<div class="foot">[\s\S]*?<\/div>\s*<\/div>/)[0];
  const round = html.match(/<svg class="round"[\s\S]*?<\/svg>/)[0];
  const style = html.match(/<style>[\s\S]*?<\/style>/)[0];
  const cell = (inner, w, h) => `<div class="cell" style="width:${w}mm;height:${h}mm">${inner}</div>`;
  const sheet = (inner, w, h, cols, rows) =>
    `<section class="sheet"><div class="grid" style="grid-template-columns:repeat(${cols},${w}mm)">` +
    Array.from({ length: cols * rows }, () => cell(inner, w, h)).join('') + '</div></section>';
  const doc = `<!doctype html><html><head><meta charset="utf-8">${style}<style>
    @page{size:A4;margin:0}
    body{padding:0;display:block;background:#fff}
    .sheet{width:210mm;height:297mm;display:flex;align-items:center;justify-content:center;page-break-after:always;position:relative}
    .grid{display:grid;gap:6mm 8mm}
    .cell{outline:.2mm dashed #c8c8c8;outline-offset:1.5mm;display:flex;align-items:center;justify-content:center}
    .cell .round{width:55mm;height:55mm}
    .cap{position:absolute;bottom:6mm;width:100%;text-align:center;font:7pt Arial,sans-serif;color:#999}
  </style></head><body>
  ${sheet(rect.replace(' id="rect"', ''), 85, 50, 2, 5).replace('</section>', '<div class="cap">Osho Decor · Sample Book sticker 85 × 50 mm · 10 per A4 · cut along the dashed lines</div></section>')}
  </body></html>`;
  fs.writeFileSync(path.join(__dirname, 'sheet.html'), doc);
  const p2 = await browser.newPage();
  await p2.goto('file://' + path.join(__dirname, 'sheet.html'));
  await p2.evaluate(() => document.fonts.ready);
  await p2.waitForTimeout(300);
  await p2.pdf({ path: path.join(out, 'Osho_Decor_Sample_Book_Stickers_A4.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
})();
