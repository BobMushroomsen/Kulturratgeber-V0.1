import modellDatei from '../data/ertragsmodelle/winterweizen-hessen.json';

/**
 * Ertragsschätzung Winterweizen Hessen: Panelmodell aus dem Artefakt „Weizen-Ertragsschätzer Hessen“ des Nutzers.
 * Rechnung unverändert übernommen; Kreis-Niveau + Trend + Wetterwirkung, dazu Boden, Sorte und Düngung.
 * Eine eigene Auswertung (Modellschätzung), keine Fachquelle.
 */
export const VARIABLEN = ['Tmin_Winter', 'T_MaiJuni', 'Kahlfrost_Tage'] as const;
export type Variable = (typeof VARIABLEN)[number];
export type Wetter = Record<Variable, number | null>;

interface Kreis {
  c: number;
  emz: number;
  m: Record<Variable, number>;
  s: Record<Variable, number>;
  j: Record<string, [number, number, number]>;
  e: Record<string, number>;
}
interface Modell {
  trend: number;
  bezug: number;
  beta: Record<Variable, number>;
  rmseK: number;
  rmseU: number;
  emzS: number;
  kreise: Record<string, Kreis>;
}

export const ERTRAGSMODELL = modellDatei as unknown as {
  id: string;
  kultur: string;
  titel: string;
  art: string;
  status: 'ungeprüft' | 'geprüft';
  stand: string;
  herkunft: string;
  quellen: { titel: string; herausgeber: string; wofuer: string }[];
  annahmen: {
    z80: number;
    feldStreuung: number;
    ackerzahlStreuung: number;
    sortenStreuung: number;
    sortenStreuungBekannt: number;
    duengungUnbekannt: number;
    dtJeKgN: number;
    rotesGebietKgN: number;
  };
  modell: Modell;
};
const M = ERTRAGSMODELL.modell;
const A = ERTRAGSMODELL.annahmen;

export const KREISE = Object.keys(M.kreise).sort((a, b) => a.localeCompare(b, 'de'));
export const kreis = (name: string) => M.kreise[name];

export const BEZEICHNUNG: Record<Variable, string> = {
  Tmin_Winter: 'Winterfrost',
  T_MaiJuni: 'Temperatur Mai–Juni',
  Kahlfrost_Tage: 'Kahlfrost',
};

export type Duengung = { art: 'unbekannt' } | { art: 'bedarf' } | { art: 'rot' } | { art: 'eigen'; kgUnterBedarf: number };

export interface Eingabe {
  kreis: string;
  jahr: number;
  wetter: Wetter;
  ackerzahl: number | null;
  vergleichswert: number | null;
  sorte: number | null;
  duengung: Duengung;
}

export interface Ergebnis {
  mu: number;
  lo: number;
  hi: number;
  jahr: number;
  anteile: { name: string; anteil: number; modell?: boolean }[];
  bekannt: Variable[];
  unbekannt: Variable[];
  bodenZuschlag: number | null;
  vergleichswert: number;
  nAbschlag: number;
  nKg: number;
}

/** Rechnung wie im Artefakt: Mittelwert und 80-%-Band aus der Summe der Varianzanteile. */
export function schaetze(e: Eingabe): Ergebnis {
  const k = M.kreise[e.kreis];
  const jahr = Math.min(2028, Math.max(2005, e.jahr));
  let mu = k.c + M.trend * (jahr - M.bezug);
  const teile: { name: string; v: number; modell?: boolean }[] = [{ name: 'Modellfehler', v: M.rmseK ** 2, modell: true }];
  let wv = 0;
  const bekannt: Variable[] = [];
  const unbekannt: Variable[] = [];
  for (const v of VARIABLEN) {
    const w = e.wetter[v];
    if (w === null) {
      mu += M.beta[v] * k.m[v];
      wv += (M.beta[v] * k.s[v]) ** 2;
      unbekannt.push(v);
    } else {
      mu += M.beta[v] * w;
      bekannt.push(v);
    }
  }
  if (wv > 0) teile.push({ name: 'Wetter unbekannt', v: wv });

  const ref = e.vergleichswert ?? k.emz;
  let bodenZuschlag: number | null = null;
  if (e.ackerzahl !== null) {
    bodenZuschlag = M.emzS * (e.ackerzahl - ref);
    mu += bodenZuschlag;
    teile.push({ name: 'Feld vs. Kreis', v: A.feldStreuung ** 2 });
  } else teile.push({ name: 'Boden unbekannt', v: A.feldStreuung ** 2 + (M.emzS * A.ackerzahlStreuung) ** 2 });

  const d = e.duengung;
  const nKg = d.art === 'rot' ? A.rotesGebietKgN : d.art === 'eigen' ? Math.max(0, d.kgUnterBedarf) : 0;
  const nAbschlag = A.dtJeKgN * nKg;
  mu -= nAbschlag;
  if (d.art === 'unbekannt') teile.push({ name: 'Düngung unbekannt', v: A.duengungUnbekannt ** 2 });
  if (e.sorte !== null) {
    mu *= e.sorte / 100;
    teile.push({ name: 'Sorte (Standort)', v: (mu * A.sortenStreuungBekannt) ** 2 });
  } else teile.push({ name: 'Sorte unbekannt', v: (mu * A.sortenStreuung) ** 2 });

  const summe = teile.reduce((s, t) => s + t.v, 0);
  const sd = Math.sqrt(summe);
  return {
    mu,
    lo: mu - A.z80 * sd,
    hi: mu + A.z80 * sd,
    jahr,
    anteile: teile.map((t) => ({ name: t.name, anteil: t.v / summe, modell: t.modell })),
    bekannt,
    unbekannt,
    bodenZuschlag,
    vergleichswert: ref,
    nAbschlag,
    nKg,
  };
}

/** Gemessene Wetterwerte eines Kreises aus einem Vorjahr (Reihenfolge wie VARIABLEN). */
export function wetterAusJahr(kreisName: string, jahr: string): Wetter {
  const a = M.kreise[kreisName].j[jahr];
  return { Tmin_Winter: a?.[0] ?? null, T_MaiJuni: a?.[1] ?? null, Kahlfrost_Tage: a?.[2] ?? null };
}

export const KOEFFIZIENTEN = { trend: M.trend, beta: M.beta, rmseK: M.rmseK, rmseU: M.rmseU, emzS: M.emzS };
