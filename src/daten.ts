import { Kultur, Quellen, sammleFachwerte, type Fachwert, type Kultur as KulturT, type Quelle } from './schema';

/**
 * Lädt alle Datendateien aus /data. Jede *.json außer quellen.json ist eine Kultur.
 * Eine neue Kultur = eine neue JSON-Datei, kein Code nötig.
 */
const dateien = import.meta.glob('../data/*.json', { eager: true, import: 'default' }) as Record<string, unknown>;

export interface Ladefehler {
  datei: string;
  meldungen: string[];
}

function dateiname(pfad: string) {
  return pfad.split('/').pop() ?? pfad;
}

export function ladeDaten(roh: Record<string, unknown> = dateien) {
  const fehler: Ladefehler[] = [];
  const kulturen: KulturT[] = [];
  let quellen: Quelle[] = [];

  for (const [pfad, inhalt] of Object.entries(roh)) {
    const name = dateiname(pfad);
    const ergebnis = name === 'quellen.json' ? Quellen.safeParse(inhalt) : Kultur.safeParse(inhalt);
    if (!ergebnis.success) {
      fehler.push({
        datei: name,
        meldungen: ergebnis.error.issues.map((i) => `${i.path.join('.') || '(Wurzel)'}: ${i.message}`),
      });
      continue;
    }
    if (name === 'quellen.json') quellen = ergebnis.data as Quelle[];
    else kulturen.push(ergebnis.data as KulturT);
  }

  // Querverweise prüfen: jede Quelle existiert, Fachwert-IDs sind eindeutig.
  const quellIds = new Set(quellen.map((q) => q.id));
  for (const k of kulturen) {
    const meldungen: string[] = [];
    const gesehen = new Set<string>();
    for (const f of sammleFachwerte(k)) {
      if (!quellIds.has(f.quelle)) meldungen.push(`${f.id}: Quelle „${f.quelle}“ fehlt in quellen.json`);
      if (gesehen.has(f.id)) meldungen.push(`${f.id}: ID doppelt vergeben`);
      gesehen.add(f.id);
    }
    if (meldungen.length) fehler.push({ datei: `${k.id}.json`, meldungen });
  }

  // Vor- und Folgefrucht verweisen auf Fachwerte, auch kulturübergreifend.
  const index = new Map<string, { f: Fachwert; kultur: KulturT }>();
  for (const k of kulturen) for (const f of sammleFachwerte(k)) index.set(f.id, { f, kultur: k });
  for (const k of kulturen) {
    if (k.bearbeitung === 'in Vorbereitung') continue;
    const s = k.abschnitte.standortFruchtfolge;
    const fehlend = [...(s.vorfrucht ?? []), ...(s.folgefrucht ?? [])].filter((id) => !index.has(id));
    if (fehlend.length) fehler.push({ datei: `${k.id}.json`, meldungen: fehlend.map((id) => `Vor-/Folgefrucht: Verweis „${id}“ findet keinen Fachwert`) });
  }

  kulturen.sort((a, b) => a.reihenfolge - b.reihenfolge);
  return { kulturen, quellen, fehler, index };
}

export const daten = ladeDaten();

/** Fachwert per ID (über alle Kulturen), mit der Kultur, zu der er gehört. */
export function fachwertZu(id: string) {
  return daten.index.get(id);
}

export function quelleZu(f: Fachwert): Quelle | undefined {
  return daten.quellen.find((q) => q.id === f.quelle);
}
