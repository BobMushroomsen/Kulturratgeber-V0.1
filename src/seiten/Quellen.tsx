import { daten } from '../daten';
import { sammleFachwerte } from '../schema';
import { Hauptnav } from '../components/Hauptnav';

export function QuellenSeite() {
  const nutzung = new Map<string, number>();
  for (const k of daten.kulturen) for (const f of sammleFachwerte(k)) nutzung.set(f.quelle, (nutzung.get(f.quelle) ?? 0) + 1);
  return (
    <>
      <header className="kopf">
        <h1 className="titel-gross" style={{ fontSize: 28 }}>Quellen</h1>
        <p className="gedaempft" style={{ margin: 0, fontSize: 14 }}>
          Alle Quellen, auf die sich die Werte stützen. Bei jedem Wert stehen zusätzlich Fundstelle, Region und Stand.
        </p>
      </header>
      <main className="inhalt">
        {daten.quellen.map((q) => (
          <section key={q.id} className="karte" style={{ overflowWrap: 'anywhere' }}>
            <div className="karte-kopf">
              <h3 style={{ fontSize: 15 }}>{q.titel}</h3>
              <span className="chip">{nutzung.get(q.id) ?? 0} Werte</span>
            </div>
            <span className="gedaempft" style={{ fontSize: 13 }}>{q.herausgeber} · {q.art}</span>
            {q.hinweis && <p style={{ margin: 0, fontSize: 13 }}>{q.hinweis}</p>}
            {q.url ? (
              <a className="text-link" style={{ fontSize: 13 }} href={q.url} target="_blank" rel="noopener noreferrer">
                {q.url.replace(/^https?:\/\//, '')}
              </a>
            ) : (
              <span className="gedaempft" style={{ fontSize: 13 }}>Keine öffentliche Adresse (Buch oder lokale Datei)</span>
            )}
          </section>
        ))}
      </main>
      <Hauptnav aktiv="quellen" />
    </>
  );
}
