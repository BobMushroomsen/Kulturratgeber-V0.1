/**
 * Ertragsschätzung je Kreis für Winterroggen, Silomais und Zuckerrübe (scripts/ertragsmodell-kulturen.py).
 *
 *   Ertrag = Kreisniveau + Kreistrend · (Jahr − Bezug) + Σ β · Wettermerkmal (+ βq · Merkmal² bei Regen)
 *
 * Die Merkmale stehen je Kultur in der Modelldatei (modell.merkmale). Das Ergebnis ist der Kreisdurchschnitt:
 * Für Boden, Sorte und Düngung gibt es bei diesen Kulturen keine belegten Zu- und Abschläge.
 * Unbekanntes Wetter wird durch den Normalwert des Kreises ersetzt und verbreitert das Band.
 */
import type { ModellId } from './ertrag-liste';

export interface MerkmalInfo {
  id: string;
  name: string;
  einheit: string;
  eingabe: string;
  quadrat: boolean;
}
export interface KulturKreis {
  name: string;
  land: string;
  c: number;
  t: number;
  /** Mittel und Streuung je Merkmal (Schlüssel mit _q: Quadrat) */
  m: Record<string, number>;
  s: Record<string, number>;
  /** Wetter je Erntejahr in der Reihenfolge von modell.merkmale */
  j: Record<string, (number | null)[]>;
  /** amtliche Kreiserträge */
  e: Record<string, number>;
}
export interface KulturModell {
  trend: number;
  bezug: number;
  merkmale: MerkmalInfo[];
  beta: Record<string, number>;
  rmseK: number;
  rmseU: number;
  rmseVorwaerts: number;
  rmseLand: Record<string, number>;
  rmseLandU: Record<string, number>;
  kreisjahre: number;
  laender: Record<string, string>;
  vergleich: { variante: string; rmse: number; rmseVorwaerts: number; kreisjahre: number }[];
  kreise: Record<string, KulturKreis>;
}
export interface KulturModellDatei {
  id: string;
  kultur: string;
  variante: string | null;
  name: string;
  titel: string;
  ertrag: string;
  einheit: string;
  art: string;
  status: 'ungeprüft' | 'geprüft';
  stand: string;
  herkunft: string;
  quellen: { titel: string; herausgeber: string; wofuer: string; url?: string }[];
  annahmen: Record<string, string>;
  modell: KulturModell;
}

/** Jede Modelldatei als eigener Baustein, damit nur die gewählte Kultur geladen wird. */
const LADER: Record<Exclude<ModellId, 'winterweizen'>, () => Promise<{ default: unknown }>> = {
  winterroggen: () => import('../data/ertragsmodelle/winterroggen-deutschland.json'),
  silomais: () => import('../data/ertragsmodelle/silomais-deutschland.json'),
  zuckerruebe: () => import('../data/ertragsmodelle/zuckerruebe-deutschland.json'),
};
export const KULTURMODELLE = Object.keys(LADER) as Exclude<ModellId, 'winterweizen'>[];
export const ladeModell = async (id: Exclude<ModellId, 'winterweizen'>) => (await LADER[id]()).default as KulturModellDatei;

/** Gültige Erntejahre wie beim Weizen. */
export const JAHRE_KULTUR = { von: 2005, bis: 2028 };
const Z80 = 1.2816;

export interface KulturErgebnis {
  mittel: number;
  sd: number;
  von: number;
  bis: number;
  teile: { name: string; anteil: number; modell?: boolean }[];
  bekannt: string[];
  unbekannt: string[];
  /** Prüffehler, der für den Kreis gilt (Bundesland, sonst gesamt) */
  rmse: number;
}

export const rmseKreis = (M: KulturModell, ags: string) => M.rmseLand[M.kreise[ags]?.land] ?? M.rmseK;

/** Wetter eines Vorjahres im Kreis, Schlüssel = Merkmal-ID. */
export function wetterJahr(M: KulturModell, ags: string, jahr: number): Record<string, number | null> {
  const a = M.kreise[ags]?.j[String(jahr)] ?? [];
  return Object.fromEntries(M.merkmale.map((m, i) => [m.id, a[i] ?? null]));
}

/** Wert mit dem höchsten Schätzwert (Scheitel der Parabel) für ein quadratisches Merkmal; null ohne Optimum. */
export function optimum(M: KulturModell, id: string): number | null {
  const b = M.beta[id];
  const q = M.beta[`${id}_q`];
  return b != null && q != null && q < 0 ? -b / (2 * q) : null;
}

export function schaetzeKultur(M: KulturModell, ags: string, erntejahr: number, wetter: Record<string, number | null | undefined>): KulturErgebnis {
  const k = M.kreise[ags];
  if (!k) throw new Error(`Unbekannter Kreis: ${ags}`);
  const rmse = rmseKreis(M, ags);
  let mittel = k.c + k.t * (erntejahr - M.bezug);
  const v: { name: string; v: number; modell?: boolean }[] = [{ name: 'Modellfehler', v: rmse ** 2, modell: true }];
  const bekannt: string[] = [];
  const unbekannt: string[] = [];
  let wetterVar = 0;
  for (const m of M.merkmale) {
    const b = M.beta[m.id] ?? 0;
    const bq = m.quadrat ? (M.beta[`${m.id}_q`] ?? 0) : 0;
    const x = wetter[m.id];
    const mw = k.m[m.id] ?? 0;
    if (x == null || !Number.isFinite(x)) {
      mittel += b * mw + bq * (k.m[`${m.id}_q`] ?? mw * mw);
      wetterVar += ((b + 2 * bq * mw) * (k.s[m.id] ?? 0)) ** 2;
      unbekannt.push(m.name);
    } else {
      mittel += b * x + bq * x * x;
      bekannt.push(m.name);
    }
  }
  if (wetterVar > 0) v.push({ name: 'Wetter unbekannt', v: wetterVar });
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
    rmse,
  };
}

/** Bundesländer mit Kreisen im Modell, Kreise nach Namen sortiert. */
export function laenderVon(M: KulturModell) {
  const de = (a: string, b: string) => a.localeCompare(b, 'de');
  const liste = Object.entries(M.laender)
    .map(([code, name]) => ({
      code,
      name,
      kreise: Object.entries(M.kreise)
        .filter(([, k]) => k.land === code)
        .sort((a, b) => de(a[1].name, b[1].name))
        .map(([ags]) => ags),
    }))
    .filter((l) => l.kreise.length > 0)
    .sort((a, b) => de(a.name, b.name));
  const ohne = Object.entries(M.laender)
    .filter(([code]) => !liste.some((l) => l.code === code))
    .map(([, n]) => n)
    .sort(de);
  return { liste, ohne };
}
