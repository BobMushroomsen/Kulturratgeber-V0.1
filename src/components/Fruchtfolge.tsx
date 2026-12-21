import { quelleZu } from '../daten';
import { formatiereWert, sichtbar } from '../format';
import type { Fachwert } from '../schema';
import type { RegionFilter } from '../zustand';
import { KartenKopf, StatusAbzeichen } from './Fachwert';

export interface Eignung {
  geeignet: Fachwert[];
  ungeeignet: Fachwert[];
}

/** Bezeichnungen, die nur die Zeile benennen und deshalb nicht neben der Kultur stehen. */
const STANDARD = /^(Vor|Folge)frucht (geeignet|ungeeignet)$/;

function text(f: Fachwert) {
  return f.wert.typ === 'text' ? f.wert.text : formatiereWert(f.wert);
}

/** Eine Zeile: Kulturen, darunter knapp Grund und Herausgeber (Vor-/Folgefrucht gilt bundesweit, daher ohne Region). */
export function KulturListe({ werte, art }: { werte: Fachwert[]; art: 'geeignet' | 'ungeeignet' }) {
  return (
    <ul className={`fruchtfolge-liste fruchtfolge-liste--${art}`}>
      {werte.length === 0 ? (
        <li className="gedaempft">Keine Angabe.</li>
      ) : (
        werte.map((f) => {
          const grund = STANDARD.test(f.bezeichnung) ? '' : f.bezeichnung;
          const q = quelleZu(f);
          return (
            <li key={f.id} data-fachwert={f.id}>
              <span className="fruchtfolge-kulturen">{text(f)}</span>
              <span className="punkt-meta">
                {grund && `${grund} · `}
                {q?.herausgeber.replace(/\s*\(.*\)$/, '') ?? f.quelle} <StatusAbzeichen status={f.status} />
              </span>
            </li>
          );
        })
      )}
    </ul>
  );
}

/** Karte „Vorfrucht“ bzw. „Folgefrucht“ mit geeigneten und ungeeigneten Kulturen. */
export function FruchtfolgeKarte({ titel, eignung, region }: { titel: string; eignung: Eignung; region: RegionFilter }) {
  const gut = eignung.geeignet.filter((f) => sichtbar(f, region));
  const schlecht = eignung.ungeeignet.filter((f) => sichtbar(f, region));
  return (
    <section className="karte" aria-label={titel}>
      <KartenKopf titel={titel} werte={[...gut, ...schlecht].map((f) => ({ f }))} />
      <h4 className="fruchtfolge-titel">Geeignet</h4>
      <KulturListe werte={gut} art="geeignet" />
      <h4 className="fruchtfolge-titel">Ungeeignet</h4>
      <KulturListe werte={schlecht} art="ungeeignet" />
    </section>
  );
}
