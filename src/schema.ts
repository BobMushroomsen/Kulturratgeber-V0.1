import { z } from 'zod';

/** Regionen: Deutschland, die 16 Bundesländer und „International“ (nur für Erkennungsmerkmale). */
export const REGIONEN = {
  DE: 'Deutschland',
  BW: 'Baden-Württemberg',
  BY: 'Bayern',
  BE: 'Berlin',
  BB: 'Brandenburg',
  HB: 'Bremen',
  HH: 'Hamburg',
  HE: 'Hessen',
  MV: 'Mecklenburg-Vorpommern',
  NI: 'Niedersachsen',
  NW: 'Nordrhein-Westfalen',
  RP: 'Rheinland-Pfalz',
  SL: 'Saarland',
  SN: 'Sachsen',
  ST: 'Sachsen-Anhalt',
  SH: 'Schleswig-Holstein',
  TH: 'Thüringen',
  INT: 'International',
} as const;

export type RegionCode = keyof typeof REGIONEN;
const regionCodes = Object.keys(REGIONEN) as [RegionCode, ...RegionCode[]];
export const Region = z.enum(regionCodes);

/** Stand einer Quelle: Jahr, Jahr-Monat oder Datum (ISO). */
export const STAND_MUSTER = /^\d{4}(-\d{2}(-\d{2})?)?$/;

export const Status = z.enum(['ungeprüft', 'geprüft']);

export const Wert = z.discriminatedUnion('typ', [
  z.object({ typ: z.literal('zahl'), zahl: z.number() }),
  z.object({ typ: z.literal('spanne'), von: z.number(), bis: z.number() }),
  z.object({ typ: z.literal('text'), text: z.string().min(1) }),
  /** Recherchiert, aber keine belegte Angabe gefunden – steht in OFFENE_FRAGEN.md. */
  z.object({ typ: z.literal('keineAngabe'), grund: z.string().min(1) }),
  /** Noch nicht recherchiert (nur während des Aufbaus). */
  z.object({ typ: z.literal('platzhalter'), geplant: z.string().min(1) }),
]);

export const Fachwert = z
  .object({
    id: z.string().regex(/^[a-z0-9.-]+$/, 'id: nur Kleinbuchstaben, Ziffern, Punkt, Bindestrich'),
    bezeichnung: z.string().min(1),
    wert: Wert,
    einheit: z.string().min(1).nullable(),
    region: Region,
    /** Verweis auf eine Quelle in data/quellen.json */
    quelle: z.string().min(1),
    /** Genaue Fundstelle, z. B. „Anlage 4, Tabelle 2“ oder „S. 112“ */
    fundstelle: z.string().min(1),
    /** Fehlt nur, wenn die Quelle keine öffentliche Adresse hat (lokale Datei, Buch). */
    url: z.string().url().optional(),
    /** Stand der Quelle; „offen“ ist nur bei Platzhaltern erlaubt */
    stand: z.string().min(1),
    status: Status,
    hinweis: z.string().optional(),
  })
  .superRefine((f, ctx) => {
    const offenErlaubt = f.wert.typ === 'platzhalter' && f.stand === 'offen';
    if (!offenErlaubt && !STAND_MUSTER.test(f.stand)) {
      ctx.addIssue({ code: 'custom', path: ['stand'], message: 'Stand muss JJJJ, JJJJ-MM oder JJJJ-MM-TT sein' });
    }
    if (f.wert.typ === 'spanne' && f.wert.von > f.wert.bis) {
      ctx.addIssue({ code: 'custom', path: ['wert'], message: 'Spanne: „von“ muss kleiner oder gleich „bis“ sein' });
    }
    if ((f.wert.typ === 'zahl' || f.wert.typ === 'spanne') && f.einheit === null) {
      ctx.addIssue({ code: 'custom', path: ['einheit'], message: 'Zahlen und Spannen brauchen eine Einheit' });
    }
  });

/** Eine Frage mit einem oder mehreren Werten (mehrere = regional verschieden oder Quellen widersprechen sich). */
export const Angabe = z.object({
  id: z.string().min(1),
  thema: z.string().min(1),
  werte: z.array(Fachwert).min(1),
});

const Textabschnitt = z.object({
  einleitung: z.string().optional(),
  angaben: z.array(Angabe),
});

export const Beispielsorte = z.object({
  name: z.string().min(1),
  merkmale: z.array(Fachwert).min(1),
});

export const BbchStadium = z.object({
  code: z.string().regex(/^\d{2}(–\d{2})?$/, 'BBCH-Code: „21“ oder „21–29“'),
  name: z.string().min(1),
  beschreibung: Fachwert,
  zeitraum: Fachwert,
  massnahmen: z.array(Fachwert),
});

export const Schadursache = z.object({
  id: z.string().min(1),
  name: z.string().min(1),
  art: z.enum(['Krankheit', 'Schädling']),
  erreger: Fachwert,
  erkennung: Fachwert,
  zeitraum: Fachwert,
  vorbeugung: z.array(Fachwert).min(1),
});

