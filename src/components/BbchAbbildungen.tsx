import { abbildungenFuer, ersatzFuer, LIZENZ, type Abbildung, type AbbildungsGruppe } from '../bbch-abbildungen';

function Quelle({ gruppe, seiten }: { gruppe: AbbildungsGruppe; seiten: string }) {
  return (
    <>
      Zeichnungen: {gruppe.name}. BBCH-Monografie (Meier 2018), Julius Kühn-Institut, S. {seiten};{' '}
      <a className="text-link" href={LIZENZ.url} target="_blank" rel="noopener noreferrer">{LIZENZ.name}</a>, Ausschnitte.
    </>
  );
}

function Bild({ a, gruppe, ersatz }: { a: Abbildung; gruppe: AbbildungsGruppe; ersatz?: boolean }) {
  return (
    <a href={import.meta.env.BASE_URL + a.datei} target="_blank" rel="noopener noreferrer" className={`bbch-bild${ersatz ? ' bbch-bild--ersatz' : ''}`}>
      <img src={import.meta.env.BASE_URL + a.datei} alt={`BBCH ${a.code}, Zeichnung ${gruppe.name}`} loading="lazy" />
      <span>{ersatz ? `Ersatz: BBCH ${a.code}` : `BBCH ${a.code}`}</span>
    </a>
  );
}

/**
 * Zeichnungen aus der BBCH-Monografie für einen Code-Bereich, mit Namensnennung nach CC BY 4.0.
 * Fehlt in der Monografie eine Zeichnung für den Bereich, erscheint die nächstliegende als gekennzeichneter Ersatz.
 */
export function BbchAbbildungen({ kulturId, bereich, max = 6 }: { kulturId: string; bereich: string; max?: number }) {
  const t = abbildungenFuer(kulturId, bereich);
  if (t && t.abbildungen.length > 0) {
    const liste = t.abbildungen.slice(0, max);
    const seiten = [...new Set(liste.map((a) => a.seite))].join(', ');
    return (
      <figure className="bbch-bilder">
        <div className="bbch-bilder-raster">
          {liste.map((a) => <Bild key={a.code} a={a} gruppe={t.gruppe} />)}
        </div>
        <figcaption><Quelle gruppe={t.gruppe} seiten={seiten} /></figcaption>
      </figure>
    );
  }
  const e = ersatzFuer(kulturId, bereich);
  if (!e) return null;
  return (
    <figure className="bbch-bilder">
      <div className="bbch-bilder-raster">
        <Bild a={e.abbildung} gruppe={e.gruppe} ersatz />
      </div>
      <figcaption>
        <strong>Keine eigene Zeichnung:</strong> Die Monografie zeigt für BBCH {bereich} keine Abbildung. Zur Orientierung
        steht hier das nächstliegende gezeichnete Stadium (BBCH {e.abbildung.code}).{' '}
        <Quelle gruppe={e.gruppe} seiten={String(e.abbildung.seite)} />
      </figcaption>
    </figure>
  );
}
