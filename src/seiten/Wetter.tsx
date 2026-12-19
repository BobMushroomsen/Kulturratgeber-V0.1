import { Hauptnav } from '../components/Hauptnav';
import { DwdQuelle, FrostVergleich, StationWahl, WetterTabellen } from '../components/Wetter';
import { useWetter } from '../wetter';

export function WetterSeite() {
  const w = useWetter();
  return (
    <>
      <header className="kopf">
        <h1 className="titel-gross" style={{ fontSize: 28 }}>Wetter</h1>
        {w.status === 'bereit' && <StationWahl w={w} />}
      </header>
      <main className="inhalt">
        {w.status === 'laedt' && <p className="gedaempft">Wetterdaten werden geladen …</p>}
        {w.status === 'fehlt' && (
          <div className="keine-angabe">Wetterdaten sind gerade nicht verfügbar (ohne Internetverbindung oder noch nicht abgerufen).</div>
        )}
        {w.status === 'bereit' && !w.stationId && (
          <p className="gedaempft" style={{ margin: 0 }}>
            Wähle eine Station. Die Messwerte stammen vom Vortag, die Vorhersage aus dem DWD-Modell MOSMIX; beides wird täglich aktualisiert.
          </p>
        )}
        {w.daten && (
          <>
            <h2 style={{ fontSize: 22, fontWeight: 500 }}>
              {w.daten.name} <span className="gedaempft" style={{ fontSize: 14 }}>· {w.daten.land} · {w.daten.hoehe} m</span>
            </h2>
            <FrostVergleich d={w.daten} />
            <WetterTabellen d={w.daten} />
          </>
        )}
        {w.status === 'bereit' && <DwdQuelle index={w.index} />}
      </main>
      <Hauptnav aktiv="wetter" />
    </>
  );
}