/** Vor- oder Folgefrucht: Kulturen als kurze Liste, getrennt nach geeignet und ungeeignet. */
const Eignung = z.object({ geeignet: z.array(Fachwert), ungeeignet: z.array(Fachwert) });

export const Abschnitte = z.object({
  standortFruchtfolge: Textabschnitt.extend({
    vorfrucht: Eignung,
    folgefrucht: Eignung,
  }),
  bodenbearbeitung: Textabschnitt,
  aussaat: Textabschnitt.extend({
    sortenkriterien: z.array(Angabe),
    beispielsorten: z.array(Beispielsorte),
    beispielsortenHinweis: z.string().min(1),
  }),
  naehrstoffe: Textabschnitt.extend({
    nBedarf: z.object({
      ausgangswert: Angabe,
      /** Muss klarstellen, dass es kein Düngeempfehlungswert ist. */
      hinweis: z.string().regex(/Ausgangswert/).regex(/keine Düngeempfehlung/),
      zuUndAbschlaege: z.array(Angabe).min(1),
    }),
  }),
  bbch: z.object({ einleitung: z.string().optional(), stadien: z.array(BbchStadium).min(1) }),
  krankheitenSchaedlinge: z.object({ einleitung: z.string().optional(), eintraege: z.array(Schadursache) }),
  ernteQualitaet: Textabschnitt,
});

const KulturBasis = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  name: z.string().min(1),
  lateinisch: z.string().min(1),
  reihenfolge: z.number().int(),
});

export const Kultur = z.discriminatedUnion('bearbeitung', [
  KulturBasis.extend({ bearbeitung: z.literal('in Vorbereitung') }),
  KulturBasis.extend({ bearbeitung: z.enum(['in Arbeit', 'vollständig']), abschnitte: Abschnitte }),
]);

export const Quelle = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  titel: z.string().min(1),
  herausgeber: z.string().min(1),
  /** Fehlt bei Quellen ohne öffentliche Adresse (lokale Datei, Buch, Firmenbroschüre). */
  url: z.string().url().optional(),
  art: z.enum(['amtlich', 'Landesanstalt', 'Kammer', 'Forschung', 'Verband', 'International', 'Firmenratgeber', 'Lehrbuch']),
  hinweis: z.string().optional(),
});
export const Quellen = z.array(Quelle).min(1);

export type Wert = z.infer<typeof Wert>;
export type Fachwert = z.infer<typeof Fachwert>;
export type Angabe = z.infer<typeof Angabe>;
export type BbchStadium = z.infer<typeof BbchStadium>;
export type Schadursache = z.infer<typeof Schadursache>;
export type Abschnitte = z.infer<typeof Abschnitte>;
export type Kultur = z.infer<typeof Kultur>;
export type KulturMitDaten = Extract<Kultur, { abschnitte: unknown }>;
export type Quelle = z.infer<typeof Quelle>;

/** Die 7 Abschnitte in fester Reihenfolge. */
export const ABSCHNITTE = [
  { key: 'standortFruchtfolge', slug: 'standort', titel: 'Standort und Fruchtfolge', kurz: 'Standort' },
  { key: 'bodenbearbeitung', slug: 'boden', titel: 'Bodenbearbeitung', kurz: 'Boden' },
  { key: 'aussaat', slug: 'aussaat', titel: 'Sortenwahl, Saatzeit, Saatstärke, Saattiefe', kurz: 'Aussaat' },
  { key: 'naehrstoffe', slug: 'naehrstoffe', titel: 'Nährstoffbedarf und Düngung', kurz: 'Nährstoffe' },
  { key: 'bbch', slug: 'bbch', titel: 'BBCH-Stadien und Maßnahmen', kurz: 'BBCH' },
  { key: 'krankheitenSchaedlinge', slug: 'krankheiten', titel: 'Krankheiten und Schädlinge', kurz: 'Krankheiten' },
  { key: 'ernteQualitaet', slug: 'ernte', titel: 'Ernte und Qualitätsparameter', kurz: 'Ernte' },
] as const satisfies readonly { key: keyof Abschnitte; slug: string; titel: string; kurz: string }[];

export type AbschnittKey = (typeof ABSCHNITTE)[number]['key'];

/** Sammelt alle Fachwerte eines beliebigen Datenbaums (erkennt sie an „wert“ + „status“ + „quelle“). */
export function sammleFachwerte(knoten: unknown, ziel: Fachwert[] = []): Fachwert[] {
  if (Array.isArray(knoten)) {
    for (const k of knoten) sammleFachwerte(k, ziel);
  } else if (knoten && typeof knoten === 'object') {
    const o = knoten as Record<string, unknown>;
    if ('wert' in o && 'status' in o && 'quelle' in o) {
      ziel.push(o as unknown as Fachwert);
    } else {
      for (const v of Object.values(o)) sammleFachwerte(v, ziel);
    }
  }
  return ziel;
}
