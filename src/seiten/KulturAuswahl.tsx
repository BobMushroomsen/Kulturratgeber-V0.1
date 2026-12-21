import { Hauptnav } from '../components/Hauptnav';
import { ThemaSchalter } from '../components/ThemaSchalter';
import { ERTRAGSPROGNOSEN } from '../ertrag-liste';
import { KulturSymbol } from '../kultursymbole';
import { link } from '../route';
import type { KulturMitDaten } from '../schema';
import { Ertrag, Pfeil, Zurueck } from '../symbole';
import type { Thema } from '../zustand';

/** Nach der Kulturwahl, wenn eine Ertragsprognose vorliegt: oben Steckbrief (Kulturführung), unten Ertragsprognose. */
export function KulturAuswahl({ kultur, thema, umschalten }: { kultur: KulturMitDaten; thema: Thema; umschalten: () => void }) {
  const prognosen = ERTRAGSPROGNOSEN[kultur.id] ?? [];
  return (
    <>
      <header className="kopf">
        <div className="kopf-zeile">
          <a className="zurueck" href={link.start()}>
            <Zurueck /> Kulturen
          </a>
          <ThemaSchalter thema={thema} umschalten={umschalten} />
        </div>
        <div>
          <h1 style={{ fontSize: 28, letterSpacing: '-0.02em' }}>{kultur.name}</h1>
          <span className="gedaempft" style={{ fontSize: 13 }}><i>{kultur.lateinisch}</i></span>
        </div>
      </header>
      <main className="inhalt">
        <nav className="wahl-kacheln" aria-label={`${kultur.name}: Bereich wählen`}>
          <a className="wahl-kachel" href={link.uebersicht(kultur.id)}>
            <span className="wahl-kachel-symbol"><KulturSymbol id={kultur.id} groesse="100%" /></span>
            <span className="wahl-kachel-text">
              <span className="marke">Kulturführung</span>
              <span className="wahl-kachel-titel">Steckbrief</span>
              <span className="gedaempft">Aktueller Zustand, Standort, Aussaat, Düngung, BBCH-Stadien, Krankheiten, Ernte – jeder Wert mit Quelle.</span>
            </span>
            <Pfeil />
          </a>
          {prognosen.map((p) => {
            const inhalt = (
              <>
                <span className="wahl-kachel-symbol wahl-kachel-symbol--linie"><Ertrag groesse={52} /></span>
                <span className="wahl-kachel-text">
                  <span className="marke">{p.gebiet}</span>
                  <span className="wahl-kachel-titel">{p.titel.replace('Ertragsprognose', 'Ertrags\u00adprognose')}</span>
                  <span className="gedaempft">{p.beschreibung}</span>
                  {p.modell && p.status === 'ungeprüft' && (
                    <span className="abzeichen abzeichen--ungeprueft" style={{ alignSelf: 'flex-start' }}>Modell · ungeprüft</span>
                  )}
                </span>
              </>
            );
            return p.modell ? (
              <a key={p.titel} className="wahl-kachel" href={link.kulturErtrag(kultur.id, p.variante)}>
                {inhalt}
                <Pfeil />
              </a>
            ) : (
              <div key={p.titel} className="wahl-kachel wahl-kachel--gesperrt" aria-disabled="true">
                {inhalt}
              </div>
            );
          })}
        </nav>
      </main>
      <Hauptnav aktiv="start" />
    </>
  );
}
