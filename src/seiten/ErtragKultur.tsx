import { useEffect, useMemo, useState } from 'react';
import { Hauptnav } from '../components/Hauptnav';
import {
  JAHRE_KULTUR, laenderVon, ladeModell, optimum, schaetzeKultur, wetterJahr, type KulturModellDatei,
} from '../ertrag-kulturen';
import type { ModellId } from '../ertrag-liste';
import { link } from '../route';
import { Runter, Zurueck } from '../symbole';

type WetterModus = 'unbekannt' | 'jahr' | 'eingabe';
interface Formular {
  land: string;
  kreis: string;
  erntejahr: string;
  modus: WetterModus;
  wetterjahr: string;
  werte: Record<string, string>;
}

const zahl = (s: string | undefined): number | null => {
  if (s == null || s.trim() === '') return null;
  const x = Number(s.replace(',', '.').replace('−', '-'));
  return Number.isFinite(x) ? x : null;
};
const dez = (x: number, d = 1) => x.toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−');
/** Nachkommastellen nach Größenordnung: Silomais und Rüben (Hunderte dt/ha) ohne, Getreide mit einer. */
const stellen = (x: number) => (Math.abs(x) >= 200 ? 0 : 1);

export function ErtragKulturSeite({ modellId, kulturId, kulturName }: { modellId: Exclude<ModellId, 'winterweizen'>; kulturId: string; kulturName: string }) {
  const [datei, setDatei] = useState<KulturModellDatei | null>(null);
  const [fehler, setFehler] = useState(false);
  useEffect(() => {
    let aktiv = true;
    ladeModell(modellId).then((d) => aktiv && setDatei(d), () => aktiv && setFehler(true));
    return () => {
      aktiv = false;
    };
  }, [modellId]);
  return (
    <>
      {datei ? (
        <Inhalt datei={datei} modellId={modellId} kulturId={kulturId} kulturName={kulturName} />
      ) : (
        <main className="inhalt">
          <p className="gedaempft">{fehler ? 'Das Ertragsmodell konnte nicht geladen werden.' : 'Lade Ertragsmodell …'}</p>
        </main>
      )}
      <Hauptnav aktiv="start" />
    </>
  );
}

