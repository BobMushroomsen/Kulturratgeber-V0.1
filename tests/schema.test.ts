import { describe, expect, it } from 'vitest';
import { Fachwert } from '../src/schema';
import { parseHash } from '../src/route';
import { suche } from '../src/suche';
import { ladeDaten } from '../src/daten';

const basis = {
  id: 'x.y',
  bezeichnung: 'Test',
  wert: { typ: 'zahl', zahl: 1 },
  einheit: 'kg/ha',
  region: 'DE',
  quelle: 'duev',
  fundstelle: 'S. 1',
  url: 'https://example.org/a',
  stand: '2024-12-11',
  status: 'ungeprüft',
};

describe('Schema Fachwert', () => {
  it('akzeptiert einen vollständigen Wert', () => {
    expect(Fachwert.safeParse(basis).success).toBe(true);
  });
  it.each([
    ['ohne Quelle', { quelle: '' }],
    ['ohne URL', { url: 'keine-url' }],
    ['ohne Stand', { stand: '' }],
    ['Stand „offen“ bei echtem Wert', { stand: 'offen' }],
    ['unbekannte Region', { region: 'XX' }],
    ['unbekannter Status', { status: 'ok' }],
    ['Zahl ohne Einheit', { einheit: null }],
    ['umgekehrte Spanne', { wert: { typ: 'spanne', von: 5, bis: 1 } }],
  ])('lehnt ab: %s', (_, aenderung) => {
    expect(Fachwert.safeParse({ ...basis, ...aenderung }).success).toBe(false);
  });
  it('erlaubt Stand „offen“ nur bei Platzhaltern', () => {
    expect(Fachwert.safeParse({ ...basis, stand: 'offen', wert: { typ: 'platzhalter', geplant: 'LfL' } }).success).toBe(true);
  });
});

describe('Laden', () => {
  it('meldet fehlerhafte Dateien statt abzustürzen', () => {
    const r = ladeDaten({ '../data/quellen.json': [], '../data/kaputt.json': { id: 'kaputt' } });
    expect(r.fehler.map((f) => f.datei).sort()).toEqual(['kaputt.json', 'quellen.json']);
  });
});

describe('Routing', () => {
  it('liest Kultur und Abschnitt aus dem Hash', () => {
    expect(parseHash('#/kultur/winterweizen/bbch')).toEqual({ seite: 'kultur', id: 'winterweizen', abschnitt: 'bbch', variante: null });
    expect(parseHash('')).toEqual({ seite: 'start', suche: '' });
    expect(parseHash('#/?q=rost')).toEqual({ seite: 'start', suche: 'rost' });
  });
});

describe('Suche', () => {
  const { kulturen } = ladeDaten();
  it('findet Kulturen und Krankheiten, auch ohne Umlaute', () => {
    expect(suche(kulturen, 'weizen').some((t) => t.kulturId === 'winterweizen')).toBe(true);
    expect(suche(kulturen, 'gelbrost').some((t) => t.abschnittSlug === 'krankheiten')).toBe(true);
    expect(suche(kulturen, 'naehrstoff').length + suche(kulturen, 'nährstoff').length).toBeGreaterThan(0);
  });
});
