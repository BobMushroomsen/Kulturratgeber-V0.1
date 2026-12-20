import { describe, expect, it } from 'vitest';
import { KREISE, MODELL, MODELL_INFO, schaetze, wetterAusJahr, type Eingabe } from '../src/ertrag';

const leer: Eingabe = {
  kreis: 'Werra-Meißner-Kreis',
  erntejahr: 2027,
  wetter: { Tmin_Winter: null, T_MaiJuni: null, Kahlfrost_Tage: null },
  ackerzahl: null,
  ackerzahlKreis: null,
  sorteProzent: null,
  duengung: { art: 'unbekannt' },
};

describe('Ertragsschätzung', () => {
  it('kennt 18 hessische Landkreise mit Erträgen und Wetter', () => {
    expect(KREISE).toHaveLength(18);
    for (const k of KREISE) {
      expect(Object.keys(MODELL.kreise[k].e).length, k).toBeGreaterThanOrEqual(11);
      expect(MODELL.kreise[k].j['2026'], k).toBeDefined();
    }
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
    expect(schaetze({ ...leer, ackerzahl: 60, ackerzahlKreis: 40 }).mittel).toBeCloseTo(basis + 20 * MODELL.emzS, 6);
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
    [mit({ kreis: 'Werra-Meißner-Kreis', erntejahr: 2027 }), 69.1, 58, 80],
    [mit({ kreis: 'Wetteraukreis', erntejahr: 2026, wetter: wetterAusJahr('Wetteraukreis', 2012) }), 69.4, 59, 80],
    [mit({ kreis: 'Fulda', erntejahr: 2027, wetter: { Tmin_Winter: -15.5, T_MaiJuni: null, Kahlfrost_Tage: 3 }, ackerzahl: 62, sorteProzent: 104, duengung: { art: 'rot' } }), 74.2, 65, 83],
    [mit({ kreis: 'Kassel', erntejahr: 2028, wetter: { Tmin_Winter: null, T_MaiJuni: 17.1, Kahlfrost_Tage: null }, ackerzahl: 30, ackerzahlKreis: 45, duengung: { art: 'kg', kgUnterBedarf: 50 } }), 61.5, 51, 72],
    [mit({ kreis: 'Bergstraße', erntejahr: 2010, sorteProzent: 96, duengung: { art: 'bedarf' } }), 69.3, 59, 80],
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
    expect(hatErtragsprognose('mais')).toBe(false);
    expect(Object.keys(ERTRAGSPROGNOSEN)).toEqual(['winterweizen']);
  });
});
