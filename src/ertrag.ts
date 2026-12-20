/**
 * Ertragsschätzung Winterweizen je Kreis nach dem Baukastenprinzip.
 *
 * Grundmodell: lineares Panelmodell
 *   Ertrag = Kreisniveau + Trend · (Jahr − 2015) + β · Wettermerkmale
 * Zwei Modelldateien, beide mit Quellen, Stand und Prüfstatus:
 *  - data/ertragsmodelle/winterweizen-hessen.json: das Modell des Nutzers für 18 hessische Landkreise
 *    (Artefakt „Weizen-Ertragsschätzer Hessen“, Daten unverändert). Gilt für diese 18 Kreise.
 *  - data/ertragsmodelle/winterweizen-deutschland.json: gleiche Methode, neu geschätzt über alle Kreise Deutschlands
 *    (scripts/ertragsmodell-deutschland.py). Gilt für alle übrigen Kreise.
 * Kreise werden über den amtlichen Kreisschlüssel (AGS, 5 Stellen) angesprochen.
 * Jede fehlende Angabe wird durch den Normalwert des Kreises ersetzt und erhöht die Varianz
 * um den Anteil, den sie sonst erklärt hätte.
 */
import hessenDatei from '../data/ertragsmodelle/winterweizen-hessen.json';
import deutschlandDatei from '../data/ertragsmodelle/winterweizen-deutschland.json';

export { ERTRAGSPROGNOSEN, hatErtragsprognose } from './ertrag-liste';

export type WetterMerkmal = 'Tmin_Winter' | 'T_MaiJuni' | 'Kahlfrost_Tage';
export const WETTERMERKMALE: WetterMerkmal[] = ['Tmin_Winter', 'T_MaiJuni', 'Kahlfrost_Tage'];
export const MERKMAL_NAME: Record<WetterMerkmal, string> = {
  Tmin_Winter: 'Winterfrost',
  T_MaiJuni: 'Temperatur Mai–Juni',
  Kahlfrost_Tage: 'Kahlfrost',
};

export interface KreisDaten {
  c: number;
  /** mittlere Bodenpunkte im Kreis; null = keine Angabe (außerhalb Hessens) */
  emz: number | null;
  m: Record<WetterMerkmal, number>;
  s: Record<WetterMerkmal, number>;
  /** Wetter je Erntejahr: [Tmin_Winter, T_MaiJuni, Kahlfrost_Tage] */
  j: Record<string, (number | null)[]>;
  /** amtliche Kreiserträge in dt/ha */
  e: Record<string, number>;
}
export interface Modell {
  trend: number;
  bezug: number;
  beta: Record<WetterMerkmal, number>;
  rmseK: number;
  rmseU: number;
  emzS: number | null;
  /** Fehler je Bundesland (nur bundesweites Modell) */
  rmseLand?: Record<string, number>;
  rmseLandU?: Record<string, number>;
  kreisjahre?: number;
  kreise: Record<string, KreisDaten>;
}
type ModellDatei = {
  titel: string;
  art: string;
  status: string;
  stand: string;
  herkunft: string;
  quellen: { titel: string; herausgeber: string; wofuer: string; url?: string }[];
  modell: unknown;
};
const info = (d: ModellDatei) => ({
  titel: d.titel,
  art: d.art,
  status: d.status as 'ungeprüft' | 'geprüft',
  stand: d.stand,
  herkunft: d.herkunft,
  quellen: d.quellen,
});

export const MODELL_HESSEN = hessenDatei.modell as unknown as Modell;
export const MODELL_DEUTSCHLAND = deutschlandDatei.modell as unknown as Modell & { laender: Record<string, string> };
/** Hessen-Modell (Original des Nutzers); Name bleibt für ältere Aufrufe. */
export const MODELL = MODELL_HESSEN;
export const MODELL_INFO = info(hessenDatei as ModellDatei);
export const MODELL_INFO_DEUTSCHLAND = info(deutschlandDatei as unknown as ModellDatei);
/** Bodenzuschlag je Bodenpunkt: nur im Hessen-Modell geschätzt, für die übrigen Kreise übertragen. */
export const EMZ_S = MODELL_HESSEN.emzS ?? 0;

