import { useMemo, useState } from 'react';
import { daten } from '../daten';
import { link } from '../route';
import { suche } from '../suche';
import { Aehre, Logo, Lupe, Pfeil } from '../symbole';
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
        <h1 className="titel-gross">
          Jeder Wert.
          <br />
          Jede Quelle.
        </h1>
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
            {daten.kulturen.map((k) =>
              k.bearbeitung === 'in Vorbereitung' ? (
                <div key={k.id} className="kulturkarte kulturkarte--vorbereitung">
                  <span className="symbol" aria-hidden />
                  <span style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 2 }}>
                    <span className="name">{k.name}</span>
                    <span style={{ fontSize: 12 }}>in Vorbereitung</span>
                  </span>
                </div>
              ) : (
                <a key={k.id} className="kulturkarte" href={link.kultur(k.id)}>
                  <span className="symbol"><Aehre /></span>
                  <span style={{ flex: 1, minWidth: 0, display: 'flex', flexDirection: 'column', gap: 4 }}>
                    <span className="name">{k.name}</span>
                    <span className="gedaempft" style={{ fontSize: 12, display: 'flex', gap: 8, alignItems: 'center', flexWrap: 'wrap' }}>
                      <i>{k.lateinisch}</i> · 7 Abschnitte
                    </span>
                  </span>
                  <span className="pfeil"><Pfeil /></span>
                </a>
              ),
            )}
          </>
        )}
        <p className="fusszeile">
          Alle Werte sind ungeprüft, bis sie fachlich freigegeben werden.
          <br />
          Ohne Pflanzenschutzmittel und Aufwandmengen.
        </p>
      </main>
    </>
  );
}
