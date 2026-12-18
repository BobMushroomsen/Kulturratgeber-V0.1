/** Erzeugt die PNG-Symbole aus icons-quelle/*.svg (Aufruf: node scripts/icons.cjs). */
const { chromium } = require('playwright');
const { readFileSync } = require('node:fs');
const ziele = [
  ['icons-quelle/icon.svg', 'public/icon-192.png', 192],
  ['icons-quelle/icon.svg', 'public/icon-512.png', 512],
  ['icons-quelle/icon-maskable.svg', 'public/icon-maskable-512.png', 512],
  ['icons-quelle/icon.svg', 'public/apple-touch-icon.png', 180],
  ['icons-quelle/icon.svg', 'public/favicon-32.png', 32],
];
(async () => {
  const browser = await chromium.launch();
  for (const [quelle, ziel, g] of ziele) {
    const page = await browser.newPage({ viewport: { width: g, height: g }, deviceScaleFactor: 1 });
    const svg = readFileSync(quelle, 'utf8').replace('<svg ', `<svg width="${g}" height="${g}" `);
    await page.setContent(`<html><body style="margin:0;background:#000">${svg}</body></html>`);
    await page.screenshot({ path: ziel, clip: { x: 0, y: 0, width: g, height: g } });
    await page.close();
    console.log(ziel);
  }
  await browser.close();
})();