export type ModellQuelle = 'hessen' | 'deutschland';
export interface Kreis {
  ags: string;
  name: string;
  land: string;
  landName: string;
  quelle: ModellQuelle;
  modell: Modell;
  daten: KreisDaten;
  /** Prüffehler (RMSE, dt/ha) des Modells für diesen Kreis: Bundesland-Wert, sonst gesamt */
  rmse: number;
  rmseOhneWetter: number;
}

const HESSEN_AGS = deutschlandDatei.hessenOriginal as Record<string, string>;
const LAND_NAMEN = MODELL_DEUTSCHLAND.laender;

export const KREISE: Record<string, Kreis> = {};
for (const [ags, d] of Object.entries(MODELL_DEUTSCHLAND.kreise as Record<string, KreisDaten & { name: string; land: string }>)) {
  const hName = HESSEN_AGS[ags];
  const h = hName ? MODELL_HESSEN.kreise[hName] : undefined;
  KREISE[ags] = h
    ? { ags, name: hName, land: d.land, landName: LAND_NAMEN[d.land], quelle: 'hessen', modell: MODELL_HESSEN, daten: h, rmse: MODELL_HESSEN.rmseK, rmseOhneWetter: MODELL_HESSEN.rmseU }
    : {
        ags,
        name: d.name,
        land: d.land,
        landName: LAND_NAMEN[d.land],
        quelle: 'deutschland',
        modell: MODELL_DEUTSCHLAND,
        daten: d,
        rmse: MODELL_DEUTSCHLAND.rmseLand?.[d.land] ?? MODELL_DEUTSCHLAND.rmseK,
        rmseOhneWetter: MODELL_DEUTSCHLAND.rmseLandU?.[d.land] ?? MODELL_DEUTSCHLAND.rmseU,
      };
}
const deSort = (a: string, b: string) => a.localeCompare(b, 'de');
/** Bundesländer mit mindestens einem Kreis, je mit Kreisschlüsseln nach Namen sortiert. */
export const LAENDER: { code: string; name: string; kreise: string[] }[] = Object.entries(LAND_NAMEN)
  .map(([code, name]) => ({
    code,
    name,
    kreise: Object.values(KREISE)
      .filter((k) => k.land === code)
      .sort((a, b) => deSort(a.name, b.name))
      .map((k) => k.ags),
  }))
  .filter((l) => l.kreise.length > 0)
  .sort((a, b) => deSort(a.name, b.name));
/** Bundesländer ohne Kreisdaten (Stadtstaaten ohne veröffentlichte Kreiserträge). */
export const LAENDER_OHNE_DATEN = Object.entries(LAND_NAMEN)
  .filter(([code]) => !LAENDER.some((l) => l.code === code))
  .map(([, name]) => name);
/** Kreisschlüssel eines Kreises im Hessen-Modell anhand seines Namens. */
export const agsHessen = (name: string) => Object.entries(HESSEN_AGS).find(([, n]) => n === name)?.[0];

/** Gültige Erntejahre wie im Original-Artefakt. */
export const JAHRE = { von: 2005, bis: 2028 };

/** Annahmen des Baukastens (nicht aus den Kreisdaten geschätzt). */
export const ANNAHMEN = {
  /** Streuung zwischen Feldern gleicher Ackerzahl, dt/ha */
  feldSd: 4,
  /** Streuung der Ackerzahl innerhalb eines Kreises, Punkte */
  ackerzahlSd: 10,
  /** Streuung des Relativertrags zwischen Sorten, Anteil */
  sorteSdUnbekannt: 0.04,
  /** Rest-Streuung bei bekannter Sorte (Versuchsort ≠ eigenes Feld), Anteil */
  sorteSdBekannt: 0.02,
  /** Streuung bei unbekannter Düngung, dt/ha */
  duengungSdUnbekannt: 2,
  /** LfL Bayern, Versuchsserie 103 (2016–2020): −2,5 dt/ha je 30 kg N/ha unter Bedarf */
  ertragJeKgN: 2.5 / 30,
  /** „Rotes Gebiet“: 20 % unter Bedarf, gerechnet als kg N/ha */
  rotesGebietKgN: 40,
};
const Z80 = 1.2816;

export type Duengung = { art: 'unbekannt' } | { art: 'bedarf' } | { art: 'rot' } | { art: 'kg'; kgUnterBedarf: number };

