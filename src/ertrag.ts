/**
 * Ertragsschätzung Winterweizen (Hessen) nach dem Baukastenprinzip.
 *
 * Grundmodell: lineares Panelmodell über 18 hessische Landkreise, 2005–2025 (ohne 2009):
 *   Ertrag = Kreisniveau + Trend · (Jahr − 2015) + β · Wettermerkmale
 * Parameter und Kreisdaten stehen unverändert in data/ertragsmodelle/winterweizen-hessen.json, übernommen aus dem
 * Artefakt „Weizen-Ertragsschätzer Hessen“ des Nutzers, mit Quellen, Stand und Prüfstatus.
 * Jede fehlende Angabe wird durch den Normalwert des Kreises ersetzt und erhöht die Varianz
 * um den Anteil, den sie sonst erklärt hätte.
 */
import modellDatei from '../data/ertragsmodelle/winterweizen-hessen.json';

export type WetterMerkmal = 'Tmin_Winter' | 'T_MaiJuni' | 'Kahlfrost_Tage';
export const WETTERMERKMALE: WetterMerkmal[] = ['Tmin_Winter', 'T_MaiJuni', 'Kahlfrost_Tage'];
export const MERKMAL_NAME: Record<WetterMerkmal, string> = {
  Tmin_Winter: 'Winterfrost',
  T_MaiJuni: 'Temperatur Mai–Juni',
  Kahlfrost_Tage: 'Kahlfrost',
};

interface KreisDaten {
  c: number;
  emz: number;
  m: Record<WetterMerkmal, number>;
  s: Record<WetterMerkmal, number>;
  /** Wetter je Erntejahr: [Tmin_Winter, T_MaiJuni, Kahlfrost_Tage] */
  j: Record<string, (number | null)[]>;
  /** amtliche Kreiserträge in dt/ha */
  e: Record<string, number>;
}
interface Modell {
  trend: number;
  bezug: number;
  beta: Record<WetterMerkmal, number>;
  rmseK: number;
  rmseU: number;
  emzS: number;
  kreise: Record<string, KreisDaten>;
}
export const MODELL = modellDatei.modell as unknown as Modell;
/** Herkunft, Quellen und Prüfstatus des Modells (eigene Auswertung, keine Fachquelle). */
export const MODELL_INFO = {
  titel: modellDatei.titel,
  art: modellDatei.art,
  status: modellDatei.status as 'ungeprüft' | 'geprüft',
  stand: modellDatei.stand,
  herkunft: modellDatei.herkunft,
  quellen: modellDatei.quellen,
};
/** Gültige Erntejahre wie im Original-Artefakt. */
export const JAHRE = { von: 2005, bis: 2028 };
export const KREISE = Object.keys(MODELL.kreise).sort((a, b) => a.localeCompare(b, 'de'));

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
  const a = MODELL.kreise[kreis]?.j[String(jahr)] ?? [];
  return { Tmin_Winter: a[0] ?? null, T_MaiJuni: a[1] ?? null, Kahlfrost_Tage: a[2] ?? null };
}

export function schaetze(e: Eingabe): Ergebnis {
  const k = MODELL.kreise[e.kreis];
  if (!k) throw new Error(`Unbekannter Kreis: ${e.kreis}`);
  let mittel = k.c + MODELL.trend * (e.erntejahr - MODELL.bezug);
  const v: { name: string; v: number; modell?: boolean }[] = [{ name: 'Modellfehler', v: MODELL.rmseK ** 2, modell: true }];
  const bekannt: string[] = [];
  const unbekannt: string[] = [];
  let wetterVar = 0;
  for (const m of WETTERMERKMALE) {
    const x = e.wetter[m];
    if (x == null || !Number.isFinite(x)) {
      mittel += MODELL.beta[m] * k.m[m];
      wetterVar += (MODELL.beta[m] * k.s[m]) ** 2;
      unbekannt.push(MERKMAL_NAME[m]);
    } else {
      mittel += MODELL.beta[m] * x;
      bekannt.push(MERKMAL_NAME[m]);
    }
  }
  if (wetterVar > 0) v.push({ name: 'Wetter unbekannt', v: wetterVar });

  let bodenZuschlag: number | null = null;
  if (e.ackerzahl != null) {
    bodenZuschlag = MODELL.emzS * (e.ackerzahl - (e.ackerzahlKreis ?? k.emz));
    mittel += bodenZuschlag;
    v.push({ name: 'Feld vs. Kreis', v: ANNAHMEN.feldSd ** 2 });
  } else {
    v.push({ name: 'Boden unbekannt', v: ANNAHMEN.feldSd ** 2 + (MODELL.emzS * ANNAHMEN.ackerzahlSd) ** 2 });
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

/** Kulturen mit Ertragsprognose. Für jede steht nach der Kulturwahl eine Auswahl Steckbrief / Ertragsprognose. */
export const ERTRAGSPROGNOSEN: Record<string, { gebiet: string; beschreibung: string }> = {
  winterweizen: {
    gebiet: '18 Landkreise in Hessen',
    beschreibung: 'Erwarteter Ertrag je Landkreis und Erntejahr, mit Unsicherheitsband. Modell aus Kreiserträgen und DWD-Wetter.',
  },
};
export const hatErtragsprognose = (kulturId: string) => kulturId in ERTRAGSPROGNOSEN;
