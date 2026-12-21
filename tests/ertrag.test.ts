import { describe, expect, it } from 'vitest';
import {
  agsHessen, EMZ_S, KREISE, LAENDER, LAENDER_OHNE_DATEN, MODELL, MODELL_DEUTSCHLAND, MODELL_INFO, MODELL_INFO_DEUTSCHLAND, regenOptimum, schaetze, wetterAusJahr,
  type Eingabe,
} from '../src/ertrag';
import { ERTRAGSPROGNOSEN as LISTE } from '../src/ertrag-liste';

const H = (name: string) => agsHessen(name)!;

const leer: Eingabe = {
  kreis: H('Werra-Meißner-Kreis'),
  erntejahr: 2027,
  wetter: { Tmin_Winter: null, T_MaiJuni: null, Kahlfrost_Tage: null },
  ackerzahl: null,
  ackerzahlKreis: null,
  sorteProzent: null,
  duengung: { art: 'unbekannt' },
};

describe('Ertragsschätzung', () => {
  it('ordnet die 18 hessischen Landkreise dem Original-Modell zu', () => {
    const hessen = Object.values(KREISE).filter((k) => k.quelle === 'hessen');
    expect(hessen).toHaveLength(18);
    for (const k of hessen) {
      expect(k.land).toBe('06');
      expect(k.daten).toBe(MODELL.kreise[k.name]);
      expect(Object.keys(k.daten.e).length, k.name).toBeGreaterThanOrEqual(11);
      expect(k.daten.j['2026'], k.name).toBeDefined();
    }
  });

  it('kennt Kreise aller Flächenländer, gruppiert nach Bundesland', () => {
    expect(LAENDER).toHaveLength(13);
    expect(LAENDER_OHNE_DATEN.sort()).toEqual(['Berlin', 'Bremen', 'Hamburg']);
    for (const l of LAENDER) {
      const namen = l.kreise.map((a) => KREISE[a].name);
      expect(new Set(namen).size, l.name).toBe(namen.length);
    }
    const alle = LAENDER.flatMap((l) => l.kreise);
    expect(new Set(alle).size).toBe(alle.length);
    expect(alle.length).toBe(Object.keys(KREISE).length);
    expect(alle.length).toBeGreaterThan(300);
    for (const l of LAENDER) for (const ags of l.kreise) expect(ags.slice(0, 2), ags).toBe(l.code);
    for (const k of Object.values(KREISE)) {
      expect(Object.keys(k.daten.e).length, k.name).toBeGreaterThanOrEqual(8);
      expect(k.rmse, k.name).toBeGreaterThan(3);
      const r = schaetze({ ...leer, kreis: k.ags });
      expect(r.mittel, k.name).toBeGreaterThan(40);
      expect(r.mittel, k.name).toBeLessThan(120);
    }
  });

  it('bundesweites Modell: Quellen, Status und Wetterwirkung mit gleichem Vorzeichen wie in Hessen', () => {
    expect(MODELL_INFO_DEUTSCHLAND.status).toBe('ungeprüft');
    expect(MODELL_INFO_DEUTSCHLAND.quellen.length).toBeGreaterThanOrEqual(4);
    expect(LISTE.winterweizen[0].status).toBe(MODELL_INFO_DEUTSCHLAND.status);
    expect(MODELL_INFO.status).toBe(LISTE.winterweizen[0].status);
    for (const m of ['Tmin_Winter', 'T_MaiJuni', 'Kahlfrost_Tage'] as const) {
      expect(Math.sign(MODELL_DEUTSCHLAND.beta[m]), m).toBe(Math.sign(MODELL.beta[m]));
    }
  });

  it('ohne Vergleichswert im Kreis bleibt der Boden außerhalb Hessens unbekannt', () => {
    const ags = LAENDER.find((l) => l.code === '09')!.kreise[0];
    const ohne = schaetze({ ...leer, kreis: ags, ackerzahl: 70 });
    expect(ohne.bodenZuschlag).toBeNull();
    const mit = schaetze({ ...leer, kreis: ags, ackerzahl: 70, ackerzahlKreis: 50 });
    expect(mit.bodenZuschlag).toBeCloseTo(20 * EMZ_S, 6);
  });

  it('liefert ohne Angaben einen plausiblen Wert mit breitem Band', () => {
    const r = schaetze(leer);
    expect(r.mittel).toBeGreaterThan(60);
    expect(r.mittel).toBeLessThan(80);
    expect(r.bis - r.von).toBeGreaterThan(15);
    expect(r.teile.reduce((a, t) => a + t.anteil, 0)).toBeCloseTo(1, 10);
    expect(r.unbekannt).toHaveLength(3);
  });

  it('macht das Band mit jeder Angabe schmaler', () => {
    const a = schaetze(leer);
    const b = schaetze({ ...leer, ackerzahl: 50 });
    const c = schaetze({ ...leer, ackerzahl: 50, sorteProzent: 100, duengung: { art: 'bedarf' } });
    const d = schaetze({ ...leer, ackerzahl: 50, sorteProzent: 100, duengung: { art: 'bedarf' }, wetter: wetterAusJahr(leer.kreis, 2026) });
    expect(b.sd).toBeLessThan(a.sd);
    expect(c.sd).toBeLessThan(b.sd);
    expect(d.sd).toBeLessThan(c.sd);
    expect(d.sd).toBeGreaterThanOrEqual(MODELL.rmseK);
  });

  it('rechnet Boden, Sorte und Düngung in die richtige Richtung', () => {
    const basis = schaetze({ ...leer, ackerzahl: 40, ackerzahlKreis: 40 }).mittel;
    expect(schaetze({ ...leer, ackerzahl: 60, ackerzahlKreis: 40 }).mittel).toBeCloseTo(basis + 20 * EMZ_S, 6);
    expect(schaetze({ ...leer, duengung: { art: 'rot' } }).duengAbzug).toBeCloseTo((2.5 / 30) * 40, 6);
    expect(schaetze({ ...leer, sorteProzent: 110 }).mittel).toBeGreaterThan(schaetze(leer).mittel);
    // strenger Kahlfrost senkt den Ertrag
    const mild = schaetze({ ...leer, wetter: { Tmin_Winter: -8, T_MaiJuni: 15, Kahlfrost_Tage: 0 } }).mittel;
    const hart = schaetze({ ...leer, wetter: { Tmin_Winter: -20, T_MaiJuni: 15, Kahlfrost_Tage: 8 } }).mittel;
    expect(hart).toBeLessThan(mild);
  });
});

