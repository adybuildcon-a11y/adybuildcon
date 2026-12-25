// Named versions of the Sample Book sticker (one copy each): Vijay Sharma, Onestep,
// Osho International.  Same layout as sticker.html; the brand line is a logo or the
// name in lettering, in that name's colour.  Writes a 300-dpi PNG of each sticker and
// one A4 PDF with the three rectangles (85x50 mm, actual size).
const { chromium } = require('playwright');
const path = require('path');
const out = path.join(__dirname, 'output');
const F = '../festival-posts/assets/fonts';

const NAMES = [
  { key: 'Vijay_Sharma', name: 'VIJAY SHARMA', prop: 'Vijay Sharma', color: '#2F3542', foot: null },
  { key: 'Onestep', name: 'ONESTEP', prop: 'Onestep', color: '#2F3542', foot: null },
  { key: 'Osho_International', logo: '../osho-international-logo/output/Osho_International_Logo_Navy.svg',
    prop: 'Osho International', color: '#1C2B5A', foot: '+91 98105 59026<b>|</b>oshodecor@gmail.com' },
];

const esc = s => s.replace(/&/g, '&amp;');

function rect(n) {
  const head = n.logo
    ? `<img class="logo" src="${n.logo}" alt="${n.prop}">`
    : `<div class="name">${n.name}</div>`;
  const foot = n.foot ? `<div class="foot">${n.foot}</div>` : '';
  return `<div class="rect${n.foot ? '' : ' nofoot'}" id="rect-${n.key}" style="--c:${n.color}">${head}
  <div class="band">SAMPLE BOOK</div><div class="nfs">NOT FOR SALE</div>
  <div class="note">For display &amp; reference only · Property of ${esc(n.prop)}</div>${foot}</div>`;
}

function round(n) {
  const head = n.logo
    ? `<image href="${n.logo}" x="120" y="168" width="310" height="80"/>`
    : `<text x="275" y="232" text-anchor="middle" font-family="PP" font-weight="600" font-size="${n.name.length > 9 ? 40 : 50}" fill="${n.color}" letter-spacing="4">${n.name}</text>`;
  return `<svg class="round" id="round-${n.key}" viewBox="0 0 550 550" xmlns="http://www.w3.org/2000/svg">
  <defs><path id="ring-${n.key}" d="M 275,275 m -236,0 a 236,236 0 1,1 472,0 a 236,236 0 1,1 -472,0"/></defs>
  <circle cx="275" cy="275" r="273" fill="${n.color}"/><circle cx="275" cy="275" r="199" fill="#fff"/>
  <circle cx="275" cy="275" r="188" fill="none" stroke="${n.color}" stroke-width="2.5"/>
  <text font-family="PP" font-weight="600" font-size="35" fill="#fff" letter-spacing="3">
    <textPath href="#ring-${n.key}" textLength="1468" lengthAdjust="spacing">SAMPLE BOOK  •  NOT FOR SALE  •  SAMPLE BOOK  •  NOT FOR SALE  •</textPath></text>
  ${head}
  <text x="275" y="318" text-anchor="middle" font-family="PP" font-weight="600" font-size="44" fill="#1A1A1A" letter-spacing="3">NOT FOR SALE</text>
  <text x="275" y="362" text-anchor="middle" font-family="PP" font-weight="400" font-size="21" fill="#6E6E6E" letter-spacing="1">For display &amp; reference only</text>
</svg>`;
}

