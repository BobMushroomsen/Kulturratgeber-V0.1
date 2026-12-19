/**
 * Jahreslauf einer Kultur aus den DWD-Zeiträumen der BBCH-Stadien.
 * Gelesen werden nur Zeiträume im Format der DWD-Auswertung
 * („Phase (BBCH 00): Median TT.MM.; mittlere Hälfte der Meldungen TT.MM.–TT.MM.“).
 * Andere Texte und „Keine Angabe“ werden nicht gedeutet, damit nichts erfunden wird.
 */
import type { BbchStadium, Fachwert, KulturMitDaten } from './schema';

/** Tag im Jahr, 0 = 1. Januar, 364 = 31. Dezember (ohne Schalttag). */
export type Tag = number;

const MONATSLAENGE = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
const MONATSANFANG = MONATSLAENGE.map((_, i) => MONATSLAENGE.slice(0, i).reduce((a, b) => a + b, 0));
export const MONATE = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];

export const tagAus = (tt: number, mm: number): Tag => MONATSANFANG[mm - 1] + Math.min(tt, MONATSLAENGE[mm - 1]) - 1;

export function tagVon(d: Date): Tag {
  return tagAus(d.getDate(), d.getMonth() + 1);
}

export function datumText(t: Tag): string {
  let m = 0;
  while (m < 11 && t >= MONATSANFANG[m + 1]) m++;
  const tt = t - MONATSANFANG[m] + 1;
  return `${String(tt).padStart(2, '0')}.${String(m + 1).padStart(2, '0')}.`;
}

/** Abstand von a nach b in Tagen, vorwärts im Jahreskreis. */
export const abstand = (a: Tag, b: Tag) => (b - a + 365) % 365;

/** Liegt t im Bereich von..bis (auch über den Jahreswechsel)? */
export const imBereich = (t: Tag, von: Tag, bis: Tag) => abstand(von, t) <= abstand(von, bis);

export interface Ereignis {
  /** Index des BBCH-Stadiums in kultur.abschnitte.bbch.stadien */
  stadium: number;
  phase: string;
  bbch: string | null;
  median: Tag;
  von: Tag;
  bis: Tag;
  quelle: Fachwert;
  aussaat: boolean;
  ernte: boolean;
}

const MUSTER =
  /^(.*?)(?: \(BBCH (\d{2})\))?: Median (\d{2})\.(\d{2})\.; mittlere Hälfte der Meldungen (\d{2})\.(\d{2})\.–(\d{2})\.(\d{2})\.?$/;

export function leseEreignis(stadium: number, f: Fachwert): Ereignis | null {
  if (f.wert.typ !== 'text') return null;
  const m = MUSTER.exec(f.wert.text);
  if (!m) return null;
  const [, phase, bbch, mt, mm, vt, vm, bt, bm] = m;
  return {
    stadium,
    phase,
    bbch: bbch ?? null,
    median: tagAus(+mt, +mm),
    von: tagAus(+vt, +vm),
    bis: tagAus(+bt, +bm),
    quelle: f,
    aussaat: bbch === '00',
    ernte: /^Ernte\b/.test(phase),
  };
}

export function ereignisse(k: KulturMitDaten): Ereignis[] {
  return k.abschnitte.bbch.stadien
    .map((s, i) => leseEreignis(i, s.zeitraum))
    .filter((e): e is Ereignis => e !== null);
}

export type Zustand =
  | { art: 'ohneDaten' }
  | {
      art: 'nichtAufDemFeld';
      aussaat: Ereignis;
      ernte: Ereignis;
      tageBisAussaat: number;
    }
  | {
      art: 'aufDemFeld';
      aussaat: Ereignis;
      ernte: Ereignis | null;
      /** Letzter beobachteter Schritt vor heute */
      letztes: Ereignis;
      /** Nächster beobachteter Schritt nach heute (null = keiner mehr bekannt) */
      naechstes: Ereignis | null;
      /** Stadien, in denen die Kultur heute üblicherweise steht (Indizes) */
      stadien: number[];
      tageBisErnte: number | null;
      /** Keine Ernte-Angabe und der letzte Schritt liegt schon zurück */
      offenesEnde: boolean;
    };

