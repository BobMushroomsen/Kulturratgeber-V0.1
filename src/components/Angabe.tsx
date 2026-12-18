import { sichtbar } from '../format';
import type { Angabe as AngabeT } from '../schema';
import type { RegionFilter } from '../zustand';
import { WertKachel } from './Fachwert';

/** Eine Frage mit einem oder mehreren Werten. Mehrere Werte stehen nebeneinander, jeweils mit Region. */
export function AngabeKarte({ angabe, region }: { angabe: AngabeT; region: RegionFilter }) {
  const werte = angabe.werte.filter((f) => sichtbar(f, region));
  const mehrere = angabe.werte.length > 1;
  const regionen = new Set(angabe.werte.map((f) => f.region));
  return (
    <section className="karte" aria-labelledby={`a-${angabe.id}`}>
      <div className="karte-kopf">
        <h3 id={`a-${angabe.id}`}>{angabe.thema}</h3>
        {mehrere && (
          <span className="marke gedaempft" style={{ fontSize: 10 }}>
            {regionen.size > 1 ? `${angabe.werte.length} Quellen · Regionen` : `${angabe.werte.length} Quellen`}
          </span>
        )}
      </div>
      {werte.length === 0 ? (
        <div className="keine-angabe">Für die gewählte Region liegt hier kein eigener Wert vor. Region „Alle“ zeigt alle Quellen.</div>
      ) : (
        <div className="werte">
          {werte.map((f) => (
            <WertKachel key={f.id} f={f} titel={mehrere ? `${f.region} · ${f.bezeichnung}` : f.bezeichnung} />
          ))}
        </div>
      )}
    </section>
  );
}