const CSS = `
@font-face{font-family:PP;src:url(${F}/Poppins-Regular.ttf);font-weight:400}
@font-face{font-family:PP;src:url(${F}/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:PP;src:url(${F}/Poppins-SemiBold.ttf);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}
body{background:transparent;font-family:PP,sans-serif}
.rect{width:85mm;height:50mm;border-radius:3mm;background:#fff;border:.45mm solid var(--c);
  overflow:hidden;display:flex;flex-direction:column;align-items:center;position:relative}
.rect .logo{height:10mm;margin-top:3mm;margin-bottom:-.4mm}
.rect .name{margin-top:4.2mm;font-weight:600;font-size:16pt;letter-spacing:1.4mm;padding-left:1.4mm;color:var(--c);line-height:1.15}
.rect .band{width:100%;margin-top:2.6mm;background:var(--c);color:#fff;text-align:center;
  font-weight:600;font-size:15.5pt;letter-spacing:1.6mm;line-height:10.5mm;padding-left:1.6mm}
.rect .nfs{margin-top:2mm;font-weight:600;font-size:15pt;letter-spacing:1.3mm;color:#1A1A1A;padding-left:1.3mm;line-height:1.1}
.rect .note{margin-top:1.1mm;font-size:6.4pt;color:#6E6E6E;letter-spacing:.15mm}
.rect .foot{position:absolute;bottom:2.2mm;font-size:6.4pt;color:#1A1A1A;font-weight:500}
.rect .foot b{color:var(--c);font-weight:600;margin:0 1.2mm}
.rect.nofoot{justify-content:center}
.rect.nofoot .name{margin-top:0}
.rect.nofoot .note{margin-bottom:1mm}
.round{width:55mm;height:55mm;display:block}
.page{width:210mm;height:297mm;display:flex;flex-direction:column;align-items:center;justify-content:center;
  gap:12mm;page-break-after:always;position:relative}
.cap{position:absolute;bottom:8mm;font:7pt Arial,sans-serif;color:#999}
.cut{outline:.2mm dashed #c8c8c8;outline-offset:1.5mm}
.round.cut{border-radius:50%}
@page{size:A4;margin:0}`;

(async () => {
  const browser = await chromium.launch();
  const base = 'file://' + __dirname + '/';
  // PNGs
  const p = await browser.newPage({ viewport: { width: 1200, height: 2400 }, deviceScaleFactor: 300 / 96 });
  await p.setContent(`<html><head><style>${CSS} body{padding:4mm;display:flex;flex-direction:column;gap:6mm}</style></head><body>`
    + NAMES.map(n => rect(n)).join('') + '</body></html>', { waitUntil: 'load' });
  await p.goto('data:text/html,'); // reset, then load via file URL so relative images resolve
  const fs = require('fs');
  const tmp = path.join(__dirname, '_names.html');
  fs.writeFileSync(tmp, `<html><head><meta charset="utf-8"><style>${CSS} body{padding:4mm;display:flex;flex-direction:column;gap:6mm;align-items:flex-start}</style></head><body>`
    + NAMES.map(n => rect(n)).join('') + '</body></html>');
  await p.goto(base + '_names.html');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  for (const n of NAMES) {
    await p.locator('#rect-' + n.key).screenshot({ path: path.join(out, `Sample_Book_Sticker_${n.key}_Rectangle.png`), omitBackground: true });
  }
  // PDF: one page per name, actual size, cut guides
  fs.writeFileSync(tmp, `<html><head><meta charset="utf-8"><style>${CSS} .rect{outline:.2mm dashed #c8c8c8;outline-offset:1.5mm}</style></head><body>`
    + `<section class="page">` + NAMES.map(n => rect(n)).join('')
    + `<div class="cap">Sample Book stickers – Vijay Sharma, Onestep, Osho International · 85 × 50 mm · actual size · cut along the dashed lines</div></section>`
    + '</body></html>');
  const q = await browser.newPage();
  await q.goto(base + '_names.html');
  await q.evaluate(() => document.fonts.ready);
  await q.waitForTimeout(300);
  await q.pdf({ path: path.join(out, 'Sample_Book_Stickers_Vijay_Sharma_Onestep_Osho_International.pdf'),
                format: 'A4', printBackground: true, preferCSSPageSize: true });
  fs.unlinkSync(tmp);
  await browser.close();
})();
