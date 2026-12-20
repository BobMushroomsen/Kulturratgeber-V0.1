import { describe, expect, it } from 'vitest';
import { ERTRAGSMODELL, KREISE, schaetze, wetterAusJahr, type Eingabe } from '../src/ertrag';

const leer = { Tmin_Winter: null, T_MaiJuni: null, Kahlfrost_Tage: null };
const basis = (e: Partial<Eingabe> & { kreis: string; jahr: number }): Eingabe => ({
  wetter: leer, ackerzahl: null, vergleichswert: null, sorte: null, duengung: { art: 'unbekannt' }, ...e,
});
const runde = (x: number, d: number) => Number(x.toFixed(d));

describe('Ertragsschätzung Winterweizen Hessen', () => {
  it('Modelldatei: 18 Kreise, Status ungeprüft, Quellen genannt', () => {
    expect(KREISE).toHaveLength(18);
    expect(ERTRAGSMODELL.status).toBe('ungeprüft');
    expect(ERTRAGSMODELL.quellen.length).toBeGreaterThanOrEqual(4);
  });

  // Sollwerte: mit dem Original-Artefakt „Weizen-Ertragsschätzer Hessen“ (Version 1797781274-084d) im Browser berechnet.
  it.each([
    [basis({ kreis: 'Werra-Meißner-Kreis', jahr: 2027 }), 69.1, 58, 80],
    [basis({ kreis: 'Wetteraukreis', jahr: 2026, wetter: wetterAusJahr('Wetteraukreis', '2012') }), 69.4, 59, 80],
    [basis({ kreis: 'Fulda', jahr: 2027, wetter: { Tmin_Winter: -15.5, T_MaiJuni: null, Kahlfrost_Tage: 3 }, ackerzahl: 62, sorte: 104, duengung: { art: 'rot' } }), 74.2, 65, 83],
    [basis({ kreis: 'Kassel', jahr: 2028, wetter: { Tmin_Winter: null, T_MaiJuni: 17.1, Kahlfrost_Tage: null }, ackerzahl: 30, vergleichswert: 45, duengung: { art: 'eigen', kgUnterBedarf: 50 } }), 61.5, 51, 72],
    [basis({ kreis: 'Bergstraße', jahr: 2010, sorte: 96, duengung: { art: 'bedarf' } }), 69.3, 59, 80],
  ])('rechnet wie das Original (%#)', (e, mu, lo, hi) => {
    const r = schaetze(e);
    expect(runde(r.mu, 1)).toBe(mu);
    expect(runde(r.lo, 0)).toBe(lo);
    expect(runde(r.hi, 0)).toBe(hi);
    expect(r.anteile.reduce((s, t) => s + t.anteil, 0)).toBeCloseTo(1, 6);
  });
});