export interface Eingabe {
  /** amtlicher Kreisschlüssel (5 Stellen) */
  kreis: string;
  erntejahr: number;
  /** null = unbekannt, dann Normalwert des Kreises */
  wetter: Record<WetterMerkmal, number | null>;
  ackerzahl: number | null;
  /** Vergleichswert im Kreis; null = Bodenpunkte des Kreises */
  ackerzahlKreis: number | null;
  /** relativer Kornertrag der Sorte in % (100 = Mittel), null = unbekannt */
  sorteProzent: number | null;
  duengung: Duengung;
}

export interface Ergebnis {
  mittel: number;
  von: number;
  bis: number;
  sd: number;
  /** Varianzanteile, Summe = 1 */
  teile: { name: string; anteil: number; modell?: boolean }[];
  bekannt: string[];
  unbekannt: string[];
  bodenZuschlag: number | null;
  duengAbzug: number;
}

export function wetterAusJahr(kreis: string, jahr: number): Record<WetterMerkmal, number | null> {
  const a = KREISE[kreis]?.daten.j[String(jahr)] ?? [];
  return { Tmin_Winter: a[0] ?? null, T_MaiJuni: a[1] ?? null, Kahlfrost_Tage: a[2] ?? null };
}

export function schaetze(e: Eingabe): Ergebnis {
  const kreis = KREISE[e.kreis];
  if (!kreis) throw new Error(`Unbekannter Kreis: ${e.kreis}`);
  const k = kreis.daten;
  const M = kreis.modell;
  let mittel = k.c + M.trend * (e.erntejahr - M.bezug);
  const v: { name: string; v: number; modell?: boolean }[] = [{ name: 'Modellfehler', v: kreis.rmse ** 2, modell: true }];
  const bekannt: string[] = [];
  const unbekannt: string[] = [];
  let wetterVar = 0;
  for (const m of WETTERMERKMALE) {
    const x = e.wetter[m];
    if (x == null || !Number.isFinite(x)) {
      mittel += M.beta[m] * k.m[m];
      wetterVar += (M.beta[m] * k.s[m]) ** 2;
      unbekannt.push(MERKMAL_NAME[m]);
    } else {
      mittel += M.beta[m] * x;
      bekannt.push(MERKMAL_NAME[m]);
    }
  }
  if (wetterVar > 0) v.push({ name: 'Wetter unbekannt', v: wetterVar });

  let bodenZuschlag: number | null = null;
  // Ohne Vergleichswert im Kreis (außerhalb Hessens keine Bodenpunkte) bleibt der Boden unbekannt.
  const vergleich = e.ackerzahlKreis ?? k.emz;
  if (e.ackerzahl != null && vergleich != null) {
    bodenZuschlag = EMZ_S * (e.ackerzahl - vergleich);
    mittel += bodenZuschlag;
    v.push({ name: 'Feld vs. Kreis', v: ANNAHMEN.feldSd ** 2 });
  } else {
    v.push({ name: 'Boden unbekannt', v: ANNAHMEN.feldSd ** 2 + (EMZ_S * ANNAHMEN.ackerzahlSd) ** 2 });
  }

  const kg =
    e.duengung.art === 'rot' ? ANNAHMEN.rotesGebietKgN : e.duengung.art === 'kg' ? Math.max(0, e.duengung.kgUnterBedarf) : 0;
  const duengAbzug = ANNAHMEN.ertragJeKgN * kg;
  mittel -= duengAbzug;
  if (e.duengung.art === 'unbekannt') v.push({ name: 'Düngung unbekannt', v: ANNAHMEN.duengungSdUnbekannt ** 2 });

  if (e.sorteProzent != null) {
    mittel *= e.sorteProzent / 100;
    v.push({ name: 'Sorte (Standort)', v: (mittel * ANNAHMEN.sorteSdBekannt) ** 2 });
  } else {
    v.push({ name: 'Sorte unbekannt', v: (mittel * ANNAHMEN.sorteSdUnbekannt) ** 2 });
  }

  const summe = v.reduce((a, t) => a + t.v, 0);
  const sd = Math.sqrt(summe);
  return {
    mittel,
    sd,
    von: mittel - Z80 * sd,
    bis: mittel + Z80 * sd,
    teile: v.map((t) => ({ name: t.name, anteil: t.v / summe, modell: t.modell })),
    bekannt,
    unbekannt,
    bodenZuschlag,
    duengAbzug,
  };
}