/** Wo steht die Kultur am Tag „heute“ üblicherweise? Grundlage sind nur die DWD-Mediane. */
export function zustandAm(k: KulturMitDaten, heute: Tag): Zustand {
  const ev = ereignisse(k);
  const aussaat = ev.find((e) => e.aussaat);
  if (!aussaat) return { art: 'ohneDaten' };
  const ernte = ev.find((e) => e.ernte) ?? null;
  const seitSaat = (t: Tag) => abstand(aussaat.median, t);
  const t = seitSaat(heute);

  if (ernte && t > seitSaat(ernte.median)) {
    return { art: 'nichtAufDemFeld', aussaat, ernte, tageBisAussaat: abstand(heute, aussaat.median) };
  }

  const sortiert = [...ev].sort((a, b) => seitSaat(a.median) - seitSaat(b.median));
  const letztes = [...sortiert].reverse().find((e) => seitSaat(e.median) <= t) ?? aussaat;
  const naechstes = sortiert.find((e) => seitSaat(e.median) > t) ?? null;
  // Das Ernte-Ereignis schließt sein Stadium ab (z. B. „Ernte“ am Ende von BBCH 40–49 bei der Rübe),
  // deshalb gehört dieses Stadium vor der Ernte noch dazu.
  const ende = naechstes ? naechstes.stadium + (naechstes.ernte ? 1 : 0) : k.abschnitte.bbch.stadien.length;
  const stadien: number[] = [];
  for (let i = letztes.stadium; i < Math.max(ende, letztes.stadium + 1); i++) stadien.push(i);
  return {
    art: 'aufDemFeld',
    aussaat,
    ernte,
    letztes,
    naechstes,
    stadien: naechstes ? stadien : [letztes.stadium],
    tageBisErnte: ernte ? seitSaat(ernte.median) - t : null,
    offenesEnde: !ernte && !naechstes,
  };
}

/** Kachel im Zeitstrahl: jeder Monat hat zwei Hälften (1.–15. und 16.–Monatsende). */
export interface Halbmonat {
  monat: number;
  haelfte: 0 | 1;
  von: Tag;
  bis: Tag;
  aussaat: boolean;
  ernte: boolean;
  feld: boolean;
  heute: boolean;
  /** Andere beobachtete Schritte, deren Median in diese Hälfte fällt */
  schritte: Ereignis[];
}

export function zeitstrahl(k: KulturMitDaten, heute: Tag): Halbmonat[] {
  const ev = ereignisse(k);
  const aussaat = ev.find((e) => e.aussaat);
  const ernte = ev.find((e) => e.ernte);
  // Ohne Ernte-Angabe endet die markierte Feldzeit beim letzten beobachteten Schritt.
  const feldEnde = ernte?.median ?? (aussaat ? ev.reduce((x, e) => (abstand(aussaat.median, e.median) > abstand(aussaat.median, x) ? e.median : x), aussaat.median) : 0);
  const ueberlappt = (a: Tag, b: Tag, von: Tag, bis: Tag) => imBereich(a, von, bis) || imBereich(von, a, b);
  const kacheln: Halbmonat[] = [];
  for (let m = 0; m < 12; m++) {
    for (const h of [0, 1] as const) {
      const von = MONATSANFANG[m] + (h === 0 ? 0 : 15);
      const bis = h === 0 ? MONATSANFANG[m] + 14 : MONATSANFANG[m] + MONATSLAENGE[m] - 1;
      const mitte = Math.round((von + bis) / 2);
      kacheln.push({
        monat: m,
        haelfte: h,
        von,
        bis,
        aussaat: !!aussaat && ueberlappt(von, bis, aussaat.von, aussaat.bis),
        ernte: !!ernte && ueberlappt(von, bis, ernte.von, ernte.bis),
        feld: !!aussaat && imBereich(mitte, aussaat.median, feldEnde),
        heute: heute >= von && heute <= bis,
        schritte: ev.filter((e) => !e.aussaat && !e.ernte && e.median >= von && e.median <= bis),
      });
    }
  }
  return kacheln;
}

/** Maßnahmen eines Stadiums (Fachwerte), für die Anzeige „nächste Maßnahme“. */
export const massnahmenVon = (s: BbchStadium | undefined) => s?.massnahmen ?? [];
