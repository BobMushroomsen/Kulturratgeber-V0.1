import { useEffect, useMemo, useState } from 'react';
import { Hauptnav } from '../components/Hauptnav';
import { link } from '../route';
import {
  ANNAHMEN, EMZ_S, JAHRE, KREISE, LAENDER, LAENDER_OHNE_DATEN, MODELL_DEUTSCHLAND, MODELL_INFO, MODELL_INFO_DEUTSCHLAND,
  regenOptimum, schaetze, wetterAusJahr, type Duengung, type Eingabe,
} from '../ertrag';
import { Runter, Zurueck } from '../symbole';

type WetterModus = 'unbekannt' | 'jahr' | 'eingabe';
interface Formular {
  land: string;
  /** amtlicher Kreisschlüssel */
  kreis: string;
  erntejahr: string;
  modus: WetterModus;
  wetterjahr: string;
  tmin: string;
  kahl: string;
  tmj: string;
  regen: string;
  ackerzahl: string;
  vergleich: string;
  sorte: string;
  duengung: 'unbekannt' | 'bedarf' | 'rot' | 'kg';
  kg: string;
}

const SCHLUESSEL = 'ks-ertrag-2';
const STANDARD: Formular = {
  land: '06',
  kreis: '06636',
  erntejahr: '2027',
  modus: 'unbekannt',
  wetterjahr: '2026',
  tmin: '',
  kahl: '',
  tmj: '',
  regen: '',
  ackerzahl: '',
  vergleich: '',
  sorte: '',
  duengung: 'unbekannt',
  kg: '30',
};

function lade(): Formular {
  try {
    const f = { ...STANDARD, ...JSON.parse(localStorage.getItem(SCHLUESSEL) ?? '{}') } as Formular;
    return KREISE[f.kreis] ? { ...f, land: KREISE[f.kreis].land } : STANDARD;
  } catch {
    return STANDARD;
  }
}

const zahl = (s: string): number | null => {
  if (s.trim() === '') return null;
  const x = Number(s.replace(',', '.').replace('−', '-'));
  return Number.isFinite(x) ? x : null;
};
const dez = (x: number, d = 1) => x.toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d }).replace('-', '−');

