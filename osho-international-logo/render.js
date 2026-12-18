// Renders each SVG in output/ to a transparent PNG at its declared size
// (logos 10x the viewBox, so about 2600 px wide).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const out = path.join(__dirname, 'output');
  const browser = await chromium.launch();
  for (const f of fs.readdirSync(out).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(out, f), 'utf8');
    const w = +svg.match(/width="(\d+)"/)[1], h = +svg.match(/height="(\d+)"/)[1];
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await page.screenshot({ path: path.join(out, f.replace('.svg', '.png')), omitBackground: true,
                            clip: { x: 0, y: 0, width: w, height: h } });
    await page.close();
  }
  await browser.close();
})();
