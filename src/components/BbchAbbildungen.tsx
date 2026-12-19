import { abbildungenFuer, LIZENZ } from '../bbch-abbildungen';

/** Zeichnungen aus der BBCH-Monografie für einen Code-Bereich, mit Namensnennung nach CC BY 4.0. */
export function BbchAbbildungen({ kulturId, bereich, max = 6 }: { kulturId: string; bereich: string; max?: number }) {
  const t = abbildungenFuer(kulturId, bereich);
  if (!t || t.abbildungen.length === 0) return null;
  const liste = t.abbildungen.slice(0, max);
  const seiten = [...new Set(liste.map((a) => a.seite))].join(', ');
  return (
    <figure className="bbch-bilder">
      <div className="bbch-bilder-raster">
        {liste.map((a) => (
          <a key={a.code} href={import.meta.env.BASE_URL + a.datei} target="_blank" rel="noopener noreferrer" className="bbch-bild">
            <img src={import.meta.env.BASE_URL + a.datei} alt={`BBCH ${a.code}, Zeichnung ${t.gruppe.name}`} loading="lazy" />
            <span>BBCH {a.code}</span>
          </a>
        ))}
      </div>
      <figcaption>
        Zeichnungen: {t.gruppe.name}. BBCH-Monografie (Meier 2018), Julius Kühn-Institut, S. {seiten};{' '}
        <a className="text-link" href={LIZENZ.url} target="_blank" rel="noopener noreferrer">{LIZENZ.name}</a>, Ausschnitte.
      </figcaption>
    </figure>
  );
}
