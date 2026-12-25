// Wide Sample Book sticker, 150 x 50 mm (3:1, like an X/Twitter header):
// left = logo or name, middle = coloured block SAMPLE BOOK / NOT FOR SALE,
// right = For reference only · Property of Osho International (+ contact).
// Writes a 300-dpi PNG per name and one A4 PDF:
//   page 1 – one copy each of the four stickers, page 2 – Osho Decor x 5.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const out = path.join(__dirname, 'output');
const F = '../festival-posts/assets/fonts';

const NAMES = [
  { key: 'Osho_Decor', logo: '../festival-posts/assets/osho-decor-logo.png', logoW: '44mm',
    color: '#E20886', phone: '+91 98105 59026', mail: 'oshodecor@gmail.com' },
  { key: 'Vijay_Sharma', name: 'VIJAY<br>SHARMA', color: '#2F3542' },
  { key: 'Onestep', name: 'ONESTEP', color: '#2F3542' },
  { key: 'Osho_International', logo: '../osho-international-logo/output/Osho_International_Logo_Navy.svg',
    logoW: '38mm', color: '#1C2B5A', phone: '+91 98105 59026', mail: 'oshodecor@gmail.com' },
];

const wide = n => `<div class="wide" id="w-${n.key}" style="--c:${n.color}">
  <div class="l">${n.logo ? `<img src="${n.logo}" style="width:${n.logoW}" alt="">` : `<div class="nm">${n.name}</div>`}</div>
  <div class="m"><div class="sb">SAMPLE BOOK</div><div class="rule"></div><div class="nfs">NOT FOR SALE</div></div>
  <div class="r"><div class="ro">For reference only</div>
    <div class="po">Property of</div><div class="oi">Osho International</div>
    ${n.phone ? `<div class="ct">${n.phone}<br>${n.mail}</div>` : ''}</div>
</div>`;

const CSS = `
@font-face{font-family:PP;src:url(${F}/Poppins-Regular.ttf);font-weight:400}
@font-face{font-family:PP;src:url(${F}/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:PP;src:url(${F}/Poppins-SemiBold.ttf);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:PP,sans-serif;background:transparent}
.wide{width:150mm;height:50mm;border-radius:3mm;border:.45mm solid var(--c);background:#fff;overflow:hidden;
  display:grid;grid-template-columns:50mm 58mm 42mm}
.wide>div{display:flex;flex-direction:column;justify-content:center}
.l{align-items:center}
.nm{font-weight:600;font-size:15pt;line-height:1.25;letter-spacing:1.2mm;padding-left:1.2mm;color:var(--c);text-align:center}
.m{background:var(--c);color:#fff;align-items:center;text-align:center}
.sb{font-weight:600;font-size:15.5pt;letter-spacing:.9mm;padding-left:.9mm;line-height:1.1;white-space:nowrap}
.rule{width:40mm;height:.35mm;background:rgba(255,255,255,.6);margin:2.4mm 0}
.nfs{font-weight:600;font-size:12pt;letter-spacing:1.1mm;padding-left:1.1mm;line-height:1.1;white-space:nowrap}
.r{padding:0 4mm 0 5mm}
.ro{font-weight:600;font-size:9pt;color:#1A1A1A;line-height:1.2}
.po{font-size:7pt;color:#6E6E6E;margin-top:2.2mm;line-height:1.2}
.oi{font-weight:600;font-size:9pt;color:var(--c);line-height:1.25}
.ct{font-size:6.6pt;color:#1A1A1A;margin-top:2.4mm;line-height:1.45;font-weight:500}
@page{size:A4;margin:0}
.page{width:210mm;height:297mm;display:flex;flex-direction:column;align-items:center;justify-content:center;
  gap:9mm;page-break-after:always;position:relative}
.page .wide{outline:.2mm dashed #c8c8c8;outline-offset:1.5mm}
.cap{position:absolute;bottom:8mm;font:7pt Arial,sans-serif;color:#999}`;

(async () => {
  const browser = await chromium.launch();
  const tmp = path.join(__dirname, '_wide.html');
  const doc = body => `<html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${body}</body></html>`;

  fs.writeFileSync(tmp, doc(`<div style="padding:4mm;display:flex;flex-direction:column;gap:6mm;align-items:flex-start">${NAMES.map(wide).join('')}</div>`));
  const p = await browser.newPage({ viewport: { width: 800, height: 1200 }, deviceScaleFactor: 300 / 96 });
  await p.goto('file://' + tmp);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  for (const n of NAMES)
    await p.locator('#w-' + n.key).screenshot({ path: path.join(out, `Wide_Sample_Book_Sticker_${n.key}.png`), omitBackground: true });

  const od = NAMES[0];
  fs.writeFileSync(tmp, doc(
    `<section class="page">${NAMES.map(wide).join('')}<div class="cap">Sample Book stickers 150 × 50 mm – Osho Decor, Vijay Sharma, Onestep, Osho International · one each · actual size · cut along the dashed lines</div></section>` +
    `<section class="page" style="gap:6mm">${Array(5).fill(wide(od)).join('')}<div class="cap">Osho Decor Sample Book sticker 150 × 50 mm · 5 per A4 · actual size · cut along the dashed lines</div></section>`));
  const q = await browser.newPage();
  await q.goto('file://' + tmp);
  await q.evaluate(() => document.fonts.ready);
  await q.waitForTimeout(300);
  await q.pdf({ path: path.join(out, 'Wide_Sample_Book_Stickers_150x50mm.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  fs.unlinkSync(tmp);
  await browser.close();
})();