/** Mit kulturId (Aufruf über die Kultur) gibt es einen Zurück-Link zur Auswahl Steckbrief / Ertragsprognose. */
export function ErtragSeite({ kulturId, kulturName }: { kulturId?: string; kulturName?: string } = {}) {
  const [f, setF] = useState<Formular>(lade);
  const setze = <K extends keyof Formular>(k: K, v: Formular[K]) => setF((alt) => ({ ...alt, [k]: v }));
  useEffect(() => {
    try {
      localStorage.setItem(SCHLUESSEL, JSON.stringify(f));
    } catch {
      /* ignorieren */
    }
  }, [f]);

  const eintrag = KREISE[f.kreis];
  const kreis = eintrag.daten;
  const hessen = eintrag.quelle === 'hessen';
  const land = LAENDER.find((l) => l.code === f.land) ?? LAENDER[0];
  const jahre = useMemo(() => Object.keys(kreis.j).filter((j) => !kreis.j[j].every((x) => x == null)).sort().reverse(), [kreis]);
  const vergleich = zahl(f.vergleich) ?? kreis.emz;
  const waehleLand = (code: string) => {
    const l = LAENDER.find((x) => x.code === code);
    if (!l) return;
    setF((alt) => ({ ...alt, land: code, kreis: l.kreise.includes(alt.kreis) ? alt.kreis : l.kreise[0], vergleich: '' }));
  };
  const info = hessen ? MODELL_INFO : MODELL_INFO_DEUTSCHLAND;

  const ergebnis = useMemo(() => {
    let wetter: Eingabe['wetter'] = { Tmin_Winter: null, T_MaiJuni: null, Kahlfrost_Tage: null };
    if (f.modus === 'jahr') wetter = wetterAusJahr(f.kreis, Number(f.wetterjahr));
    if (f.modus === 'eingabe') wetter = { Tmin_Winter: zahl(f.tmin), T_MaiJuni: zahl(f.tmj), Kahlfrost_Tage: zahl(f.kahl), Regen_AprJun: zahl(f.regen) };
    const duengung: Duengung = f.duengung === 'kg' ? { art: 'kg', kgUnterBedarf: zahl(f.kg) ?? 0 } : { art: f.duengung };
    const jahr = Math.min(JAHRE.bis, Math.max(JAHRE.von, Math.round(zahl(f.erntejahr) ?? 2027)));
    return {
      jahr,
      r: schaetze({ kreis: f.kreis, erntejahr: jahr, wetter, ackerzahl: zahl(f.ackerzahl), ackerzahlKreis: vergleich, sorteProzent: zahl(f.sorte), duengung }),
    };
  }, [f, vergleich]);
  const { r, jahr } = ergebnis;

  return (
    <>
      <header className="kopf">
        {kulturId && (
          <a className="zurueck" href={link.kultur(kulturId)}>
            <Zurueck /> {kulturName ?? 'Auswahl'}
          </a>
        )}
        <div className="kopf-zeile">
          <h1 className="titel-gross" style={{ fontSize: 28 }}>{kulturId ? 'Ertragsprognose' : 'Ertrag'}</h1>
          {info.status === 'ungeprüft' && (
            <span className="abzeichen abzeichen--ungeprueft" title="Modell noch nicht fachlich geprüft">Modell · ungeprüft</span>
          )}
        </div>
        <p className="gedaempft" style={{ margin: 0 }}>
          Winterweizen je Kreis. Gib an, was du weißt. Was leer bleibt, ersetzt das Modell durch den Normalwert des Kreises, und das
          Band wird breiter.
        </p>
      </header>
      <div className="ertrag-leiste" aria-live="polite">
        <span className="gedaempft">Erwartet</span>
        <strong>{dez(r.mittel)} dt/ha</strong>
        <span className="gedaempft">80 %: {dez(r.von, 0)}–{dez(r.bis, 0)}</span>
      </div>
      <main className="inhalt">
        <section className="karte">
          <div className="karte-kopf"><h3>Region und Jahr</h3></div>
          <div className="ertrag-felder">
            <label className="ertrag-feld ertrag-feld--breit">
              <span>Bundesland</span>
              <span className="wahl ertrag-wahl">
                <select id="ertrag-land" value={land.code} onChange={(e) => waehleLand(e.target.value)}>
                  {LAENDER.map((l) => <option key={l.code} value={l.code}>{l.name}</option>)}
                </select>
                <Runter groesse={14} />
              </span>
            </label>
            <label className="ertrag-feld ertrag-feld--breit">
              <span>Kreis ({land.kreise.length})</span>
              <span className="wahl ertrag-wahl">
                <select id="ertrag-kreis" value={f.kreis} onChange={(e) => setF((alt) => ({ ...alt, kreis: e.target.value, vergleich: '' }))}>
                  {land.kreise.map((k) => <option key={k} value={k}>{KREISE[k].name}</option>)}
                </select>
                <Runter groesse={14} />
              </span>
            </label>
            <label className="ertrag-feld">
              <span>Erntejahr</span>
              <input id="ertrag-jahr" inputMode="numeric" value={f.erntejahr} onChange={(e) => setze('erntejahr', e.target.value)} />
            </label>
          </div>
          <p className="gedaempft ertrag-hinweis">
            {hessen
              ? 'Hessisches Modell (18 Landkreise, eigene Auswertung).'
              : `Bundesweites Modell, Prüffehler in ${eintrag.landName} ±${dez(eintrag.rmse)} dt/ha.`}{' '}
            Ohne Kreisdaten: {LAENDER_OHNE_DATEN.join(', ')} und einzelne Kreise, meist kreisfreie Städte.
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
                <select id="ertrag-wetterjahr" value={f.wetterjahr} onChange={(e) => setze('wetterjahr', e.target.value)}>
                  {jahre.map((j) => <option key={j}>{j}</option>)}
                </select>
                <Runter groesse={14} />
              </span>
            </label>
          )}
          {f.modus === 'eingabe' && (
            <>
              <div className="ertrag-felder">
                <label className="ertrag-feld"><span>Kältester Tag Dez–Feb, °C</span>
                  <input inputMode="decimal" placeholder={dez(kreis.m.Tmin_Winter)} value={f.tmin} onChange={(e) => setze('tmin', e.target.value)} /></label>
                <label className="ertrag-feld"><span>Kahlfrost-Tage</span>
                  <input inputMode="numeric" placeholder={dez(kreis.m.Kahlfrost_Tage)} value={f.kahl} onChange={(e) => setze('kahl', e.target.value)} /></label>
                <label className="ertrag-feld"><span>Mittel Mai–Juni, °C</span>
                  <input inputMode="decimal" placeholder={dez(kreis.m.T_MaiJuni)} value={f.tmj} onChange={(e) => setze('tmj', e.target.value)} /></label>
                {kreis.m.Regen_AprJun != null && eintrag.modell.beta.Regen_AprJun != null && (
                  <label className="ertrag-feld"><span>Regen April–Juni, mm</span>
                    <input inputMode="numeric" placeholder={dez(kreis.m.Regen_AprJun, 0)} value={f.regen} onChange={(e) => setze('regen', e.target.value)} /></label>
                )}
              </div>
              <p className="gedaempft ertrag-hinweis">
                Jedes Feld ist freiwillig; der graue Wert ist der Normalwert des Kreises. Kahlfrost-Tage sind Tage mit Tiefstwert ≤ −10 °C
                ohne Schneedecke.
              </p>
            </>
          )}
        </section>

        <section className="karte">
          <div className="karte-kopf"><h3>Boden, Sorte, Düngung</h3><span className="gedaempft" style={{ fontSize: 12 }}>freiwillig</span></div>
          <div className="ertrag-felder">
            <label className="ertrag-feld"><span>Ackerzahl deines Feldes</span>
              <input inputMode="numeric" placeholder="unbekannt" value={f.ackerzahl} onChange={(e) => setze('ackerzahl', e.target.value)} /></label>
            <label className="ertrag-feld"><span>Vergleichswert im Kreis</span>
              <input inputMode="decimal" placeholder={kreis.emz != null ? dez(kreis.emz) : 'unbekannt'} value={f.vergleich} onChange={(e) => setze('vergleich', e.target.value)} /></label>
          </div>
          <p className="gedaempft ertrag-hinweis">
            {kreis.emz != null
              ? 'Voreingestellt sind die mittleren Bodenpunkte verkaufter Flächen im Kreis (HSL, 2015–2019). Darin steckt auch Grünland; für Ackerflächen liegt der Wert meist höher. Kennst du die mittlere Ackerzahl im Kreis, trag sie ein.'
              : 'Für diesen Kreis liegt kein Vergleichswert vor. Die Ackerzahl deines Feldes wirkt nur, wenn du auch die mittlere Ackerzahl im Kreis einträgst.'}
          </p>
          <div className="ertrag-felder">
            <label className="ertrag-feld"><span>Sorte: Relativertrag in %</span>
              <input inputMode="decimal" placeholder="unbekannt" value={f.sorte} onChange={(e) => setze('sorte', e.target.value)} /></label>
            <label className="ertrag-feld"><span>Stickstoffdüngung</span>
              <span className="wahl ertrag-wahl">
                <select id="ertrag-duengung" value={f.duengung} onChange={(e) => setze('duengung', e.target.value as Formular['duengung'])}>
                  <option value="unbekannt">Unbekannt</option>
                  <option value="bedarf">Nach Düngebedarf</option>
                  <option value="rot">Rotes Gebiet (−20 %)</option>
                  <option value="kg">kg N unter Bedarf</option>
                </select>
                <Runter groesse={14} />
              </span>
            </label>
            {f.duengung === 'kg' && (
              <label className="ertrag-feld"><span>kg N/ha unter Bedarf</span>
                <input inputMode="numeric" value={f.kg} onChange={(e) => setze('kg', e.target.value)} /></label>
            )}
          </div>
          <p className="gedaempft ertrag-hinweis">Relativertrag aus dem Landessortenversuch: 100 = Mittel der Vergleichssorten.</p>
        </section>

        <section className="karte ertrag-ergebnis">
          <div className="karte-kopf"><h3>{r.bodenZuschlag != null ? `Dein Feld, Ernte ${jahr}` : `${eintrag.name}, Ernte ${jahr}`}</h3></div>
          <div className="ertrag-zahl">{dez(r.mittel)}<small>dt/ha</small></div>
          <p style={{ margin: 0 }}>Mit 80 % Wahrscheinlichkeit zwischen <strong>{dez(r.von, 0)}</strong> und <strong>{dez(r.bis, 0)}</strong> dt/ha.</p>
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
            {r.bodenZuschlag != null ? (
              <li>Boden: {r.bodenZuschlag >= 0 ? '+' : '−'}{dez(Math.abs(r.bodenZuschlag))} dt/ha gegenüber dem Kreis</li>
            ) : (
              <li className="offen">Boden: Kreisdurchschnitt</li>
            )}
            {zahl(f.sorte) != null ? <li>Sorte mit {dez(zahl(f.sorte)!)} % Relativertrag</li> : <li className="offen">Sorte: Durchschnitt</li>}
            {f.duengung === 'unbekannt' ? (
              <li className="offen">Düngung: vermutlich nach Bedarf</li>
            ) : (
              <li>Düngung: {r.duengAbzug > 0 ? `−${dez(r.duengAbzug)} dt/ha` : 'nach Bedarf'}</li>
            )}
          </ul>
        </section>

        <section className="karte karte--offen">
          <div className="karte-kopf"><h3>So rechnet das Modell</h3><span className="abzeichen abzeichen--ungeprueft">Lernmodell</span></div>
          {hessen ? (
            <p style={{ margin: 0 }}>
              Ein gemeinsames Modell für 18 hessische Landkreise, gelernt aus 347 Kreisjahren (2005–2025, ohne 2009). Jeder Kreis hat
              sein eigenes Ertragsniveau, die Wetterwirkung wird aus allen Kreisen zusammen geschätzt.
            </p>
          ) : (
            <p style={{ margin: 0 }}>
              Ein gemeinsames Modell für {Object.keys(MODELL_DEUTSCHLAND.kreise).length} Kreise in Deutschland, gelernt aus{' '}
              {MODELL_DEUTSCHLAND.kreisjahre} Kreisjahren (2005–2025, Kreise mit mindestens 8 Ertragsjahren). Jeder Kreis hat sein
              eigenes Ertragsniveau und einen eigenen Trend, der zum gemeinsamen Trend hin gezogen wird. Die Wetterwirkung gilt für
              alle Kreise; Regen April–Juni wirkt mit einem Optimum.
            </p>
          )}
          <ul className="ertrag-liste ertrag-liste--fakten">
            <li>Trend: {dez(kreis.t ?? eintrag.modell.trend, 2)} dt/ha je Jahr{kreis.t != null ? ` in diesem Kreis (Mitte aller Kreise ${dez(eintrag.modell.trend, 2)})` : ''}</li>
            <li>Kältester Wintertag: +{dez(eintrag.modell.beta.Tmin_Winter, 2)} dt/ha je °C milder</li>
            <li>Kahlfrost: {dez(eintrag.modell.beta.Kahlfrost_Tage, 2)} dt/ha je Tag</li>
            <li>Mai–Juni: {dez(eintrag.modell.beta.T_MaiJuni, 2)} dt/ha je °C wärmer</li>
            {regenOptimum(eintrag.modell) != null && (
              <li>Regen April–Juni: höchster Schätzwert bei etwa {dez(regenOptimum(eintrag.modell)!, 0)} mm, darunter und darüber weniger</li>
            )}
          </ul>
          <p style={{ margin: 0 }}>
            Getestet, indem jedes Jahr für alle Kreise weggelassen und vorhergesagt wurde: Fehler {dez(eintrag.rmse)} dt/ha mit Wetter,{' '}
            {dez(eintrag.rmseOhneWetter)} dt/ha ohne Wetter{hessen ? '' : ` (Kreise in ${eintrag.landName}; bundesweit ${dez(MODELL_DEUTSCHLAND.rmseK)} und ${dez(MODELL_DEUTSCHLAND.rmseU)} dt/ha)`}.
            {hessen && ' Trockenheit und Hitze verbesserten die Vorhersage auf Kreisebene nicht und fehlen deshalb.'}
          </p>
          {!hessen && MODELL_DEUTSCHLAND.vergleich && (
            <details className="ertrag-vergleich">
              <summary>Geprüfte Varianten, auch DWD-Bodenfeuchte</summary>
              <table>
                <thead><tr><th>Variante</th><th>Fehler¹</th><th>Prognose²</th></tr></thead>
                <tbody>
                  {MODELL_DEUTSCHLAND.vergleich.map((v) => (
                    <tr key={v.variante}><td>{v.variante}</td><td>{dez(v.rmse, 2)}</td><td>{v.rmseVorwaerts != null ? dez(v.rmseVorwaerts, 2) : '–'}</td></tr>
                  ))}
                </tbody>
              </table>
              <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
                ¹ dt/ha, jedes Jahr weggelassen und vorhergesagt. ² dt/ha, 2019–2025 nur aus den Jahren davor vorhergesagt. Die
                Bodenfeuchte des DWD (Modell AMBAV, unter Wintergetreide, 0–60 cm) senkt den Fehler in keiner Form und geht deshalb nicht
                in die Schätzung ein.
              </p>
            </details>
          )}
          <p style={{ margin: 0 }}>
            <strong>Annahmen</strong> (nicht aus den Daten geschätzt): Felder gleicher Ackerzahl streuen um ±{ANNAHMEN.feldSd} dt/ha, die
            Ackerzahl im Kreis um ±{ANNAHMEN.ackerzahlSd} Punkte, Sorten um ±{ANNAHMEN.sorteSdUnbekannt * 100} %. Boden: +{dez(EMZ_S, 2)} dt/ha
            je Bodenpunkt, geschätzt aus den Unterschieden zwischen den hessischen Kreisen{hessen ? '' : ' und hier übertragen'}.
            {!hessen && ' Kreiswetter: Mittel der DWD-Stationen bis 30 km um den Kreismittelpunkt, Höhenunterschiede nicht ausgeglichen.'}
          </p>
          <p className="gedaempft" style={{ margin: 0, fontSize: 13 }}>
            Quellen:{' '}
            {hessen
              ? 'Hessisches Statistisches Landesamt, Winterweizenertrag 2010–2025 nach Verwaltungsbezirken (2026), Statistische Berichte C II 1 (2006–2009), Kaufwerte landwirtschaftlicher Grundstücke 2015–2019 · Deutscher Wetterdienst, Climate Data Center, Tageswerte von 29 Stationen (CC BY 4.0)'
              : info.quellen.slice(0, 3).map((q) => `${q.herausgeber}, ${q.titel}`).join(' · ')}{' '}
            · LfL Bayern, Versuchsserie 103 zur N-Düngung (2021): −2,5 dt/ha je 30 kg N/ha unter Bedarf.
          </p>
          <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
            {info.art}. {info.herkunft} Stand {info.stand}, Status {info.status}.
          </p>
        </section>
      </main>
      <Hauptnav aktiv={kulturId ? "start" : "ertrag"} />
    </>
  );
}

