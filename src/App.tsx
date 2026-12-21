import { daten } from './daten';
import { useRoute } from './route';
import { useRegion, useThema } from './zustand';
import { Start } from './seiten/Start';
import { KulturSeite } from './seiten/Kultur';
import { QuellenSeite } from './seiten/Quellen';
import { InfoSeite } from './seiten/Info';
import { WetterSeite } from './seiten/Wetter';
import { KulturAuswahl } from './seiten/KulturAuswahl';
import { hatErtragsprognose, prognoseFuer } from './ertrag-liste';
import { Hauptnav } from './components/Hauptnav';
import { link } from './route';
import { lazy, Suspense } from 'react';

// Die Ertragsseite bringt die Kreisdaten mit (rund 350 KB) und wird erst bei Bedarf geladen.
const ErtragSeite = lazy(() => import('./seiten/Ertrag').then((m) => ({ default: m.ErtragSeite })));
// Roggen, Silomais, Zuckerrübe: gemeinsame Seite, Modelldatei wird je Kultur nachgeladen.
const ErtragKulturSeite = lazy(() => import('./seiten/ErtragKultur').then((m) => ({ default: m.ErtragKulturSeite })));
const laedt = <main className="inhalt"><p className="gedaempft">Lade Ertragsmodell …</p></main>;

export function App() {
  const route = useRoute();
  const { thema, umschalten } = useThema();
  const { region, setRegion } = useRegion();

  let inhalt: JSX.Element;
  if (route.seite === 'kultur') {
    const k = daten.kulturen.find((x) => x.id === route.id);
    if (k && k.bearbeitung !== 'in Vorbereitung' && hatErtragsprognose(k.id) && route.abschnitt === null) {
      inhalt = <KulturAuswahl kultur={k} thema={thema} umschalten={umschalten} />;
    } else if (k && k.bearbeitung !== 'in Vorbereitung' && route.abschnitt === 'ertrag' && prognoseFuer(k.id, route.variante)) {
      const p = prognoseFuer(k.id, route.variante)!;
      inhalt =
        p.modell === 'winterweizen' ? (
          <Suspense fallback={laedt}><ErtragSeite kulturId={k.id} kulturName={k.name} /></Suspense>
        ) : (
          <Suspense fallback={laedt}><ErtragKulturSeite key={p.modell} modellId={p.modell!} kulturId={k.id} kulturName={k.name} /></Suspense>
        );
    } else if (k && k.bearbeitung !== 'in Vorbereitung') {
      inhalt = (
        <KulturSeite kultur={k} abschnittSlug={route.abschnitt} region={region} setRegion={setRegion} thema={thema} umschalten={umschalten} />
      );
    } else {
      inhalt = (
        <>
          <main className="inhalt">
            <h1>{k ? `${k.name} ist in Vorbereitung` : 'Kultur nicht gefunden'}</h1>
            <a className="text-link" href={link.start()}>Zur Übersicht</a>
          </main>
          <Hauptnav aktiv="start" />
        </>
      );
    }
  } else if (route.seite === 'quellen') {
    inhalt = <QuellenSeite />;
  } else if (route.seite === 'ertrag') {
    inhalt = <Suspense fallback={laedt}><ErtragSeite /></Suspense>;
  } else if (route.seite === 'wetter') {
    inhalt = <WetterSeite />;
  } else if (route.seite === 'info') {
    inhalt = <InfoSeite />;
  } else {
    inhalt = (
      <>
        <Start anfangsSuche={route.suche} region={region} setRegion={setRegion} thema={thema} umschalten={umschalten} />
        <Hauptnav aktiv="start" />
      </>
    );
  }

  return (
    <div className="app">
      {daten.fehler.length > 0 && (
        <div className="fehlerkasten" role="alert" style={{ margin: 16 }}>
          <strong>Datenfehler – bitte Dateien in /data korrigieren:</strong>
          {daten.fehler.map((f) => (
            <div key={f.datei}>
              {f.datei}: {f.meldungen.slice(0, 5).join('; ')}
            </div>
          ))}
        </div>
      )}
      {inhalt}
    </div>
  );
}