function Inhalt({ datei, modellId, kulturId, kulturName }: { datei: KulturModellDatei; modellId: string; kulturId: string; kulturName: string }) {
  const M = datei.modell;
  const { liste: LAENDER, ohne } = useMemo(() => laenderVon(M), [M]);
  const schluessel = `ks-ertrag-${modellId}`;
  const standard = (): Formular => {
    const l = LAENDER.find((x) => x.code === '09') ?? LAENDER[0];
    return { land: l.code, kreis: l.kreise[0], erntejahr: '2027', modus: 'unbekannt', wetterjahr: '2025', werte: {} };
  };
  const [f, setF] = useState<Formular>(() => {
    try {
      const g = { ...standard(), ...JSON.parse(localStorage.getItem(schluessel) ?? '{}') } as Formular;
      return M.kreise[g.kreis] ? { ...g, land: M.kreise[g.kreis].land } : standard();
    } catch {
      return standard();
    }
  });
  useEffect(() => {
    try {
      localStorage.setItem(schluessel, JSON.stringify(f));
    } catch {
      /* ignorieren */
    }
  }, [f, schluessel]);
  const setze = <K extends keyof Formular>(k: K, v: Formular[K]) => setF((alt) => ({ ...alt, [k]: v }));

  const kreis = M.kreise[f.kreis];
  const land = LAENDER.find((l) => l.code === f.land) ?? LAENDER[0];
  const jahre = useMemo(() => Object.keys(kreis.j).filter((j) => kreis.j[j].every((x) => x != null)).sort().reverse(), [kreis]);
  const waehleLand = (code: string) => {
    const l = LAENDER.find((x) => x.code === code);
    if (l) setF((alt) => ({ ...alt, land: code, kreis: l.kreise.includes(alt.kreis) ? alt.kreis : l.kreise[0] }));
  };
  const jahr = Math.min(JAHRE_KULTUR.bis, Math.max(JAHRE_KULTUR.von, Math.round(zahl(f.erntejahr) ?? 2027)));
  const wetterjahr = jahre.includes(f.wetterjahr) ? f.wetterjahr : jahre[0];
  const r = useMemo(() => {
    const w =
      f.modus === 'jahr' ? wetterJahr(M, f.kreis, Number(wetterjahr))
      : f.modus === 'eingabe' ? Object.fromEntries(M.merkmale.map((m) => [m.id, zahl(f.werte[m.id])]))
      : {};
    return schaetzeKultur(M, f.kreis, jahr, w);
  }, [M, f, jahr, wetterjahr]);
  const e = datei.einheit;
  const d = stellen(r.mittel);

  return (
    <>
      <header className="kopf">
        <a className="zurueck" href={link.kultur(kulturId)}>
          <Zurueck /> {kulturName}
        </a>
        <div className="kopf-zeile">
          <h1 className="titel-gross" style={{ fontSize: 28 }}>Ertragsprognose</h1>
          {datei.status === 'ungeprüft' && (
            <span className="abzeichen abzeichen--ungeprueft" title="Modell noch nicht fachlich geprüft">Modell · ungeprüft</span>
          )}
        </div>
        <p className="gedaempft" style={{ margin: 0 }}>
          {datei.name} je Kreis: {datei.ertrag}. Gib an, was du weißt. Was leer bleibt, ersetzt das Modell durch den Normalwert des
          Kreises, und das Band wird breiter.
        </p>
      </header>
      <div className="ertrag-leiste" aria-live="polite">
        <span className="gedaempft">Erwartet</span>
        <strong>{dez(r.mittel, d)} {e}</strong>
        <span className="gedaempft">80 %: {dez(r.von, 0)}–{dez(r.bis, 0)}</span>
      </div>
      <main className="inhalt">
        <section className="karte">
          <div className="karte-kopf"><h3>Region und Jahr</h3></div>
          <div className="ertrag-felder">
            <label className="ertrag-feld ertrag-feld--breit">
              <span>Bundesland</span>
              <span className="wahl ertrag-wahl">
                <select id="ertrag-land" value={land.code} onChange={(ev) => waehleLand(ev.target.value)}>
                  {LAENDER.map((l) => <option key={l.code} value={l.code}>{l.name}</option>)}
                </select>
                <Runter groesse={14} />
              </span>
            </label>
            <label className="ertrag-feld ertrag-feld--breit">
              <span>Kreis ({land.kreise.length})</span>
              <span className="wahl ertrag-wahl">
                <select id="ertrag-kreis" value={f.kreis} onChange={(ev) => setze('kreis', ev.target.value)}>
                  {land.kreise.map((k) => <option key={k} value={k}>{M.kreise[k].name}</option>)}
                </select>
                <Runter groesse={14} />
              </span>
            </label>
            <label className="ertrag-feld">
              <span>Erntejahr</span>
              <input id="ertrag-jahr" inputMode="numeric" value={f.erntejahr} onChange={(ev) => setze('erntejahr', ev.target.value)} />
            </label>
          </div>
          <p className="gedaempft ertrag-hinweis">
            Prüffehler in {M.laender[kreis.land]} ±{dez(r.rmse, stellen(r.rmse))} {e}.
            {ohne.length > 0 && ` Ohne Kreisdaten: ${ohne.join(', ')}.`} Kreise mit weniger als 8 Ertragsjahren fehlen.
          </p>
        </section>

        <section className="karte">
          <div className="karte-kopf"><h3>Wetter</h3></div>
          <div className="ertrag-segment" role="radiogroup" aria-label="Wetterangaben">
            {([['unbekannt', 'Unbekannt'], ['jahr', 'Wie ein Vorjahr'], ['eingabe', 'Selbst eingeben']] as const).map(([m, t]) => (
              <button key={m} type="button" role="radio" aria-checked={f.modus === m} onClick={() => setze('modus', m)}>{t}</button>
            ))}
          </div>
          {f.modus === 'jahr' && (
            <label className="ertrag-feld">
              <span>Gemessenes Wetter im Kreis aus</span>
              <span className="wahl ertrag-wahl">
                <select id="ertrag-wetterjahr" value={wetterjahr} onChange={(ev) => setze('wetterjahr', ev.target.value)}>
                  {jahre.map((j) => <option key={j}>{j}</option>)}
                </select>
                <Runter groesse={14} />
              </span>
            </label>
          )}
          {f.modus === 'eingabe' && (
            <>
              <div className="ertrag-felder">
                {M.merkmale.map((m) => (
                  <label key={m.id} className="ertrag-feld">
                    <span>{m.eingabe}</span>
                    <input
                      inputMode="decimal"
                      placeholder={dez(kreis.m[m.id], m.einheit === '°C' ? 1 : 0)}
                      value={f.werte[m.id] ?? ''}
                      onChange={(ev) => setze('werte', { ...f.werte, [m.id]: ev.target.value })}
                    />
                  </label>
                ))}
              </div>
              <p className="gedaempft ertrag-hinweis">Jedes Feld ist freiwillig; der graue Wert ist der Normalwert des Kreises.</p>
            </>
          )}
        </section>

        <section className="karte ertrag-ergebnis">
          <div className="karte-kopf"><h3>{kreis.name}, Ernte {jahr}</h3></div>
          <div className="ertrag-zahl">{dez(r.mittel, d)}<small>{e}</small></div>
          <p style={{ margin: 0 }}>
            Mit 80 % Wahrscheinlichkeit zwischen <strong>{dez(r.von, 0)}</strong> und <strong>{dez(r.bis, 0)}</strong> {e} im
            Kreisdurchschnitt.
          </p>
          <Achse ertraege={kreis.e} mittel={r.mittel} von={r.von} bis={r.bis} />
          <h4 className="ertrag-unterkopf">Woher die Unsicherheit kommt</h4>
          <div className="ertrag-balken">
            {r.teile.map((t) => (
              <div key={t.name} className="ertrag-balken-zeile">
                <span>{t.name}</span>
                <span className="ertrag-spur"><i className={t.modell ? 'modell' : undefined} style={{ width: `${(100 * t.anteil).toFixed(1)}%` }} /></span>
                <span className="gedaempft">{Math.round(100 * t.anteil)} %</span>
              </div>
            ))}
          </div>
          <ul className="ertrag-liste">
            {r.bekannt.length > 0 && <li>Wetter bekannt: {r.bekannt.join(', ')}</li>}
            {r.unbekannt.length > 0 && <li className="offen">Normalwert statt Angabe: {r.unbekannt.join(', ')}</li>}
            <li className="offen">Boden, Sorte und Düngung: Kreisdurchschnitt (keine belegten Zu- und Abschläge)</li>
          </ul>
        </section>

        <section className="karte karte--offen">
          <div className="karte-kopf"><h3>So rechnet das Modell</h3><span className="abzeichen abzeichen--ungeprueft">Lernmodell</span></div>
          <p style={{ margin: 0 }}>
            Ein gemeinsames Modell für {Object.keys(M.kreise).length} Kreise in Deutschland, gelernt aus {M.kreisjahre} Kreisjahren
            (2005–2025, Kreise mit mindestens 8 Ertragsjahren). Jeder Kreis hat sein eigenes Ertragsniveau und einen eigenen Trend, der
            zum gemeinsamen Trend hin gezogen wird. Die Wetterwirkung gilt für alle Kreise.
          </p>
          <ul className="ertrag-liste ertrag-liste--fakten">
            <li>Trend: {dez(kreis.t, 2)} {e} je Jahr in diesem Kreis (Mitte aller Kreise {dez(M.trend, 2)})</li>
            {M.merkmale.map((m) => {
              const o = m.quadrat ? optimum(M, m.id) : null;
              return (
                <li key={m.id}>
                  {m.name}:{' '}
                  {o != null
                    ? `höchster Schätzwert bei etwa ${dez(o, 0)} ${m.einheit}, darunter und darüber weniger`
                    : `${M.beta[m.id] >= 0 ? '+' : '−'}${dez(Math.abs(M.beta[m.id]), 2)} ${e} je ${m.einheit === 'Tage' ? 'Tag' : m.einheit}`}
                </li>
              );
            })}
          </ul>
          <p style={{ margin: 0 }}>
            Getestet, indem jedes Jahr für alle Kreise weggelassen und vorhergesagt wurde: Fehler {dez(r.rmse, stellen(r.rmse))} {e} mit
            Wetter, {dez(M.rmseLandU[kreis.land] ?? M.rmseU, stellen(r.rmse))} {e} ohne Wetter (Kreise in {M.laender[kreis.land]};
            bundesweit {dez(M.rmseK, stellen(M.rmseK))} und {dez(M.rmseU, stellen(M.rmseK))} {e}).
          </p>
          <details className="ertrag-vergleich">
            <summary>Geprüfte Varianten</summary>
            <table>
              <thead><tr><th>Variante</th><th>Fehler¹</th><th>Prognose²</th></tr></thead>
              <tbody>
                {M.vergleich.map((v) => (
                  <tr key={v.variante}><td>{v.variante}</td><td>{dez(v.rmse, stellen(v.rmse))}</td><td>{dez(v.rmseVorwaerts, stellen(v.rmse))}</td></tr>
                ))}
              </tbody>
            </table>
            <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
              ¹ {e}, jedes Jahr weggelassen und vorhergesagt. ² {e}, 2019–2025 nur aus den Jahren davor vorhergesagt.
            </p>
          </details>
          <p style={{ margin: 0 }}>
            <strong>Annahmen</strong> (nicht aus den Daten geschätzt): {Object.values(datei.annahmen).join(' ')}
          </p>
          <p className="gedaempft" style={{ margin: 0, fontSize: 13 }}>
            Quellen: {datei.quellen.map((q) => `${q.herausgeber}, ${q.titel}`).join(' · ')}
          </p>
          <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
            {datei.art}. {datei.herkunft} Stand {datei.stand}, Status {datei.status}.
          </p>
        </section>
      </main>
    </>
  );
}

