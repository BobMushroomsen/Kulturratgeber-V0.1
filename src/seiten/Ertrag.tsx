import { useMemo, useState } from 'react';
import { Hauptnav } from '../components/Hauptnav';
import { ThemaSchalter } from '../components/ThemaSchalter';
import {
  BEZEICHNUNG,
  ERTRAGSMODELL,
  KOEFFIZIENTEN,
  KREISE,
  kreis as kreisDaten,
  schaetze,
  wetterAusJahr,
  type Duengung,
  type Ergebnis,
  type Wetter,
} from '../ertrag';
import { link } from '../route';
import { Zurueck } from '../symbole';
import type { Thema } from '../zustand';

const F = (x: number, d = 1) =>
  x.toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−');
const zahl = (s: string): number | null => {
  const t = s.trim();
  if (t === '') return null;
  const x = Number(t.replace(',', '.'));
  return Number.isFinite(x) ? x : null;
};
/** Nächstes Erntejahr: ab August zählt das folgende Jahr. */
const naechstesErntejahr = (d = new Date()) => (d.getMonth() >= 7 ? d.getFullYear() + 1 : d.getFullYear());

type WetterArt = 'unbekannt' | 'jahr' | 'eigen';

function Achse({ r, ertraege }: { r: Ergebnis; ertraege: Record<string, number> }) {
  const B = 340;
  const H = 130;
  const pad = 12;
  const werte = [...Object.values(ertraege), r.lo, r.hi];
  const a = Math.floor(Math.min(...werte) / 5) * 5 - 2;
  const b = Math.ceil(Math.max(...werte) / 5) * 5 + 2;
  const x = (v: number) => pad + ((v - a) / (b - a)) * (B - 2 * pad);
  const ticks: number[] = [];
  for (let t = Math.ceil(a / 5) * 5; t <= b; t += 5) ticks.push(t);
  const liste = Object.entries(ertraege);
  const min = liste.reduce((p, c) => (c[1] < p[1] ? c : p));
  const max = liste.reduce((p, c) => (c[1] > p[1] ? c : p));
  return (
    <svg className="ertrag-achse" viewBox={`0 0 ${B} ${H}`} role="img" aria-label="Schätzung im Vergleich zu den Kreiserträgen der Vorjahre">
      {ticks.map((t) => (
        <g key={t}>
          <line x1={x(t)} x2={x(t)} y1={18} y2={104} stroke="var(--linie)" />
          <text x={x(t)} y={122} textAnchor="middle" fontSize={11} fill="var(--gedaempft)">{t}</text>
        </g>
      ))}
      <text x={pad} y={13} fontSize={11} fill="var(--gedaempft)">Kreiserträge der Vorjahre</text>
      {liste.map(([j, v]) => (
        <circle key={j} cx={x(v)} cy={38} r={4.5} fill="var(--gedaempft)" stroke="var(--flaeche)" strokeWidth={1.5}>
          <title>{j}: {F(v)} dt/ha</title>
        </circle>
      ))}
      <text x={x(min[1])} y={58} textAnchor="middle" fontSize={10} fill="var(--gedaempft)">{min[0]}</text>
      <text x={x(max[1])} y={58} textAnchor="middle" fontSize={10} fill="var(--gedaempft)">{max[0]}</text>
      <rect x={x(r.lo)} y={74} width={x(r.hi) - x(r.lo)} height={20} rx={4} fill="var(--akzent)" opacity={0.3} />
      <line x1={x(r.mu)} x2={x(r.mu)} y1={68} y2={100} stroke="var(--akzent)" strokeWidth={3} />
    </svg>
  );
}