describe('Ertragsschätzung wie im Original-Artefakt', () => {
  const runde = (x: number, d: number) => Number(x.toFixed(d));
  const mit = (e: Partial<Eingabe>): Eingabe => ({ ...leer, ...e });
  it('Modelldatei: Status und Quellen', () => {
    expect(MODELL_INFO.status).toBe('ungeprüft');
    expect(MODELL_INFO.quellen.length).toBeGreaterThanOrEqual(4);
  });
  // Sollwerte: mit dem Artefakt „Weizen-Ertragsschätzer Hessen“ (Version 1797781274-084d) im Browser berechnet.
  it.each([
    [mit({ kreis: H('Werra-Meißner-Kreis'), erntejahr: 2027 }), 69.1, 58, 80],
    [mit({ kreis: H('Wetteraukreis'), erntejahr: 2026, wetter: wetterAusJahr(H('Wetteraukreis'), 2012) }), 69.4, 59, 80],
    [mit({ kreis: H('Fulda'), erntejahr: 2027, wetter: { Tmin_Winter: -15.5, T_MaiJuni: null, Kahlfrost_Tage: 3 }, ackerzahl: 62, sorteProzent: 104, duengung: { art: 'rot' } }), 74.2, 65, 83],
    [mit({ kreis: H('Kassel'), erntejahr: 2028, wetter: { Tmin_Winter: null, T_MaiJuni: 17.1, Kahlfrost_Tage: null }, ackerzahl: 30, ackerzahlKreis: 45, duengung: { art: 'kg', kgUnterBedarf: 50 } }), 61.5, 51, 72],
    [mit({ kreis: H('Bergstraße'), erntejahr: 2010, sorteProzent: 96, duengung: { art: 'bedarf' } }), 69.3, 59, 80],
  ])('Fall %#', (e, mittel, von, bis) => {
    const r = schaetze(e);
    expect(runde(r.mittel, 1)).toBe(mittel);
    expect(runde(r.von, 0)).toBe(von);
    expect(runde(r.bis, 0)).toBe(bis);
  });
});

