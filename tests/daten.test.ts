import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ladeDaten } from '../src/daten';
import { ABSCHNITTE, Fachwert, Kultur, Quellen, STAND_MUSTER, sammleFachwerte } from '../src/schema';

const ordner = join(__dirname, '..', 'data');
const dateien = readdirSync(ordner).filter((d) => d.endsWith('.json'));
const roh = Object.fromEntries(dateien.map((d) => [d, JSON.parse(readFileSync(join(ordner, d), 'utf8'))]));
const { kulturen, quellen, fehler } = ladeDaten(roh);

describe('Datendateien in /data', () => {
  it('es gibt quellen.json und mindestens eine Kultur', () => {
    expect(dateien).toContain('quellen.json');
    expect(dateien.length).toBeGreaterThan(1);
  });

  it.each(dateien)('%s entspricht dem Schema', (datei) => {
    const ergebnis = datei === 'quellen.json' ? Quellen.safeParse(roh[datei]) : Kultur.safeParse(roh[datei]);
    expect(ergebnis.success ? [] : ergebnis.error.issues).toEqual([]);
  });

  it('keine Lade- oder Verweisfehler (Quellen existieren, IDs eindeutig)', () => {
    expect(fehler).toEqual([]);
  });

  it('Dateiname entspricht der Kultur-ID', () => {
    for (const k of kulturen) expect(dateien).toContain(`${k.id}.json`);
  });
});

describe('Fachwerte', () => {
  const alle = kulturen.flatMap((k) => sammleFachwerte(k).map((f) => ({ kultur: k.id, f })));
  const quellUrl = new Map(quellen.map((q) => [q.id, q.url]));

  it('es werden Fachwerte gefunden', () => {
    expect(alle.length).toBeGreaterThan(0);
  });

  it('jeder Fachwert hat Quelle, URL und Stand (URL fehlt nur, wenn die Quelle keine hat)', () => {
    const maengel = alle.filter(({ f }) => {
      const quelleOk = typeof f.quelle === 'string' && quellUrl.has(f.quelle);
      const qUrl = quellUrl.get(f.quelle);
      const urlOk = qUrl ? typeof f.url === 'string' && /^https?:\/\/\S+$/.test(f.url) : f.url === undefined;
      const standOk =
        typeof f.stand === 'string' && (STAND_MUSTER.test(f.stand) || (f.stand === 'offen' && f.wert.typ === 'platzhalter'));
      return !(quelleOk && urlOk && standOk && f.fundstelle?.length > 0);
    });
    expect(maengel.map(({ kultur, f }) => `${kultur}: ${f.id}`)).toEqual([]);
  });

  it('jeder Fachwert hat Wert, Einheit (oder bewusst null), Region und Status', () => {
    for (const { f } of alle) {
      expect(Fachwert.safeParse(f).success, f.id).toBe(true);
      expect(['ungeprüft', 'geprüft']).toContain(f.status);
    }
  });

  it('jeder echte Wert (kein Platzhalter) hat ein Datum als Stand', () => {
    for (const { f } of alle) if (f.wert.typ !== 'platzhalter') expect(f.stand, f.id).toMatch(STAND_MUSTER);
  });

  it('N-Bedarfswerte sind als Ausgangswert gekennzeichnet', () => {
    for (const k of kulturen) {
      if (k.bearbeitung === 'in Vorbereitung') continue;
      const n = k.abschnitte.naehrstoffe.nBedarf;
      expect(n.hinweis).toMatch(/Ausgangswert/);
      expect(n.hinweis).toMatch(/keine Düngeempfehlung/);
      expect(n.zuUndAbschlaege.length).toBeGreaterThan(0);
    }
  });
});

const KULTUREN_V1 = [
  ['winterweizen', 'Winterweizen'],
  ['winterraps', 'Winterraps'],
  ['mais', 'Mais'],
  ['winterroggen', 'Winterroggen'],
  ['kartoffel', 'Kartoffel'],
  ['zuckerruebe', 'Zuckerrübe'],
  ['wintergerste', 'Wintergerste'],
  ['sommergerste', 'Sommergerste'],
  ['hafer', 'Hafer'],
  ['wintertriticale', 'Wintertriticale'],
  ['ackerbohne', 'Ackerbohne'],
] as const;

describe.each(KULTUREN_V1)('%s', (id, name) => {
  const k = kulturen.find((x) => x.id === id);
  const daten = () => {
    if (!k || k.bearbeitung === 'in Vorbereitung') throw new Error(`${name} fehlt`);
    return k;
  };

  it('ist vorhanden und hat Daten', () => {
    expect(k).toBeDefined();
    expect(k?.bearbeitung).not.toBe('in Vorbereitung');
  });

  it('hat alle 7 Abschnitte mit Inhalt', () => {
    const kultur = daten();
    expect(ABSCHNITTE).toHaveLength(7);
    for (const a of ABSCHNITTE) {
      const inhalt = kultur.abschnitte[a.key];
      expect(inhalt, a.titel).toBeDefined();
      expect(sammleFachwerte(inhalt).length, a.titel).toBeGreaterThan(0);
    }
  });

  it('enthält keine Platzhalter mehr', () => {
    const offen = sammleFachwerte(daten().abschnitte).filter((f) => f.wert.typ === 'platzhalter').map((f) => f.id);
    expect(offen).toEqual([]);
  });

  it('enthält N, P, K, Mg und S im Nährstoffabschnitt', () => {
    const n = daten().abschnitte.naehrstoffe;
    const themen = [n.nBedarf.ausgangswert.thema, ...n.angaben.map((a) => a.thema)].join(' ');
    for (const t of ['N-Bedarf', 'P₂O₅', 'K₂O', 'MgO', 'Schwefel']) expect(themen).toContain(t);
  });

  it('beschreibt mindestens 10 Krankheiten und Schädlinge, beide Arten vertreten', () => {
    const e = daten().abschnitte.krankheitenSchaedlinge.eintraege;
    expect(e.length).toBeGreaterThanOrEqual(10);
    expect(e.some((x) => x.art === 'Krankheit')).toBe(true);
    expect(e.some((x) => x.art === 'Schädling')).toBe(true);
  });

  it('nennt Vorfrucht und Folgefrucht', () => {
    const s = daten().abschnitte.standortFruchtfolge;
    expect(s.vorfrucht.geeignet.length + s.vorfrucht.ungeeignet.length).toBeGreaterThan(0);
    expect(s.folgefrucht.geeignet.length + s.folgefrucht.ungeeignet.length).toBeGreaterThan(0);
  });

  it('Vor- und Folgefrucht gelten bundesweit (Region DE)', () => {
    for (const k of kulturen) {
      if (k.bearbeitung === 'in Vorbereitung') continue;
      const s = k.abschnitte.standortFruchtfolge;
      const alle = [s.vorfrucht, s.folgefrucht].flatMap((e) => [...e.geeignet, ...e.ungeeignet]);
      expect(alle.filter((f) => f.region !== 'DE').map((f) => `${k.id}: ${f.id}`)).toEqual([]);
    }
  });

  it('hat 3 bis 5 Beispielsorten', () => {
    const n = daten().abschnitte.aussaat.beispielsorten.length;
    expect(n).toBeGreaterThanOrEqual(3);
    expect(n).toBeLessThanOrEqual(5);
  });
});
