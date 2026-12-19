import { useCallback, useEffect, useState } from 'react';
import { fachwertZu } from './daten';
import type { Fachwert } from './schema';

/** Wetterdaten des DWD, täglich von scripts/wetter-holen.py nach public/wetter geschrieben. */
export interface StationKurz {
  id: string;
  name: string;
  land: string;
  lat: number;
  lon: number;
  hoehe: number;
  boden: boolean;
}
export interface WetterIndex {
  abgerufen: string;
  phaenoTage: number;
  phaenoKm: number;
  mosmixKm: number;
  stationen: StationKurz[];
  fehler: string[];
}
export interface Tag {
  d: string;
  tn: number | null;
  tm: number | null;
  tx: number | null;
  tg: number | null;
  rr: number | null;
  sh: number | null;
}
export interface Nacht {
  d: string;
  tn: number | null;
  tg: number | null;
}
export interface PhaenoMeldung {
  phase: string;
  bbch: string | null;
  anzahl: number;
  erste: string;
  median: string;
  letzte: string;
}
export interface StationDaten {
  id: string;
  name: string;
  land: string;
  hoehe: number;
  tage: Tag[];
  boden: { d: string; t5: number | null }[] | null;
  vorhersage: { station: string; km: number; ausgabe: string; naechte: Nacht[] } | null;
  phaenologie: Record<string, PhaenoMeldung[]>;
}

const basis = () => import.meta.env.BASE_URL + 'wetter/';

async function json<T>(pfad: string): Promise<T> {
  const r = await fetch(basis() + pfad, { cache: 'no-cache' });
  if (!r.ok) throw new Error(String(r.status));
  return (await r.json()) as T;
}

/** Kulturen, für die der DWD phänologische Sofortmeldungen veröffentlicht (siehe scripts/wetter-holen.py). */
export const PHAENO_KULTUREN = ['winterweizen', 'winterroggen', 'wintergerste', 'winterraps', 'sommergerste', 'hafer', 'mais', 'kartoffel', 'zuckerruebe'];

const SCHLUESSEL = 'ks-wetterstation';

export function entfernungKm(a: number, b: number, c: number, d: number) {
  const r = Math.PI / 180;
  const x = (d - b) * r * Math.cos(((a + c) / 2) * r);
  const y = (c - a) * r;
  return 6371 * Math.hypot(x, y);
}

/** Nächste Station zu einem Standort. Der Standort wird nur im Gerät verwendet und nirgends hingeschickt. */
export function naechsteStation(stationen: StationKurz[], lat: number, lon: number): StationKurz | undefined {
  let best: StationKurz | undefined;
  let min = Infinity;
  for (const s of stationen) {
    const e = entfernungKm(lat, lon, s.lat, s.lon);
    if (e < min) [best, min] = [s, e];
  }
  return best;
}

export type WetterStatus = 'laedt' | 'fehlt' | 'bereit';

/** Gewählte Station (im Gerät gespeichert), Stationsliste und Daten der Station. */
export function useWetter() {
  const [stationId, setStationIdRoh] = useState<string | null>(() => {
    try {
      return localStorage.getItem(SCHLUESSEL);
    } catch {
      return null;
    }
  });
  const [index, setIndex] = useState<WetterIndex | null>(null);
  const [status, setStatus] = useState<WetterStatus>('laedt');
  const [daten, setDaten] = useState<StationDaten | null>(null);

  useEffect(() => {
    json<WetterIndex>('index.json')
      .then((i) => {
        setIndex(i);
        setStatus('bereit');
      })
      .catch(() => setStatus('fehlt'));
  }, []);

  useEffect(() => {
    setDaten(null);
    if (!stationId || status !== 'bereit') return;
    json<StationDaten>(`s/${stationId}.json`).then(setDaten).catch(() => setDaten(null));
  }, [stationId, status]);

  const setStationId = useCallback((id: string | null) => {
    setStationIdRoh(id);
    try {
      if (id) localStorage.setItem(SCHLUESSEL, id);
      else localStorage.removeItem(SCHLUESSEL);
    } catch {
      /* ignorieren */
    }
  }, []);

  return { index, status, stationId, setStationId, daten };
}

/**
 * Bezug der Wetterdaten zu Werten aus den Steckbriefen (nur Verweise auf vorhandene Fachwerte, keine neuen Grenzwerte).
 * frost: Temperaturgrenzen zur Frostverträglichkeit; boden: Bodentemperaturen mit Zahlwert.
 */
export const WETTERBEZUG: Record<string, { frost: string[]; boden: string[] }> = {
  winterweizen: { frost: ['ww.standort.klima.de'], boden: [] },
  winterroggen: { frost: ['wro.standort.winterhaerte.de'], boden: [] },
  wintergerste: { frost: ['wg.standort.winterhaerte.de'], boden: [] },
  winterraps: { frost: ['wr.standort.klima.de', 'wr.standort.klima.by'], boden: [] },
  mais: { frost: ['ma.standort.frost.de'], boden: ['ma.standort.temperatur.keim'] },
  kartoffel: { frost: ['ka.standort.klima.frost'], boden: ['ka.ernte.rodung.by'] },
};

/** Obere Grenze eines Temperaturwerts (bei Spanne der wärmere Wert, also der früheste Schaden). */
export function grenzwert(f: Fachwert): number | null {
  if (f.wert.typ === 'zahl') return f.wert.zahl;
  if (f.wert.typ === 'spanne') return Math.max(f.wert.von, f.wert.bis);
  return null;
}

export function bezugswerte(kulturId: string, art: 'frost' | 'boden'): { f: Fachwert; grenze: number }[] {
  const ids = WETTERBEZUG[kulturId]?.[art] ?? [];
  return ids.flatMap((id) => {
    const f = fachwertZu(id)?.f;
    const g = f ? grenzwert(f) : null;
    return f && g !== null ? [{ f, grenze: g }] : [];
  });
}

/** Tiefster Wert einer Reihe mit Datum. */
export function tiefster<T extends { d: string }>(reihe: T[], wert: (t: T) => number | null): { d: string; v: number } | null {
  let best: { d: string; v: number } | null = null;
  for (const t of reihe) {
    const v = wert(t);
    if (v !== null && (best === null || v < best.v)) best = { d: t.d, v };
  }
  return best;
}

export const grad = (v: number | null | undefined) =>
  v === null || v === undefined ? '–' : `${v.toLocaleString('de-DE', { minimumFractionDigits: 1, maximumFractionDigits: 1 }).replace('-', '−')} °C`;

export const tagKurz = (iso: string) => {
  const [, m, d] = iso.split('-');
  return `${+d}.${+m}.`;
};

export const wochentag = (iso: string) => new Date(iso + 'T12:00:00').toLocaleDateString('de-DE', { weekday: 'short' });
