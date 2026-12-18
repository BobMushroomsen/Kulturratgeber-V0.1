import { REGIONEN, type Fachwert, type Wert } from './schema';
import type { RegionFilter } from './zustand';

const zahlFormat = new Intl.NumberFormat('de-DE', { maximumFractionDigits: 2 });

export function formatiereWert(w: Wert): string {
  switch (w.typ) {
    case 'zahl':
      return zahlFormat.format(w.zahl);
    case 'spanne':
      return `${zahlFormat.format(w.von)}–${zahlFormat.format(w.bis)}`;
    case 'text':
      return w.text;
    case 'keineAngabe':
      return 'Keine Angabe';
    case 'platzhalter':
      return 'Platzhalter';
    default:
      return w satisfies never;
  }
}

export function formatiereStand(stand: string): string {
  const m = /^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$/.exec(stand);
  if (!m) return stand;
  const [, j, mo, t] = m;
  if (t) return `${t}.${mo}.${j}`;
  if (mo) return `${mo}/${j}`;
  return j;
}

export const regionName = (code: keyof typeof REGIONEN) => REGIONEN[code];

/** Bundesweite und internationale Werte sind immer sichtbar, Länderwerte nur bei passendem Filter. */
export function sichtbar(f: Fachwert, filter: RegionFilter): boolean {
  return filter === 'alle' || f.region === 'DE' || f.region === 'INT' || f.region === filter;
}
