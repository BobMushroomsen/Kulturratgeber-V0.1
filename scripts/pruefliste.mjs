/**
 * Erzeugt PRUEFLISTE.md: alle Fachwerte aller Kulturen mit Quelle, Fundstelle, Stand und Status.
 * Aufruf: npm run pruefliste
 */
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

const ABSCHNITTE = {
  standortFruchtfolge: '1 Standort und Fruchtfolge',
  bodenbearbeitung: '2 Bodenbearbeitung',
  aussaat: '3 Sorten, Saat',
  naehrstoffe: '4 Nährstoffe',
  bbch: '5 BBCH',
  krankheitenSchaedlinge: '6 Krankheiten, Schädlinge',
  ernteQualitaet: '7 Ernte, Qualität',
};

const quellen = Object.fromEntries(JSON.parse(readFileSync('data/quellen.json', 'utf8')).map((q) => [q.id, q]));
const zelle = (s) => String(s ?? '').replace(/\|/g, '\\|').replace(/\n/g, ' ');

function wertText(w) {
  switch (w.typ) {
    case 'zahl': return String(w.zahl).replace('.', ',');
    case 'spanne': return `${String(w.von).replace('.', ',')}–${String(w.bis).replace('.', ',')}`;
    case 'text': return w.text;
    case 'keineAngabe': return `**Keine Angabe** (${w.grund})`;
    case 'platzhalter': return '_Platzhalter_';
    default: return '?';
  }
}

function sammle(knoten, ziel) {
  if (Array.isArray(knoten)) knoten.forEach((k) => sammle(k, ziel));
  else if (knoten && typeof knoten === 'object') {
    if ('wert' in knoten && 'status' in knoten && 'quelle' in knoten) ziel.push(knoten);
    else Object.values(knoten).forEach((v) => sammle(v, ziel));
  }
  return ziel;
}

const zeilen = ['# Prüfliste', '', `Automatisch erzeugt mit \`npm run pruefliste\` am ${new Date().toISOString().slice(0, 10)}. Nicht von Hand bearbeiten – Änderungen gehören in die Dateien unter \`/data\`.`, ''];
const kulturen = readdirSync('data').filter((d) => d.endsWith('.json') && d !== 'quellen.json')
  .map((d) => JSON.parse(readFileSync(`data/${d}`, 'utf8')))
  .sort((a, b) => a.reihenfolge - b.reihenfolge);

for (const k of kulturen) {
  zeilen.push(`## ${k.name}`, '');
  if (!k.abschnitte) {
    zeilen.push('_In Vorbereitung – noch keine Werte._', '');
    continue;
  }
  const alle = Object.entries(k.abschnitte).flatMap(([key, inhalt]) => sammle(inhalt, []).map((f) => ({ abschnitt: ABSCHNITTE[key], f })));
  const z = (pred) => alle.filter(({ f }) => pred(f)).length;
  zeilen.push(
    `Werte gesamt: **${alle.length}** · echte Werte: **${z((f) => !['platzhalter', 'keineAngabe'].includes(f.wert.typ))}** · Keine Angabe: **${z((f) => f.wert.typ === 'keineAngabe')}** · Platzhalter: **${z((f) => f.wert.typ === 'platzhalter')}** · geprüft: **${z((f) => f.status === 'geprüft')}**`,
    '',
    '| ✓ | Abschnitt | ID | Bezeichnung | Wert | Einheit | Region | Quelle | Fundstelle | Stand | Status | URL |',
    '|---|---|---|---|---|---|---|---|---|---|---|---|',
  );
  for (const { abschnitt, f } of alle) {
    const q = quellen[f.quelle];
    zeilen.push(`| ☐ | ${[abschnitt, f.id, f.bezeichnung, wertText(f.wert), f.einheit ?? '–', f.region, q ? q.herausgeber : `FEHLT: ${f.quelle}`, f.fundstelle, f.stand, f.status, f.url].map(zelle).join(' | ')} |`);
  }
  zeilen.push('');
}
writeFileSync('PRUEFLISTE.md', zeilen.join('\n'));
console.log('PRUEFLISTE.md geschrieben.');
