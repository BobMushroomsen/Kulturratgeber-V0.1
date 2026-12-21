import { describe, expect, it } from 'vitest';
import { KULTURMODELLE, laenderVon, ladeModell, optimum, rmseKreis, schaetzeKultur, wetterJahr } from '../src/ertrag-kulturen';
import { ERTRAGSPROGNOSEN, prognoseFuer } from '../src/ertrag-liste';
import { parseHash, link } from '../src/route';

// Plausible Spannen der Kreisdurchschnitte (dt/ha): nur grobe Schranken gegen Rechen- oder Einheitenfehler.
const SPANNE = { winterroggen: [20, 110], silomais: [200, 750], zuckerruebe: [350, 1300] } as const;

describe.each(KULTURMODELLE)('Ertragsmodell %s', (id) => {
  it('Modelldatei: Status, Quellen, Merkmale und Liste passen zusammen', async () => {
    const d = await ladeModell(id);
    const M = d.modell;
    expect(d.status).toBe('ungeprüft');
    expect(d.einheit).toBe('dt/ha');
    expect(d.quellen.length).toBeGreaterThanOrEqual(3);
    for (const q of d.quellen) expect(q.url, q.titel).toMatch(/^https:\/\//);
    expect(M.merkmale.length).toBeGreaterThanOrEqual(2);
    for (const m of M.merkmale) {
      expect(M.beta[m.id], m.id).toBeTypeOf('number');
      if (m.quadrat) expect(M.beta[`${m.id}_q`], m.id).toBeTypeOf('number');
    }
    const p = Object.values(ERTRAGSPROGNOSEN).flat().find((x) => x.modell === id)!;
    expect(p.status).toBe(d.status);
    const { liste } = laenderVon(M);
    expect(p.gebiet).toBe(`${Object.keys(M.kreise).length} Kreise in ${liste.length} Bundesländern`);
  });

  it('jeder Kreis: genug Ertragsjahre und plausibler Schätzwert ohne Angaben', async () => {
    const M = (await ladeModell(id)).modell;
    const [lo, hi] = SPANNE[id];
    for (const [ags, k] of Object.entries(M.kreise)) {
      expect(ags.slice(0, 2)).toBe(k.land);
      expect(Object.keys(k.e).length, k.name).toBeGreaterThanOrEqual(8);
      const r = schaetzeKultur(M, ags, 2027, {});
      expect(r.mittel, k.name).toBeGreaterThan(lo);
      expect(r.mittel, k.name).toBeLessThan(hi);
      expect(r.von).toBeLessThan(r.mittel);
      expect(r.bis).toBeGreaterThan(r.mittel);
    }
  });

  it('Wetter senkt den Prüffehler und macht das Band schmaler', async () => {
    const M = (await ladeModell(id)).modell;
    expect(M.rmseK).toBeLessThan(M.rmseU);
    const ohne = M.vergleich.find((v) => v.variante.startsWith('Ohne Wetter'))!;
    expect(M.vergleich[0].rmse).toBeLessThan(ohne.rmse);
    expect(M.vergleich[0].rmseVorwaerts).toBeLessThan(ohne.rmseVorwaerts);
    const ags = Object.keys(M.kreise).find((a) => wetterJahr(M, a, 2018)[M.merkmale[0].id] != null)!;
    const r0 = schaetzeKultur(M, ags, 2018, {});
    const r1 = schaetzeKultur(M, ags, 2018, wetterJahr(M, ags, 2018));
    expect(r1.sd).toBeLessThan(r0.sd);
    expect(r1.sd).toBeCloseTo(rmseKreis(M, ags), 6);
  });

  it('Regen wirkt mit einem Optimum innerhalb der beobachteten Werte', async () => {
    const M = (await ladeModell(id)).modell;
    for (const m of M.merkmale.filter((x) => x.quadrat)) {
      const o = optimum(M, m.id);
      expect(o, m.id).not.toBeNull();
      const werte = Object.values(M.kreise).map((k) => k.m[m.id]);
      expect(o!).toBeGreaterThan(Math.min(...werte) * 0.5);
      expect(o!).toBeLessThan(Math.max(...werte) * 1.5);
    }
  });
});

describe('Sommerwetter wirkt in die erwartete Richtung', () => {
  it('Silomais: mehr Hitzetage senken den Ertrag', async () => {
    const M = (await ladeModell('silomais')).modell;
    expect(M.beta.Hitze_JunSep).toBeLessThan(0);
  });
  it('Zuckerrübe: ein wärmerer Sommer senkt den Ertrag', async () => {
    const M = (await ladeModell('zuckerruebe')).modell;
    expect(M.beta.T_JunAug).toBeLessThan(0);
  });
});

describe('Links zu den Ertragsprognosen', () => {
  it('Mais: Variante im Link, ohne Variante die erste verfügbare Prognose', () => {
    expect(link.kulturErtrag('mais', 'silomais')).toBe('#/kultur/mais/ertrag/silomais');
    expect(parseHash('#/kultur/mais/ertrag/silomais')).toEqual({ seite: 'kultur', id: 'mais', abschnitt: 'ertrag', variante: 'silomais' });
    expect(prognoseFuer('mais', 'silomais')?.modell).toBe('silomais');
    expect(prognoseFuer('mais', null)?.modell).toBe('silomais');
    expect(prognoseFuer('mais', 'koernermais')).toBeUndefined();
    expect(prognoseFuer('winterroggen', null)?.modell).toBe('winterroggen');
  });
});
