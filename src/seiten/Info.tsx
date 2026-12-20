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
            <span>Ohne Abzeichen: Wert wurde fachlich geprüft und freigegeben.</span>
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
        <section className="karte">
          <h3>Abbildungen</h3>
          <p style={{ margin: 0 }}>
            Die Zeichnungen der Entwicklungsstadien stammen aus dem Grafikteil der BBCH-Monografie: Meier, U. (Hrsg.) (2018):
            Entwicklungsstadien mono- und dikotyler Pflanzen, 2. Auflage, Julius Kühn-Institut. Sie stehen unter der Lizenz{' '}
            <a className="text-link" href="https://creativecommons.org/licenses/by/4.0/deed.de" target="_blank" rel="noopener noreferrer">
              CC BY 4.0
            </a>
            . In der App werden Ausschnitte einzelner Stadien gezeigt; die Getreide-Tafel ist ein allgemeines Schema für alle Getreidearten.
          </p>
        </section>
        <section className="karte">
          <h3>Ertragsschätzung</h3>
          <p style={{ margin: 0 }}>
            Für Winterweizen in 18 hessischen Landkreisen gibt es eine Ertragsschätzung. Sie stammt aus einem eigenen Modell (Panelmodell aus
            Kreiserträgen des Hessischen Statistischen Landesamts und DWD-Wetter) und ist eine Modellschätzung mit Unsicherheitsband, keine
            Fachquelle und keine Beratung. Das Modell ist noch nicht fachlich geprüft.
          </p>
        </section>
        <section className="karte">
          <h3>Wetter</h3>
          <p style={{ margin: 0 }}>
            Die Wetterdaten stammen vom Deutschen Wetterdienst (Open Data) und werden zweimal täglich abgerufen: Messwerte der
            Stationen vom Vortag, Bodentemperatur in 5 cm Tiefe, die Vorhersage der Nachttiefstwerte (MOSMIX) und die phänologischen
            Sofortmeldungen aus dem Umkreis von 50 km. Verglichen wird nur mit Temperaturwerten, die schon im Steckbrief stehen; die App
            setzt keine eigenen Grenzwerte. Für die Wahl der nächsten Station wird der Standort nur auf dem Gerät verwendet.
          </p>
        </section>
      </main>
      <Hauptnav aktiv="info" />
    </>
  );
}
