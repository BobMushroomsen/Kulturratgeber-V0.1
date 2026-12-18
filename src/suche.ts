import { ABSCHNITTE, sammleFachwerte, type Kultur } from './schema';

export interface Treffer {
  kulturId: string;
  kulturName: string;
  abschnittSlug?: string;
  abschnittTitel?: string;
  text: string;
}

const norm = (s: string) =>
  s.toLocaleLowerCase('de-DE').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ß/g, 'ss');

/** Volltextsuche über Kulturnamen, Themen, Bezeichnungen, Texte und Krankheiten. */
export function suche(kulturen: Kultur[], anfrage: string, max = 30): Treffer[] {
  const woerter = norm(anfrage).split(/\s+/).filter(Boolean);
  if (woerter.length === 0) return [];
  const passt = (s: string) => {
    const n = norm(s);
    return woerter.every((w) => n.includes(w));
  };
  const treffer: Treffer[] = [];
  for (const k of kulturen) {
    if (passt(`${k.name} ${k.lateinisch}`)) treffer.push({ kulturId: k.id, kulturName: k.name, text: `${k.name} – ganze Kultur` });
    if (k.bearbeitung === 'in Vorbereitung') continue;
    for (const a of ABSCHNITTE) {
      const inhalt = k.abschnitte[a.key];
      const gesehen = new Set<string>();
      const kandidaten: string[] = [a.titel];
      const sammle = (o: unknown) => {
        if (Array.isArray(o)) o.forEach(sammle);
        else if (o && typeof o === 'object') {
          const r = o as Record<string, unknown>;
          for (const f of ['thema', 'name', 'code']) if (typeof r[f] === 'string') kandidaten.push(r[f] as string);
          Object.values(r).forEach(sammle);
        }
      };
      sammle(inhalt);
      for (const f of sammleFachwerte(inhalt)) {
        kandidaten.push(f.bezeichnung);
        if (f.wert.typ === 'text') kandidaten.push(f.wert.text);
      }
      for (const c of kandidaten) {
        if (!gesehen.has(c) && passt(c)) {
          gesehen.add(c);
          treffer.push({ kulturId: k.id, kulturName: k.name, abschnittSlug: a.slug, abschnittTitel: a.titel, text: c });
        }
      }
    }
  }
  return treffer.slice(0, max);
}
