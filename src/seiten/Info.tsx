import { Hauptnav } from '../components/Hauptnav';

export function InfoSeite() {
  return (
    <>
      <header className="kopf">
        <h1 className="titel-gross" style={{ fontSize: 28 }}>Info</h1>
      </header>
      <main className="inhalt">
        <section className="karte">
          <h3>Wofür ist die App?</h3>
          <p style={{ margin: 0 }}>
            Ratgeber für Ackerkulturen in Deutschland: pro Kultur die wichtigsten Anbaudaten, jeder Wert mit Quelle, Fundstelle,
            Region und Stand.
          </p>
        </section>
        <section className="karte">
          <h3>So liest du die Werte</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10, fontSize: 14 }}>
            <span><span className="abzeichen abzeichen--ungeprueft">ungeprüft</span> Wert aus der Quelle übernommen, fachlich noch nicht freigegeben.</span>
            <span><span className="abzeichen abzeichen--geprueft">geprüft</span> Wert wurde fachlich geprüft und freigegeben.</span>
            <span><span className="abzeichen abzeichen--platzhalter">Platzhalter</span> Noch nicht recherchiert.</span>
            <span><span className="keine-angabe" style={{ display: 'inline-block', padding: '0 8px' }}>Keine Angabe</span> Gesucht, aber keine belegte Quelle gefunden.</span>
          </div>
        </section>
        <section className="karte">
          <h3>Was die App nicht enthält</h3>
          <p style={{ margin: 0 }}>
            Keine Pflanzenschutzmittel und Aufwandmengen, keine Ertragsprognose. Der N-Bedarfswert ist ein Ausgangswert und ersetzt
            nicht die Düngebedarfsermittlung nach Düngeverordnung.
          </p>
        </section>
        <section className="karte">
          <h3>Regionen</h3>
          <p style={{ margin: 0 }}>
            Bundesweite Werte (DE) und internationale Angaben (INT) siehst du immer. Wählst du ein Bundesland, werden nur dessen
            Länderwerte zusätzlich angezeigt. Weichen Quellen voneinander ab, stehen die Werte nebeneinander.
          </p>
        </section>
      </main>
      <Hauptnav aktiv="info" />
    </>
  );
}