export function ErtragSeite({ thema, umschalten }: { thema: Thema; umschalten: () => void }) {
  const [kreisName, setKreis] = useState('Werra-Meißner-Kreis');
  const [jahr, setJahr] = useState(String(naechstesErntejahr()));
  const [wetterArt, setWetterArt] = useState<WetterArt>('unbekannt');
  const [wetterJahr, setWetterJahr] = useState('2026');
  const [eigen, setEigen] = useState({ tmin: '', kahl: '', tmj: '' });
  const [ackerzahl, setAckerzahl] = useState('');
  const [vergleich, setVergleich] = useState<string | null>(null);
  const [sorte, setSorte] = useState('');
  const [duengArt, setDuengArt] = useState<'unbekannt' | 'bedarf' | 'rot' | 'eigen'>('unbekannt');
  const [nKg, setNKg] = useState('30');

  const k = kreisDaten(kreisName);
  const jahre = Object.keys(k.j).sort().reverse();
  const wjahr = jahre.includes(wetterJahr) ? wetterJahr : jahre[0];

  const wetter: Wetter =
    wetterArt === 'jahr'
      ? wetterAusJahr(kreisName, wjahr)
      : wetterArt === 'eigen'
        ? { Tmin_Winter: zahl(eigen.tmin), T_MaiJuni: zahl(eigen.tmj), Kahlfrost_Tage: zahl(eigen.kahl) }
        : { Tmin_Winter: null, T_MaiJuni: null, Kahlfrost_Tage: null };
  const duengung: Duengung = duengArt === 'eigen' ? { art: 'eigen', kgUnterBedarf: zahl(nKg) ?? 0 } : { art: duengArt };
  const r = useMemo(
    () =>
      schaetze({
        kreis: kreisName,
        jahr: zahl(jahr) ?? naechstesErntejahr(),
        wetter,
        ackerzahl: zahl(ackerzahl),
        vergleichswert: vergleich === null ? null : zahl(vergleich),
        sorte: zahl(sorte),
        duengung,
      }),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [kreisName, jahr, JSON.stringify(wetter), ackerzahl, vergleich, sorte, JSON.stringify(duengung)],
  );
  const az = zahl(ackerzahl);

  return (
    <>
      <header className="kopf">
        <div className="kopf-zeile">
          <a className="zurueck" href={link.kultur('winterweizen')}>
            <Zurueck /> Winterweizen
          </a>
          <span style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <span className="abzeichen abzeichen--ungeprueft" title="Modell nicht fachlich geprüft">Modell · ungeprüft</span>
            <ThemaSchalter thema={thema} umschalten={umschalten} />
          </span>
        </div>
        <div>
          <h1 style={{ fontSize: 26, letterSpacing: '-0.02em' }}>Ertragsschätzung</h1>
          <span className="gedaempft" style={{ fontSize: 13 }}>Winterweizen · 18 Landkreise in Hessen</span>
        </div>
      </header>

      <main className="inhalt">
        <p className="gedaempft" style={{ margin: 0, fontSize: 13 }}>
          Gib an, was du weißt. Was leer bleibt, rechnet das Modell mit dem Normalwert des Kreises, und das Band wird breiter. Eine
          Modellschätzung, keine Beratung und keine Fachquelle.
        </p>

        <section className="karte ertrag-ergebnis" aria-live="polite" aria-labelledby="ertrag-titel">
          <div className="karte-kopf">
            <h3 id="ertrag-titel">{az !== null ? `Erwarteter Ertrag deines Feldes, ${r.jahr}` : `Erwarteter Ertrag, ${kreisName} ${r.jahr}`}</h3>
          </div>
          <div className="ertrag-zahl">
            {F(r.mu)} <small>dt/ha</small>
          </div>
          <p style={{ margin: 0 }}>
            Mit 80 % Wahrscheinlichkeit zwischen <strong>{F(r.lo, 0)}</strong> und <strong>{F(r.hi, 0)}</strong> dt/ha
          </p>
          <Achse r={r} ertraege={k.e} />
          <h4 className="marke">Woher die Unsicherheit kommt</h4>
          <div className="ertrag-balken">
            {r.anteile.map((t) => (
              <div key={t.name} className="ertrag-balken-zeile">
                <span>{t.name}</span>
                <span className="ertrag-balken-spur">
                  <i className={t.modell ? 'modell' : undefined} style={{ width: `${(100 * t.anteil).toFixed(1)}%` }} />
                </span>
                <span>{Math.round(100 * t.anteil)} %</span>
              </div>
            ))}
          </div>
          <ul className="punkte">
            <li>{kreisName}, Trend bis {r.jahr}</li>
            {r.bekannt.length > 0 && (
              <li>
                Wetter bekannt: {r.bekannt.map((v) => BEZEICHNUNG[v]).join(', ')}
                {wetterArt === 'jahr' ? ` (wie ${wjahr})` : ''}
              </li>
            )}
            {r.unbekannt.length > 0 && <li className="gedaempft">Normalwert statt Angabe: {r.unbekannt.map((v) => BEZEICHNUNG[v]).join(', ')}</li>}
            {r.bodenZuschlag !== null ? (
              <li>
                Ackerzahl {az} gegenüber {F(r.vergleichswert)} im Kreis: {r.bodenZuschlag >= 0 ? '+' : '−'}
                {F(Math.abs(r.bodenZuschlag))} dt/ha
              </li>
            ) : (
              <li className="gedaempft">Boden: Kreisdurchschnitt</li>
            )}
            {zahl(sorte) !== null ? <li>Sorte mit {F(zahl(sorte)!)} % Relativertrag</li> : <li className="gedaempft">Sorte: Durchschnitt</li>}
            {duengArt === 'unbekannt' ? (
              <li className="gedaempft">Düngung: vermutlich nach Bedarf</li>
            ) : (
              <li>Düngung: {r.nKg ? `−${F(r.nAbschlag)} dt/ha für ${r.nKg} kg N unter Bedarf` : 'nach Bedarf'}</li>
            )}
          </ul>
        </section>

        <section className="karte ertrag-form">
          <div className="karte-kopf"><h3>Region und Jahr</h3></div>
          <div className="ertrag-reihe ertrag-reihe--kreis">
            <label>
              <span>Landkreis</span>
              <select value={kreisName} onChange={(e) => { setKreis(e.target.value); setVergleich(null); }}>
                {KREISE.map((n) => <option key={n}>{n}</option>)}
              </select>
            </label>
            <label>
              <span>Erntejahr</span>
              <input type="number" inputMode="numeric" min={2005} max={2028} value={jahr} onChange={(e) => setJahr(e.target.value)} />
            </label>
          </div>
        </section>

        <section className="karte ertrag-form">
          <div className="karte-kopf"><h3>Wetter</h3></div>
          <div className="ertrag-segment" role="radiogroup" aria-label="Wetterangaben">
            {(
              [
                ['unbekannt', 'Unbekannt'],
                ['jahr', 'Wie ein Vorjahr'],
                ['eigen', 'Selbst eingeben'],
              ] as const
            ).map(([w, t]) => (
              <label key={w} className={wetterArt === w ? 'aktiv' : undefined}>
                <input type="radio" name="wetterart" checked={wetterArt === w} onChange={() => setWetterArt(w)} />
                {t}
              </label>
            ))}
          </div>
          {wetterArt === 'jahr' && (
            <label>
              <span>Gemessenes Wetter aus</span>
              <select value={wjahr} onChange={(e) => setWetterJahr(e.target.value)}>
                {jahre.map((j) => <option key={j}>{j}</option>)}
              </select>
            </label>
          )}
          {wetterArt === 'eigen' && (
            <>
              <div className="ertrag-reihe">
                <label>
                  <span>Kältester Tag Dez–Feb, °C</span>
                  <input type="number" inputMode="decimal" step={0.1} value={eigen.tmin} onChange={(e) => setEigen({ ...eigen, tmin: e.target.value })} />
                </label>
                <label>
                  <span>Kahlfrost-Tage</span>
                  <input type="number" inputMode="numeric" min={0} value={eigen.kahl} onChange={(e) => setEigen({ ...eigen, kahl: e.target.value })} />
                </label>
                <label>
                  <span>Mitteltemperatur Mai–Juni, °C</span>
                  <input type="number" inputMode="decimal" step={0.1} value={eigen.tmj} onChange={(e) => setEigen({ ...eigen, tmj: e.target.value })} />
                </label>
              </div>
              <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
                Jedes Feld ist optional. Kahlfrost-Tage: Tage mit Tiefstwert ≤ −10 °C ohne Schneedecke. Im Dezember kennst du meist schon
                einen Teil des Winters, aber den Frühsommer noch nicht.
              </p>
            </>
          )}
        </section>

        <section className="karte ertrag-form">
          <div className="karte-kopf"><h3>Boden, Sorte, Düngung</h3></div>
          <div className="ertrag-reihe">
            <label>
              <span>Ackerzahl deines Feldes</span>
              <input type="number" inputMode="numeric" min={7} max={100} placeholder="leer = Kreis" value={ackerzahl} onChange={(e) => setAckerzahl(e.target.value)} />
            </label>
            <label>
              <span>Vergleichswert im Kreis</span>
              <input type="number" inputMode="decimal" step={0.1} value={vergleich ?? String(k.emz)} onChange={(e) => setVergleich(e.target.value)} />
            </label>
          </div>
          <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
            Voreingestellt sind die mittleren Bodenpunkte verkaufter Flächen im Kreis (HSL, 2015–2019). Darin steckt auch Grünland; für reine
            Ackerflächen liegt der Wert meist höher.
          </p>
          <label>
            <span>Relativer Kornertrag der Sorte in % (Landessortenversuch, 100 = Mittel der Vergleichssorten)</span>
            <input type="number" inputMode="decimal" min={80} max={120} step={0.5} placeholder="leer = unbekannt" value={sorte} onChange={(e) => setSorte(e.target.value)} />
          </label>
          <div className="ertrag-reihe">
            <label>
              <span>Stickstoffdüngung</span>
              <select value={duengArt} onChange={(e) => setDuengArt(e.target.value as typeof duengArt)}>
                <option value="unbekannt">Unbekannt</option>
                <option value="bedarf">Nach Düngebedarf (DüV)</option>
                <option value="rot">Rotes Gebiet, 20 % unter Bedarf</option>
                <option value="eigen">Eigene Angabe</option>
              </select>
            </label>
            {duengArt === 'eigen' && (
              <label>
                <span>kg N/ha unter Bedarf</span>
                <input type="number" inputMode="numeric" min={0} max={120} step={5} value={nKg} onChange={(e) => setNKg(e.target.value)} />
              </label>
            )}
          </div>
        </section>

        <details className="karte ertrag-modell">
          <summary><strong>So rechnet das Modell · Quellen</strong></summary>
          <p>
            Ein gemeinsames Modell für 18 hessische Landkreise, gelernt aus 347 Kreisjahren (2005–2025, ohne 2009). Jeder Kreis hat sein
            eigenes Ertragsniveau; die Wetterwirkung wird aus allen Kreisen gemeinsam geschätzt:
          </p>
          <ul className="punkte">
            <li>Trend: {F(KOEFFIZIENTEN.trend, 2)} dt/ha je Jahr</li>
            <li>Kältester Wintertag: +{F(KOEFFIZIENTEN.beta.Tmin_Winter, 2)} dt/ha je °C milder</li>
            <li>Kahlfrost-Tag: {F(KOEFFIZIENTEN.beta.Kahlfrost_Tage, 2)} dt/ha je Tag</li>
            <li>Mai–Juni: {F(KOEFFIZIENTEN.beta.T_MaiJuni, 2)} dt/ha je °C wärmer</li>
          </ul>
          <p>
            Getestet, indem jedes Jahr für alle Kreise weggelassen und vorhergesagt wurde: Fehler {F(KOEFFIZIENTEN.rmseK)} dt/ha mit Wetter,{' '}
            {F(KOEFFIZIENTEN.rmseU)} dt/ha ohne Wetter.
          </p>
          <h4 className="marke">Annahmen</h4>
          <ul className="punkte">
            <li>Boden: +{F(KOEFFIZIENTEN.emzS, 2)} dt/ha je Bodenpunkt, geschätzt aus den Unterschieden zwischen den Kreisen; für ein einzelnes Feld eine Näherung. Dazu eine angenommene Streuung zwischen Feldern von ±4 dt/ha.</li>
            <li>Sorte: wirkt als Prozentfaktor. Unbekannt heißt: angenommene Streuung von ±4 % zwischen den Sorten.</li>
            <li>Düngung: −2,5 dt/ha je 30 kg N/ha unter Bedarf (LfL Bayern, Versuchsserie 103, 2016–2020). „Rotes Gebiet“ wird mit 40 kg N/ha gerechnet.</li>
            <li>Das Modell kennt weder Trockenheit noch Hitze direkt; in den Kreisdaten ließ sich damit keine bessere Vorhersage erreichen.</li>
          </ul>
          <h4 className="marke">Quellen der Modelldaten</h4>
          <ul className="punkte">
            {ERTRAGSMODELL.quellen.map((q) => (
              <li key={q.titel}>
                {q.herausgeber}: {q.titel}
                <span className="punkt-meta">{q.wofuer}</span>
              </li>
            ))}
          </ul>
          <p className="gedaempft" style={{ fontSize: 12 }}>
            {ERTRAGSMODELL.herkunft} Stand {ERTRAGSMODELL.stand}, Status {ERTRAGSMODELL.status}. Ein Lernmodell, keine Beratung. Für einzelne
            Felder sind eigene Ernteaufzeichnungen der beste Abgleich.
          </p>
        </details>
      </main>
      <Hauptnav aktiv="start" />
    </>
  );
}