/** Kreiserträge als Punkte, Schätzung als Band; Teilstriche passend zur Größenordnung (5 bei Getreide, 50/100 bei Mais und Rüben). */
function Achse({ ertraege, mittel, von, bis }: { ertraege: Record<string, number>; mittel: number; von: number; bis: number }) {
  const werte = Object.entries(ertraege);
  const alle = [...werte.map(([, v]) => v), von, bis];
  const min = Math.min(...alle);
  const max = Math.max(...alle);
  const schritt = [5, 10, 20, 50, 100, 200].find((s) => (max - min) / s <= 8) ?? 500;
  const a = Math.floor(min / schritt) * schritt - schritt * 0.4;
  const b = Math.ceil(max / schritt) * schritt + schritt * 0.4;
  const x = (v: number) => 2 + ((v - a) / (b - a)) * 96;
  const striche: number[] = [];
  for (let t = Math.ceil(a / schritt) * schritt; t <= b; t += schritt) striche.push(t);
  return (
    <div className="ertrag-achse" role="img" aria-label={`Schätzung ${dez(mittel, stellen(mittel))} im Vergleich zu den Kreiserträgen 2005 bis 2025`}>
      <span className="gedaempft ertrag-achse-titel">Kreiserträge 2005–2025</span>
      <div className="ertrag-achse-flaeche">
        {striche.map((t) => <span key={t} className="strich" style={{ left: `${x(t)}%` }}><em>{t}</em></span>)}
        {werte.map(([j, v]) => <span key={j} className="punkt" style={{ left: `${x(v)}%` }} title={`${j}: ${dez(v, stellen(v))}`} />)}
        <span className="band" style={{ left: `${x(von)}%`, width: `${x(bis) - x(von)}%` }} />
        <span className="mitte" style={{ left: `${x(mittel)}%` }} />
      </div>
    </div>
  );
}
