import { quelleZu } from '../daten';
import { formatiereStand, formatiereWert, regionName } from '../format';
import type { Fachwert as FachwertT } from '../schema';

/** Zeigt nur „ungeprüft“ an; geprüfte Werte brauchen kein Abzeichen. */
export function StatusAbzeichen({ status }: { status: FachwertT['status'] }) {
  if (status === 'geprüft') return null;
  return (
    <span className="abzeichen abzeichen--ungeprueft" title="Prüfstatus">
      {status}
    </span>
  );
}

/** Der eigentliche Wert: Zahl/Spanne groß, Text normal, Platzhalter/Keine Angabe deutlich markiert. */
export function WertInhalt({ f, gross = false }: { f: FachwertT; gross?: boolean }) {
  const w = f.wert;
  if (w.typ === 'platzhalter') {
    return (
      <div className="platzhalter" data-platzhalter>
        [Platzhalter{f.einheit ? ` · ${f.einheit}` : ''}] geplant: {w.geplant}
      </div>
    );
  }
  if (w.typ === 'keineAngabe') {
    return (
      <div className="keine-angabe">
        <strong>Keine Angabe.</strong> {w.grund}
      </div>
    );
  }
  if (w.typ === 'text') return <p className="wert-text" style={{ margin: 0 }}>{w.text}</p>;
  return (
    <div className="wert-zahl">
      <span className="zahl" style={gross ? undefined : { fontSize: 30 }}>
        {formatiereWert(w)}
      </span>
      {f.einheit && <span className="einheit">{f.einheit}</span>}
    </div>
  );
}

export function QuellenAngabe({ f }: { f: FachwertT }) {
  const q = quelleZu(f);
  return (
    <details className="quelle">
      <summary>
        Quelle: {q?.herausgeber ?? f.quelle} · {f.region}
      </summary>
      <dl>
        <dt>Quelle</dt>
        <dd>{q?.titel ?? f.quelle}</dd>
        <dt>Stelle</dt>
        <dd>{f.fundstelle}</dd>
        <dt>Region</dt>
        <dd>{regionName(f.region)}</dd>
        <dt>Stand</dt>
        <dd>{f.stand === 'offen' ? 'offen (noch nicht recherchiert)' : formatiereStand(f.stand)}</dd>
        <dt>URL</dt>
        <dd>
          <a className="text-link" href={f.url} target="_blank" rel="noopener noreferrer">
            {f.url.replace(/^https?:\/\//, '')}
          </a>
        </dd>
        {q?.hinweis && (
          <>
            <dt>Hinweis</dt>
            <dd>{q.hinweis}</dd>
          </>
        )}
      </dl>
    </details>
  );
}

/** Kachel für einen Fachwert innerhalb einer Angabe. */
export function WertKachel({ f, titel, gross }: { f: FachwertT; titel?: string; gross?: boolean }) {
  return (
    <div className="wert" data-fachwert={f.id}>
      <div className="wert-kopf">
        <span>{titel ?? f.bezeichnung}</span>
        <StatusAbzeichen status={f.status} />
      </div>
      <WertInhalt f={f} gross={gross} />
      {f.hinweis && <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>{f.hinweis}</p>}
      <QuellenAngabe f={f} />
    </div>
  );
}
