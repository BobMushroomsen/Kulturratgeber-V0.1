import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ladeDaten } from '../src/daten';
import { leseEreignis, tagAus, zeitstrahl, zustandAm } from '../src/jahreslauf';
import { formatiereWert } from '../src/format';
import type { Fachwert, KulturMitDaten } from '../src/schema';

const ordner = join(__dirname, '..', 'data');
const roh = Object.fromEntries(
  readdirSync(ordner).filter((d) => d.endsWith('.json')).map((d) => [d, JSON.parse(readFileSync(join(ordner, d), 'utf8'))]),
);
const { kulturen } = ladeDaten(roh);
const kultur = (id: string) => kulturen.find((k) => k.id === id) as KulturMitDaten;

describe('Jahreslauf', () => {
  it('liest DWD-Zeiträume, andere Texte nicht', () => {
    const f = (text: string) => ({ wert: { typ: 'text', text } }) as unknown as Fachwert;
    const e = leseEreignis(0, f('Bestellung (BBCH 00): Median 04.04.; mittlere Hälfte der Meldungen 27.03.–12.04.'));
    expect(e).toMatchObject({ phase: 'Bestellung', bbch: '00', aussaat: true, median: tagAus(4, 4) });
    expect(leseEreignis(0, f('Ernte: Median 30.07.; mittlere Hälfte der Meldungen 22.07.–07.08.'))?.ernte).toBe(true);
    expect(leseEreignis(0, f('Saat ab Ende Februar möglich.'))).toBeNull();
  });

  it('Zuckerrübe im Dezember: nicht auf dem Feld, nächster Schritt Aussaat', () => {
    const z = zustandAm(kultur('zuckerruebe'), tagAus(19, 12));
    expect(z.art).toBe('nichtAufDemFeld');
  });

  it('Winterweizen im Dezember: auf dem Feld nach dem Auflaufen, vor dem Schossen', () => {
    const z = zustandAm(kultur('winterweizen'), tagAus(19, 12));
    expect(z.art).toBe('aufDemFeld');
    if (z.art !== 'aufDemFeld') return;
    expect(z.letztes.bbch).toBe('10');
    expect(z.naechstes?.bbch).toBe('31');
    expect(z.tageBisErnte).toBeGreaterThan(150);
  });

  it('Zuckerrübe im August: Rübenkörper wächst, Ernte steht noch aus', () => {
    const k = kultur('zuckerruebe');
    const z = zustandAm(k, tagAus(15, 8));
    expect(z.art).toBe('aufDemFeld');
    if (z.art !== 'aufDemFeld') return;
    expect(z.stadien.map((i) => k.abschnitte.bbch.stadien[i].code)).toContain('40–49');
  });

  it('ohne DWD-Zeiträume (Ackerbohne, Triticale) gibt es keinen abgeleiteten Zustand', () => {
    expect(zustandAm(kultur('ackerbohne'), tagAus(1, 6)).art).toBe('ohneDaten');
    expect(zustandAm(kultur('wintertriticale'), tagAus(1, 6)).art).toBe('ohneDaten');
  });

  it('Zeitstrahl hat 24 Halbmonate und markiert Aussaat und Ernte', () => {
    const z = zeitstrahl(kultur('winterraps'), tagAus(19, 12));
    expect(z).toHaveLength(24);
    expect(z.filter((x) => x.heute)).toHaveLength(1);
    expect(z.find((x) => x.monat === 7 && x.haelfte === 1)?.aussaat).toBe(true); // 2. Augusthälfte
    expect(z.find((x) => x.monat === 6 && x.haelfte === 1)?.ernte).toBe(true); // 2. Julihälfte
    expect(z.find((x) => x.monat === 0)?.feld).toBe(true); // Januar: Winterraps steht auf dem Feld
  });
});

describe('Spannen mit negativen Zahlen', () => {
  it('werden mit „bis“ geschrieben', () => {
    expect(formatiereWert({ typ: 'spanne', von: -4, bis: -2 })).toBe('−4 bis −2');
    expect(formatiereWert({ typ: 'spanne', von: 6, bis: 12 })).toBe('6–12');
  });
});

describe('BBCH-Abbildungen', () => {
  it('jede eingetragene Datei liegt in public/', async () => {
    const { GRUPPEN, GRUPPE_DER_KULTUR, abbildungenFuer } = await import('../src/bbch-abbildungen');
    const { existsSync } = await import('node:fs');
    for (const g of Object.values(GRUPPEN))
      for (const a of g.abbildungen) expect(existsSync(join(__dirname, '..', 'public', a.datei)), a.datei).toBe(true);
    for (const id of Object.keys(GRUPPE_DER_KULTUR)) expect(kulturen.some((k) => k.id === id), id).toBe(true);
    expect(abbildungenFuer('winterweizen', '10–29')?.abbildungen.map((a) => a.code)).toEqual(['10', '11', '12', '13', '21', '23']);
  });

  it('jedes BBCH-Stadium jeder Kultur hat eine Zeichnung oder einen gekennzeichneten Ersatz', async () => {
    const { abbildungenFuer, ersatzFuer } = await import('../src/bbch-abbildungen');
    for (const k of kulturen) {
      if (!('abschnitte' in k)) continue;
      for (const st of k.abschnitte.bbch.stadien) {
        const eigene = abbildungenFuer(k.id, st.code)?.abbildungen.length ?? 0;
        expect(eigene > 0 || ersatzFuer(k.id, st.code) !== null, `${k.id} ${st.code}`).toBe(true);
      }
    }
    expect(ersatzFuer('winterweizen', '83–89')?.abbildung.code).toBe('73');
    expect(ersatzFuer('zuckerruebe', '00–09')?.abbildung.code).toBe('10');
  });
});
