import { useCallback, useEffect, useState } from 'react';
import type { RegionCode } from './schema';

export type Thema = 'dunkel' | 'hell';
export type RegionFilter = 'alle' | Exclude<RegionCode, 'DE' | 'INT'>;

function lies<T extends string>(schluessel: string, erlaubt: readonly T[], standard: T): T {
  try {
    const v = localStorage.getItem(schluessel);
    if (v && (erlaubt as readonly string[]).includes(v)) return v as T;
  } catch {
    /* z. B. privater Modus */
  }
  return standard;
}

function speichere(schluessel: string, wert: string) {
  try {
    localStorage.setItem(schluessel, wert);
  } catch {
    /* ignorieren */
  }
}

export function useThema() {
  const [thema, setThema] = useState<Thema>(() => lies('ks-thema', ['dunkel', 'hell'] as const, 'dunkel'));
  useEffect(() => {
    document.documentElement.dataset.theme = thema;
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', thema === 'dunkel' ? '#06110C' : '#F3F7F4');
    speichere('ks-thema', thema);
  }, [thema]);
  const umschalten = useCallback(() => setThema((t) => (t === 'dunkel' ? 'hell' : 'dunkel')), []);
  return { thema, umschalten };
}

const LAENDER = ['BW', 'BY', 'BE', 'BB', 'HB', 'HH', 'HE', 'MV', 'NI', 'NW', 'RP', 'SL', 'SN', 'ST', 'SH', 'TH'] as const;

export function useRegion() {
  const [region, setRegionRoh] = useState<RegionFilter>(() => lies('ks-region', ['alle', ...LAENDER] as const, 'alle'));
  const setRegion = useCallback((r: RegionFilter) => {
    setRegionRoh(r);
    speichere('ks-region', r);
  }, []);
  return { region, setRegion };
}

export { LAENDER };