describe('Navigation mit Ertragsprognose', () => {
  it('nur Kulturen mit Modell bekommen die Auswahl Steckbrief / Ertragsprognose', async () => {
    const { hatErtragsprognose, ERTRAGSPROGNOSEN } = await import('../src/ertrag');
    expect(hatErtragsprognose('winterweizen')).toBe(true);
    expect(hatErtragsprognose('mais')).toBe(true);
    expect(hatErtragsprognose('winterraps')).toBe(false);
    expect(Object.keys(ERTRAGSPROGNOSEN).sort()).toEqual(['mais', 'winterroggen', 'winterweizen', 'zuckerruebe']);
    // Mais: Silomais verfügbar, Körnermais ohne Kreisdaten gesperrt
    expect(ERTRAGSPROGNOSEN.mais.map((p) => [p.variante, p.modell])).toEqual([['silomais', 'silomais'], ['koernermais', null]]);
  });
});

describe('Bundesweites Modell: Kreistrend, Regen und Bodenfeuchte-Vergleich', () => {
  const ags = '09162'; // München, Landkreis oder Stadt: beliebiger Nicht-Hessen-Kreis mit Daten
  const kreis = KREISE[ags] ?? Object.values(KREISE).find((k) => k.quelle === 'deutschland')!;
  const basis: Eingabe = { ...leer, kreis: kreis.ags };

  it('nutzt für jeden Kreis außerhalb der 18 hessischen einen eigenen, begrenzten Trend', () => {
    for (const k of Object.values(KREISE).filter((x) => x.quelle === 'deutschland')) {
      expect(k.daten.t, k.name).toBeTypeOf('number');
      expect(Math.abs(k.daten.t!), k.name).toBeLessThan(1.5);
    }
    const a = schaetze({ ...basis, erntejahr: 2026 }).mittel;
    const b = schaetze({ ...basis, erntejahr: 2027 }).mittel;
    expect(b - a).toBeCloseTo(kreis.daten.t!, 6);
  });

  it('hat beim Regen April–Juni ein Optimum zwischen 120 und 260 mm', () => {
    const opt = regenOptimum(MODELL_DEUTSCHLAND)!;
    expect(opt).toBeGreaterThan(120);
    expect(opt).toBeLessThan(260);
    const w = (r: number) => ({ Tmin_Winter: null, T_MaiJuni: null, Kahlfrost_Tage: null, Regen_AprJun: r });
    const beiOpt = schaetze({ ...basis, wetter: w(opt) }).mittel;
    expect(schaetze({ ...basis, wetter: w(opt - 80) }).mittel).toBeLessThan(beiOpt);
    expect(schaetze({ ...basis, wetter: w(opt + 80) }).mittel).toBeLessThan(beiOpt);
    expect(regenOptimum(MODELL)).toBeNull();
  });

  it('macht das Band mit bekanntem Regen schmaler und liefert Regen aus Vorjahren', () => {
    const ohne = schaetze(basis);
    const mit = schaetze({ ...basis, wetter: { ...basis.wetter, Regen_AprJun: kreis.daten.m.Regen_AprJun! } });
    expect(mit.sd).toBeLessThan(ohne.sd);
    expect(mit.bekannt).toContain('Regen April–Juni');
    expect(wetterAusJahr(kreis.ags, 2025).Regen_AprJun).toBeTypeOf('number');
    // Hessen-Original kennt keinen Regen: kein Eintrag als unbekannt
    expect(schaetze(leer).unbekannt).not.toContain('Regen April–Juni');
  });

  it('dokumentiert den Vergleich: gewähltes Modell besser als das bisherige, Bodenfeuchte ohne Gewinn', () => {
    const v = MODELL_DEUTSCHLAND.vergleich!;
    const gewaehlt = v.find((x) => x.variante.startsWith('Gewähltes'))!;
    const bisher = v.find((x) => x.variante.startsWith('Bisheriges'))!;
    expect(gewaehlt.rmse).toBe(MODELL_DEUTSCHLAND.rmseK);
    expect(gewaehlt.rmse).toBeLessThan(bisher.rmse);
    expect(gewaehlt.rmseVorwaerts!).toBeLessThan(bisher.rmseVorwaerts!);
    const boden = v.filter((x) => /Bodenfeuchte|Trockentage|Verdunstung/.test(x.variante));
    expect(boden.length).toBeGreaterThanOrEqual(4);
    for (const b of boden) expect(b.rmse, b.variante).toBeGreaterThanOrEqual(gewaehlt.rmse);
    expect(MODELL_INFO_DEUTSCHLAND.quellen.some((q) => /Bodenfeuchte/.test(q.titel))).toBe(true);
  });
});
