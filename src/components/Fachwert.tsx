import { useId, useState, type ReactNode } from 'react';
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

/** Quellenangaben eines Fachwerts (Quelle, Stelle, Region, Stand, URL). */
export function QuellenDetails({ f, titel }: { f: FachwertT; titel?: string }) {
  const q = quelleZu(f);
  return (
    <div className="quelle quelle-eintrag">
      {titel && <div className="quelle-titel">{titel}</div>}
      <dl>
        <dt>Quelle</dt>
        <dd>{q ? `${q.herausgeber}: ${q.titel}` : f.quelle}</dd>
        <dt>Stelle</dt>
        <dd>{f.fundstelle}</dd>
        <dt>Region</dt>
        <dd>{regionName(f.region)}</dd>
        <dt>Stand</dt>
        <dd>{f.stand === 'offen' ? 'offen (noch nicht recherchiert)' : formatiereStand(f.stand)}</dd>
        <dt>URL</dt>
        <dd>
          {f.url ? (
            <a className="text-link" href={f.url} target="_blank" rel="noopener noreferrer">
              {f.url.replace(/^https?:\/\//, '')}
            </a>
          ) : (
            'keine öffentliche Adresse (Buch oder lokale Datei)'
          )}
        </dd>
        {q?.hinweis && (
          <>
            <dt>Hinweis</dt>
            <dd>{q.hinweis}</dd>
          </>
        )}
      </dl>
    </div>
  );
}

/**
 * Kopf einer Infokarte: Überschrift, rechts der Knopf „Quellen“. Er klappt unter dem Kopf die Quellen
 * aller Werte der Karte auf; einzelne Werte tragen keine eigene Quellenzeile mehr.
 */
export function KartenKopf({
  titel,
  id,
  werte,
  extra,
}: {
  titel: ReactNode;
  id?: string;
  werte: { f: FachwertT; titel?: string }[];
  extra?: ReactNode;
}) {
  const [offen, setOffen] = useState(false);
  const panel = useId();
  return (
    <>
      <div className="karte-kopf">
        <h3 id={id}>{titel}</h3>
        <span className="karte-kopf-rechts">
          {extra}
          {werte.length > 0 && (
            <button type="button" className="quellen-knopf" aria-expanded={offen} aria-controls={panel} onClick={() => setOffen((o) => !o)}>
              Quellen{werte.length > 1 ? ` (${werte.length})` : ''}
            </button>
          )}
        </span>
      </div>
      {offen && (
        <div id={panel} className="quellen-liste">
          {werte.map((w) => (
            <QuellenDetails key={w.f.id} f={w.f} titel={w.titel ?? `${w.f.region} · ${w.f.bezeichnung}`} />
          ))}
        </div>
      )}
    </>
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
    </div>
  );
}