function Achse({ ertraege, mittel, von, bis }: { ertraege: Record<string, number>; mittel: number; von: number; bis: number }) {
  const werte = Object.entries(ertraege);
  const alle = [...werte.map(([, v]) => v), von, bis];
  const a = Math.floor(Math.min(...alle) / 5) * 5 - 2;
  const b = Math.ceil(Math.max(...alle) / 5) * 5 + 2;
  const x = (v: number) => 2 + ((v - a) / (b - a)) * 96;
  const striche: number[] = [];
  for (let t = Math.ceil(a / 5) * 5; t <= b; t += 5) striche.push(t);
  return (
    <div className="ertrag-achse" role="img" aria-label={`Schätzung ${dez(mittel)} dt/ha im Vergleich zu den Kreiserträgen 2005 bis 2025`}>
      <span className="gedaempft ertrag-achse-titel">Kreiserträge 2005–2025</span>
      <div className="ertrag-achse-flaeche">
        {striche.map((t) => <span key={t} className="strich" style={{ left: `${x(t)}%` }}><em>{t}</em></span>)}
        {werte.map(([j, v]) => <span key={j} className="punkt" style={{ left: `${x(v)}%` }} title={`${j}: ${dez(v)} dt/ha`} />)}
        <span className="band" style={{ left: `${x(von)}%`, width: `${x(bis) - x(von)}%` }} />
        <span className="mitte" style={{ left: `${x(mittel)}%` }} />
      </div>
    </div>
  );
}
