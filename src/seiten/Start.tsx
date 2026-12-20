import { useMemo, useState } from 'react';
import { daten } from '../daten';
import { link } from '../route';
import { suche } from '../suche';
import { Logo, Lupe } from '../symbole';
import { KulturSymbol } from '../kultursymbole';
import { RegionWahl } from '../components/RegionWahl';
import { ThemaSchalter } from '../components/ThemaSchalter';
import type { RegionFilter, Thema } from '../zustand';

interface Props {
  anfangsSuche: string;
  region: RegionFilter;
  setRegion: (r: RegionFilter) => void;
  thema: Thema;
  umschalten: () => void;
}

export function Start({ anfangsSuche, region, setRegion, thema, umschalten }: Props) {
  const [anfrage, setAnfrage] = useState(anfangsSuche);
  const treffer = useMemo(() => suche(daten.kulturen, anfrage), [anfrage]);

  return (
    <>
      <header className="kopf">
        <div className="kopf-zeile">
          <a className="logo" href={link.start()}>
            <Logo />
            <span>Kultur-Steckbriefe</span>
          </a>
          <ThemaSchalter thema={thema} umschalten={umschalten} />
        </div>
        <h1 className="nur-sr">Kultur-Steckbriefe</h1>
        <form role="search" onSubmit={(e) => e.preventDefault()}>
          <label className="suchfeld" htmlFor="suche">
            <Lupe />
            <span className="nur-sr">Suche</span>
            <input
              id="suche"
              type="search"
              placeholder="Kultur oder Thema suchen"
              value={anfrage}
              onChange={(e) => setAnfrage(e.target.value)}
              autoComplete="off"
            />
          </label>
        </form>
        <RegionWahl region={region} setRegion={setRegion} />
      </header>

      <main className="inhalt">
        {anfrage.trim() ? (
          <>
            <h2 className="marke">Treffer · {treffer.length}</h2>
            {treffer.length === 0 && <p className="gedaempft">Nichts gefunden. Andere Schreibweise oder Oberbegriff versuchen.</p>}
            <ul className="trefferliste">
              {treffer.map((t, i) => (
                <li key={i}>
                  <a href={link.kultur(t.kulturId, t.abschnittSlug)}>
                    <span>{t.text}</span>
                    <span className="gedaempft" style={{ fontSize: 12 }}>
                      {t.kulturName}{t.abschnittTitel ? ` · ${t.abschnittTitel}` : ''}
                    </span>
                  </a>
                </li>
              ))}
            </ul>
          </>
        ) : (
          <>
            <h2 className="marke">Kulturen · {daten.kulturen.length}</h2>
            <ul className="kacheln">
              {daten.kulturen.map((k) =>
                k.bearbeitung === 'in Vorbereitung' ? (
                  <li key={k.id}>
                    <div className="kachel kachel--vorbereitung">
                      <span className="kachel-symbol"><KulturSymbol id={k.id} groesse="100%" /></span>
                      <span className="kachel-name">{k.name}</span>
                      <span className="kachel-zusatz">in Vorbereitung</span>
                    </div>
                  </li>
                ) : (
                  <li key={k.id}>
                    <a className="kachel" href={link.kultur(k.id)}>
                      <span className="kachel-symbol"><KulturSymbol id={k.id} groesse="100%" /></span>
                      <span className="kachel-name">{k.name}</span>
                      <span className="kachel-zusatz"><i>{k.lateinisch}</i></span>
                    </a>
                  </li>
                ),
              )}
            </ul>
          </>
        )}
        <p className="fusszeile">
          Alle Werte sind fachlich freigegeben (Stand 19.12.2026).
          <br />
          Ohne Pflanzenschutzmittel und Aufwandmengen.
          <br />
          <a className="text-link" href={link.info()}>Info: Kennzeichnungen, Abbildungen, Wetter, Ertragsschätzung</a>
        </p>
      </main>
    </>
  );
}
