import { describe, expect, it } from 'vitest';
import { KREISE, MODELL, schaetze, wetterAusJahr, type Eingabe } from '../src/ertrag';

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
