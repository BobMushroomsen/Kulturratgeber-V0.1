import { ABSCHNITTE, sammleFachwerte, type KulturMitDaten } from '../schema';
import { link } from '../route';
import { Runter, Zurueck } from '../symbole';
import { AbschnittInhalt } from '../components/Abschnitt';
import { ThemaSchalter } from '../components/ThemaSchalter';
import { RegionWahl } from '../components/RegionWahl';
import { AktuellerZustand, Kurzuebersicht, Zeitstrahl } from './Uebersicht';
import { WetterKarte } from '../components/Wetter';
import { useWetter } from '../wetter';
import type { RegionFilter, Thema } from '../zustand';

interface Props {
  kultur: KulturMitDaten;
  abschnittSlug: string | null;
  region: RegionFilter;
  setRegion: (r: RegionFilter) => void;
  thema: Thema;
  umschalten: () => void;
}

export function KulturSeite({ kultur, abschnittSlug, region, setRegion, thema, umschalten }: Props) {
  // Ohne Abschnitt (oder unbekannter Abschnitt) zeigt die Seite die Übersicht mit aktuellem Zustand (Schritt 00).
  const index = ABSCHNITTE.findIndex((a) => a.slug === abschnittSlug);
  const uebersicht = index < 0;
  const abschnitt = uebersicht ? null : ABSCHNITTE[index];
  const vorher = index > 0 ? ABSCHNITTE[index - 1] : null;
  const nachher = ABSCHNITTE[index + 1];
  const nr = (i: number) => String(i + 1).padStart(2, '0');
  const wetter = useWetter();
  const alle = sammleFachwerte(kultur.abschnitte);
  const ungeprueft = alle.filter((f) => f.status === 'ungeprüft').length;

  return (
    <>
      <header className="kopf">
        <div className="kopf-zeile">
          <a className="zurueck" href={link.start()}>
            <Zurueck /> Kulturen
          </a>
          <span style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            {ungeprueft > 0 && (
              <span className="abzeichen abzeichen--ungeprueft" title={`${ungeprueft} von ${alle.length} Werten ungeprüft`}>
                ungeprüft
              </span>
            )}
            <ThemaSchalter thema={thema} umschalten={umschalten} />
          </span>
        </div>
        <div>
          <h1 style={{ fontSize: 28, letterSpacing: '-0.02em' }}>{kultur.name}</h1>
          <span className="gedaempft" style={{ fontSize: 13 }}>
            <i>{kultur.lateinisch}</i>
            {kultur.bearbeitung === 'in Arbeit' ? ' · Daten in Arbeit' : ''}
          </span>
        </div>
        <nav aria-label="Fortschritt durch die Abschnitte" className="fortschritt">
          <a href={link.kultur(kultur.id)} aria-label="00 Übersicht und aktueller Zustand" aria-current={uebersicht ? 'step' : undefined} className={uebersicht ? undefined : 'erledigt'}>
            <span />
          </a>
          {ABSCHNITTE.map((a, i) => (
            <a
              key={a.slug}
              href={link.kultur(kultur.id, a.slug)}
              aria-label={`${nr(i)} ${a.titel}`}
              aria-current={i === index ? 'step' : undefined}
              className={i < index ? 'erledigt' : undefined}
            >
              <span />
            </a>
          ))}
        </nav>
        <label className="abschnittwahl">
          <span className="marke">{uebersicht ? 'Übersicht' : `Abschnitt ${nr(index)} / 07`}</span>
          <select
            value={abschnitt?.slug ?? ''}
            onChange={(e) => {
              window.location.hash = link.kultur(kultur.id, e.target.value || undefined);
            }}
          >
            <option value="">00 Übersicht und aktueller Zustand</option>
            {ABSCHNITTE.map((a, i) => (
              <option key={a.slug} value={a.slug}>
                {nr(i)} {a.titel}
              </option>
            ))}
          </select>
          <Runter groesse={18} />
        </label>
        <RegionWahl region={region} setRegion={setRegion} />
      </header>

      <main className="inhalt" id="abschnitt">
        {abschnitt ? (
          <>
            <h2 style={{ fontSize: 22, fontWeight: 500 }}>{abschnitt.titel}</h2>
            <AbschnittInhalt kultur={kultur} abschnitt={abschnitt.key} region={region} />
          </>
        ) : (
          <>
            <h2 style={{ fontSize: 22, fontWeight: 500 }}>Übersicht</h2>
            <AktuellerZustand kultur={kultur} region={region} />
            <Zeitstrahl kultur={kultur} region={region} />
            <Kurzuebersicht kultur={kultur} region={region} />
            {kultur.id === 'winterweizen' && (
              <a className="karte ertrag-link" href={link.ertrag()}>
                <span className="marke">Ertragsschätzung · Hessen</span>
                <strong>Erwarteten Ertrag für einen hessischen Landkreis schätzen</strong>
                <span className="gedaempft" style={{ fontSize: 12 }}>Modell aus Kreiserträgen und DWD-Wetter, mit Unsicherheitsband. Modellschätzung, ungeprüft.</span>
              </a>
            )}
            <WetterKarte kulturId={kultur.id} kulturName={kultur.name} w={wetter} />
          </>
        )}
      </main>

      <nav className="blaettern" aria-label="Abschnitt wechseln">
        {vorher ? (
          <a className="zurueck-knopf" href={link.kultur(kultur.id, vorher.slug)}>
            <span className="klein">← ZURÜCK</span>
            <span>{nr(index - 1)} {vorher.kurz}</span>
          </a>
        ) : !uebersicht ? (
          <a className="zurueck-knopf" href={link.kultur(kultur.id)}>
            <span className="klein">← ZURÜCK</span>
            <span>00 Übersicht</span>
          </a>
        ) : (
          <a className="zurueck-knopf" href={link.start()}>
            <span className="klein">← ÜBERSICHT</span>
            <span>Kulturen</span>
          </a>
        )}
        {nachher ? (
          <a className="weiter-knopf" href={link.kultur(kultur.id, nachher.slug)}>
            <span className="klein">WEITER →</span>
            <span>{nr(index + 1)} {nachher.kurz}</span>
          </a>
        ) : (
          <span className="leer" />
        )}
      </nav>
    </>
  );
}
