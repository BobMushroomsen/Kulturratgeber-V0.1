/**
 * Prüft die gebaute App bei 375 px Breite: kein seitliches Scrollen auf allen Seiten, in Hell und Dunkel.
 * Voraussetzung: `npm run build`. Startet `vite preview` selbst.
 * Optional: SCREENSHOTS=<ordner> speichert Bildschirmfotos.
 */
const { spawn } = require('node:child_process');
const { chromium } = require('playwright');
const fs = require('node:fs');

// Mit vorhandenen Wetterdaten (public/wetter, im Workflow täglich geholt) wird eine Station mit Bodentemperatur gewählt.
let STATION = null;
try {
  const i = JSON.parse(fs.readFileSync(`${__dirname}/../dist/wetter/index.json`, 'utf8'));
  STATION = (i.stationen.find((s) => s.boden) ?? i.stationen[0])?.id ?? null;
} catch {}

const PORT = 4173;
const BASIS = `http://localhost:${PORT}/`;
const ABSCHNITTE = ['standort', 'boden', 'aussaat', 'naehrstoffe', 'bbch', 'krankheiten', 'ernte'];
const KULTUREN = ['winterweizen', 'winterraps', 'mais', 'winterroggen', 'kartoffel', 'zuckerruebe', 'wintergerste', 'sommergerste', 'hafer', 'wintertriticale', 'ackerbohne'];
const SEITEN = ['#/', '#/?q=rost', '#/ertrag', '#/kultur/winterweizen/uebersicht', '#/kultur/winterweizen/ertrag', '#/kultur/winterroggen/ertrag', '#/kultur/mais/ertrag/silomais', '#/kultur/zuckerruebe/ertrag', '#/wetter', '#/quellen', '#/info', ...KULTUREN.flatMap((k) => [`#/kultur/${k}`, ...ABSCHNITTE.map((a) => `#/kultur/${k}/${a}`)])];

async function warteAufServer(url, versuche = 50) {
  for (let i = 0; i < versuche; i++) {
    try {
      const r = await fetch(url);
      if (r.ok) return;
    } catch {}
    await new Promise((r) => setTimeout(r, 200));
  }
  throw new Error('Vorschau-Server startet nicht');
}

(async () => {
  const server = spawn('npx', ['vite', 'preview', '--port', String(PORT), '--strictPort'], { stdio: 'ignore' });
  let fehler = 0;
  try {
    await warteAufServer(BASIS);
    const browser = await chromium.launch();
    for (const thema of ['dunkel', 'hell']) {
      const ctx = await browser.newContext({ viewport: { width: 375, height: 812 }, deviceScaleFactor: 1, serviceWorkers: 'block' });
      await ctx.addInitScript(([t, st]) => {
        localStorage.setItem('ks-thema', t);
        if (st) localStorage.setItem('ks-wetterstation', st);
      }, [thema, STATION]);
      const page = await ctx.newPage();
      for (const s of SEITEN) {
        await page.goto(BASIS + s);
        await page.waitForSelector('.app');
        await page.waitForLoadState('networkidle');
        if (s.includes('/ertrag')) await page.waitForSelector('.ertrag-leiste', { timeout: 15000 }); // Modell wird nachgeladen
        // Alle aufklappbaren Bereiche öffnen, damit auch deren Inhalt geprüft wird.
        await page.evaluate(() => document.querySelectorAll('details').forEach((d) => (d.open = true)));
        const m = await page.evaluate(() => ({
          scroll: document.documentElement.scrollWidth,
          // Elemente, die über den rechten Rand ragen (ausgenommen Inhalte in eigenen Scroll-Containern und Unsichtbares)
          breit: [...document.querySelectorAll('body *')]
            .filter((e) => {
              const r = e.getBoundingClientRect();
              if (r.width === 0 || r.height === 0 || r.right <= window.innerWidth + 0.5) return false;
              for (let p = e.parentElement; p; p = p.parentElement) {
                const o = getComputedStyle(p).overflowX;
                if (o === 'auto' || o === 'scroll' || o === 'hidden' || o === 'clip') return false;
              }
              return !e.classList.contains('nur-sr');
            })
            .slice(0, 3)
            .map((e) => `${e.tagName.toLowerCase()}.${e.className}`),
        }));
        const ok = m.scroll <= 375 && m.breit.length === 0;
        if (!ok) fehler++;
        console.log(`${ok ? 'OK  ' : 'FEHLER'} ${thema.padEnd(6)} ${s.padEnd(34)} scrollWidth=${m.scroll}${ok ? '' : ' ' + m.breit.join(', ')}`);
        if (process.env.SCREENSHOTS) {
          const name = `${thema}-${s.replace(/[^a-z0-9]+/gi, '_') || 'start'}.png`;
          await page.screenshot({ path: `${process.env.SCREENSHOTS}/${name}`, fullPage: true });
        }
      }
      await ctx.close();
    }
    await browser.close();
  } finally {
    server.kill();
  }
  if (fehler) {
    console.error(`\n${fehler} Seite(n) scrollen seitlich bei 375 px.`);
    process.exit(1);
  }
  console.log('\nAlle Seiten passen bei 375 px ohne seitliches Scrollen.');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
