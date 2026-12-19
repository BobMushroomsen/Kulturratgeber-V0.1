import { useMemo, useState } from 'react';
import { daten as appDaten } from '../daten';
import { formatiereWert, regionName } from '../format';
import { link } from '../route';
import { tagVon, zustandAm } from '../jahreslauf';
import type { Fachwert } from '../schema';
import {
  bezugswerte,
  entfernungKm,
  grad,
  naechsteStation,
  PHAENO_KULTUREN,
  tagKurz,
  tiefster,
  wochentag,
  type StationDaten,
  type WetterIndex,
  type useWetter,
} from '../wetter';

type W = ReturnType<typeof useWetter>;

/** Steht die Kultur heute üblicherweise auf dem Feld (nach den DWD-Zeiträumen)? Ohne Ernte-Zeitraum: unbekannt. */
function feldstatus(kulturId: string): 'feld' | 'frei' | 'unbekannt' {
  const k = appDaten.kulturen.find((x) => x.id === kulturId);
  if (!k || !('abschnitte' in k)) return 'unbekannt';
  const z = zustandAm(k, tagVon(new Date()));
  if (z.art === 'nichtAufDemFeld') return 'frei';
  if (z.art === 'aufDemFeld' && !z.offenesEnde) return 'feld';
  return 'unbekannt';
}
const FELDHINWEIS = {
  frei: 'Die Kultur steht um diese Zeit üblicherweise nicht auf dem Feld.',
  unbekannt: 'Ob die Kultur um diese Zeit noch auf dem Feld steht: Keine Angabe (kein DWD-Zeitraum).',
  feld: '',
};

/** Auswahl der Wetterstation: Liste nach Bundesland oder nächste Station zum eigenen Standort (Berechnung nur im Gerät). */
export function StationWahl({ w }: { w: W }) {
  const [meldung, setMeldung] = useState<string | null>(null);
  const gruppen = useMemo(() => {
    const m = new Map<string, WetterIndex['stationen']>();
    for (const s of w.index?.stationen ?? []) m.set(s.land, [...(m.get(s.land) ?? []), s]);
    return [...m.entries()].sort((a, b) => a[0].localeCompare(b[0], 'de'));
  }, [w.index]);
  if (!w.index) return null;
  const standort = () => {
    if (!navigator.geolocation) return setMeldung('Dieses Gerät kann den Standort nicht bestimmen.');
    setMeldung('Standort wird bestimmt …');
    navigator.geolocation.getCurrentPosition(
      (p) => {
        const s = naechsteStation(w.index!.stationen, p.coords.latitude, p.coords.longitude);
        if (s) {
          w.setStationId(s.id);
          setMeldung(`Nächste Station: ${s.name}, etwa ${Math.round(entfernungKm(p.coords.latitude, p.coords.longitude, s.lat, s.lon))} km entfernt.`);
        }
      },
      () => setMeldung('Standort nicht freigegeben. Bitte die Station aus der Liste wählen.'),
      { maximumAge: 600000, timeout: 15000 },
    );
  };
  return (
    <div className="station-wahl">
      <label className="marke" htmlFor="station">Wetterstation</label>
      <select id="station" className="auswahl" value={w.stationId ?? ''} onChange={(e) => w.setStationId(e.target.value || null)}>
        <option value="">Station wählen …</option>
        {gruppen.map(([land, liste]) => (
          <optgroup key={land} label={land}>
            {liste.map((s) => (
              <option key={s.id} value={s.id}>{s.name}{s.boden ? '' : ' (ohne Bodentemp.)'}</option>
            ))}
          </optgroup>
        ))}
      </select>
      <button type="button" className="knopf-zweit" onClick={standort}>Nächste Station zu meinem Standort</button>
      <span className="gedaempft" style={{ fontSize: 12 }}>
        {meldung ?? 'Der Standort wird nur auf diesem Gerät verwendet, um die nächste Station zu finden, und nicht übertragen.'}
      </span>
    </div>
  );
}

export function DwdQuelle({ index }: { index: WetterIndex | null }) {
  const zeit = index ? new Date(index.abgerufen).toLocaleString('de-DE', { day: 'numeric', month: 'numeric', hour: '2-digit', minute: '2-digit' }) : '';
  return (
    <p className="gedaempft" style={{ margin: 0, fontSize: 11 }}>
      Quelle: Deutscher Wetterdienst, Open Data (opendata.dwd.de): Tageswerte Klima und Erdbodentemperatur, Vorhersage MOSMIX,
      phänologische Sofortmelder. Abgerufen {zeit}. Messwerte, nicht vom Nutzer geprüft.
    </p>
  );
}

function Grenze({ f }: { f: Fachwert }) {
  return (
    <>
      {formatiereWert(f.wert)}
      {f.einheit ? ` ${f.einheit}` : ''} ({f.bezeichnung}, {regionName(f.region)})
    </>
  );
}

/** Frost: tiefste beobachtete und vorhergesagte Nachttemperatur im Vergleich zu den Werten im Steckbrief. */
function Frost({ kulturId, d }: { kulturId: string; d: StationDaten }) {
  const werte = bezugswerte(kulturId, 'frost');
  const beob = tiefster(d.tage.slice(-7), (t) => t.tn);
  const vorh = d.vorhersage ? tiefster(d.vorhersage.naechte, (n) => n.tn) : null;
  const schnee = d.tage.slice(-3).some((t) => (t.sh ?? 0) > 0);
  const feld = feldstatus(kulturId);
  const frei = feld !== 'feld';
  return (
    <>
      <h4 className="marke">Frost</h4>
      {frei && <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>{FELDHINWEIS[feld]}</p>}
      <ul className="punkte">
        <li className="wpunkt">
          Tiefste Lufttemperatur (2 m) der letzten 7 Tage: <strong>{beob ? `${grad(beob.v)} am ${tagKurz(beob.d)}` : '–'}</strong>
        </li>
        <li className="wpunkt">
          Vorhersage, tiefste Nacht der nächsten Tage:{' '}
          <strong>{vorh ? `${grad(vorh.v)} in der Nacht zum ${tagKurz(vorh.d)}` : 'keine Vorhersage im Umkreis'}</strong>
          {d.vorhersage && <span className="punkt-meta"> MOSMIX-Station {d.vorhersage.station}, {d.vorhersage.km.toLocaleString('de-DE')} km</span>}
        </li>
        {werte.length === 0 ? (
          <li className="wpunkt">Grenze laut Steckbrief: <strong>Keine Angabe</strong> (kein Temperaturwert zur Frostverträglichkeit hinterlegt).</li>
        ) : (
          werte.map(({ f, grenze }) => {
            const tief = Math.min(beob?.v ?? Infinity, vorh?.v ?? Infinity);
            const unter = tief <= grenze && !frei;
            return (
              <li key={f.id} className={`wpunkt${unter ? ' wpunkt--warnung' : ''}`}>
                Wert im Steckbrief: <strong><Grenze f={f} /></strong>
                <span className="punkt-meta">
                  {tief === Infinity
                    ? 'Keine Temperaturwerte zum Vergleich.'
                    : tief <= grenze
                      ? 'Beobachtet oder vorhergesagt wird dieser Wert erreicht oder unterschritten.'
                      : 'Beobachtet und vorhergesagt bleibt es wärmer als dieser Wert.'}
                </span>
              </li>
            );
          })
        )}
        {schnee && <li className="wpunkt">An der Station liegt Schnee; die Werte im Steckbrief gelten für Frost ohne Schneedecke.</li>}
      </ul>
    </>
  );
}

function Boden({ kulturId, d, index }: { kulturId: string; d: StationDaten; index: WetterIndex }) {
  const werte = bezugswerte(kulturId, 'boden');
  const letzte = d.boden?.filter((b) => b.t5 !== null).at(-1);
  let ersatz: string | null = null;
  if (!letzte) {
    const ich = index.stationen.find((s) => s.id === d.id);
    const mit = index.stationen.filter((s) => s.boden);
    const n = ich ? naechsteStation(mit, ich.lat, ich.lon) : undefined;
    if (ich && n) ersatz = `${n.name}, ${Math.round(entfernungKm(ich.lat, ich.lon, n.lat, n.lon))} km`;
  }
  return (
    <>
      <h4 className="marke">Bodentemperatur</h4>
      <ul className="punkte">
        <li className="wpunkt">
          {letzte ? (
            <>In 5 cm Tiefe, Tagesmittel am {tagKurz(letzte.d)}: <strong>{grad(letzte.t5)}</strong></>
          ) : (
            <>Diese Station misst keine Bodentemperatur.{ersatz && <> Nächste Station mit Messung: {ersatz}.</>}</>
          )}
        </li>
        {werte.map(({ f, grenze }) => (
          <li key={f.id} className="wpunkt">
            Wert im Steckbrief: <strong><Grenze f={f} /></strong>
            {letzte?.t5 != null && (
              <span className="punkt-meta">{letzte.t5 >= grenze ? 'Aktuell erreicht oder überschritten.' : 'Aktuell noch darunter.'}</span>
            )}
          </li>
        ))}
      </ul>
    </>
  );
}

function Phaenologie({ kulturId, kulturName, d, index }: { kulturId: string; kulturName: string; d: StationDaten; index: WetterIndex }) {
  const liste = d.phaenologie[kulturId];
  return (
    <>
      <h4 className="marke">Beobachtungen in der Nähe</h4>
      {!PHAENO_KULTUREN.includes(kulturId) ? (
        <div className="keine-angabe">Der DWD erhebt für {kulturName} keine Sofortmeldungen.</div>
      ) : !liste || liste.length === 0 ? (
        <p className="gedaempft" style={{ margin: 0 }}>
          Keine Meldungen im Umkreis von {index.phaenoKm} km in den letzten {index.phaenoTage} Tagen.
        </p>
      ) : (
        <ul className="punkte">
          {liste.map((m) => (
            <li key={m.phase} className="wpunkt">
              {m.bbch ? `BBCH ${m.bbch.padStart(2, '0')} · ` : ''}
              <strong>{m.phase}</strong>: meist um den {tagKurz(m.median)}
              <span className="punkt-meta">
                {' '}
                {m.anzahl} {m.anzahl === 1 ? 'Meldung' : 'Meldungen'}, {tagKurz(m.erste)}–{tagKurz(m.letzte)}
              </span>
            </li>
          ))}
        </ul>
      )}
      {liste && liste.length > 0 && (
        <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
          DWD-Sofortmelder im Umkreis von {index.phaenoKm} km, letzte {index.phaenoTage} Tage. Das zeigt den tatsächlichen Stand in
          diesem Jahr; „Rüben“ umfasst beim DWD alle Rübenarten.
        </p>
      )}
    </>
  );
}

/** Wetterkarte in der Übersicht einer Kultur. */
export function WetterKarte({ kulturId, kulturName, w }: { kulturId: string; kulturName: string; w: W }) {
  return (
    <section className="karte" aria-labelledby="wetter">
      <div className="karte-kopf">
        <h3 id="wetter">Wetter{w.daten ? ` · ${w.daten.name}` : ''}</h3>
        {w.daten && <a className="text-link" href={link.wetter()} style={{ fontSize: 12 }}>Station ändern</a>}
      </div>
      {w.status === 'laedt' && <p className="gedaempft" style={{ margin: 0 }}>Wetterdaten werden geladen …</p>}
      {w.status === 'fehlt' && (
        <div className="keine-angabe">Wetterdaten sind gerade nicht verfügbar (ohne Internetverbindung oder noch nicht abgerufen).</div>
      )}
      {w.status === 'bereit' && !w.stationId && <StationWahl w={w} />}
      {w.status === 'bereit' && w.stationId && !w.daten && <p className="gedaempft" style={{ margin: 0 }}>Station wird geladen …</p>}
      {w.index && w.daten && (
        <>
          <Frost kulturId={kulturId} d={w.daten} />
          <Boden kulturId={kulturId} d={w.daten} index={w.index} />
          <Phaenologie kulturId={kulturId} kulturName={kulturName} d={w.daten} index={w.index} />
        </>
      )}
      {w.status === 'bereit' && <DwdQuelle index={w.index} />}
    </section>
  );
}

/** Tabelle der letzten Tage und der vorhergesagten Nächte für die Wetterseite. */
export function WetterTabellen({ d }: { d: StationDaten }) {
  const tage = d.tage.slice(-7).reverse();
  return (
    <>
      <section className="karte">
        <div className="karte-kopf"><h3>Letzte 7 Tage</h3></div>
        <div className="tabelle-rahmen">
          <table className="wetter-tabelle">
            <thead>
              <tr><th>Tag</th><th>Min</th><th>Max</th><th>5 cm Min</th><th>Regen</th></tr>
            </thead>
            <tbody>
              {tage.map((t) => (
                <tr key={t.d}>
                  <td>{wochentag(t.d)} {tagKurz(t.d)}</td>
                  <td>{grad(t.tn)}</td>
                  <td>{grad(t.tx)}</td>
                  <td>{grad(t.tg)}</td>
                  <td>{t.rr === null ? '–' : `${t.rr.toLocaleString('de-DE')} mm`}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
          Min/Max: Lufttemperatur in 2 m Höhe. 5 cm Min: tiefste Temperatur 5 cm über dem Erdboden.
          {d.tage.slice(-7).some((t) => (t.sh ?? 0) > 0) ? ' An einzelnen Tagen lag Schnee.' : ''}
        </p>
      </section>
      <section className="karte">
        <div className="karte-kopf"><h3>Vorhersage Nachtfrost</h3></div>
        {!d.vorhersage ? (
          <div className="keine-angabe">Keine Vorhersagestation im Umkreis.</div>
        ) : (
          <>
            <div className="tabelle-rahmen">
              <table className="wetter-tabelle">
                <thead>
                  <tr><th>Nacht zum</th><th>Tiefst 2 m</th><th>Tiefst 5 cm</th></tr>
                </thead>
                <tbody>
                  {d.vorhersage.naechte.map((n) => (
                    <tr key={n.d} className={(n.tn ?? 1) < 0 ? 'frost' : undefined}>
                      <td>{wochentag(n.d)} {tagKurz(n.d)}</td>
                      <td>{grad(n.tn)}</td>
                      <td>{grad(n.tg)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
              MOSMIX-Station {d.vorhersage.station}, {d.vorhersage.km.toLocaleString('de-DE')} km entfernt. Rot: unter 0 °C.
            </p>
          </>
        )}
      </section>
      <section className="karte">
        <div className="karte-kopf"><h3>Bodentemperatur 5 cm</h3></div>
        {!d.boden || d.boden.every((b) => b.t5 === null) ? (
          <div className="keine-angabe">Diese Station misst keine Bodentemperatur.</div>
        ) : (
          <ul className="punkte">
            {[...d.boden].reverse().map((b) => (
              <li key={b.d} className="wpunkt">{wochentag(b.d)} {tagKurz(b.d)}: <strong>{grad(b.t5)}</strong></li>
            ))}
          </ul>
        )}
      </section>
    </>
  );
}

/** Frost im Vergleich zu allen Steckbriefen (Wetterseite). */
export function FrostVergleich({ d }: { d: StationDaten }) {
  const beob = tiefster(d.tage.slice(-7), (t) => t.tn);
  const vorh = d.vorhersage ? tiefster(d.vorhersage.naechte, (n) => n.tn) : null;
  const tief = Math.min(beob?.v ?? Infinity, vorh?.v ?? Infinity);
  const zeilen = appDaten.kulturen.flatMap((k) => bezugswerte(k.id, 'frost').map((b) => ({ k, ...b })));
  if (tief === Infinity) return null;
  return (
    <section className="karte">
      <div className="karte-kopf"><h3>Frost und Steckbriefe</h3></div>
      <p style={{ margin: 0 }}>
        Tiefster Wert (letzte 7 Tage und Vorhersage): <strong>{grad(tief)}</strong>
      </p>
      <ul className="punkte">
        {zeilen.map(({ k, f, grenze }) => {
          const feld = feldstatus(k.id);
          return (
            <li key={f.id} className={`wpunkt${tief <= grenze && feld === 'feld' ? ' wpunkt--warnung' : ''}`}>
              <a className="text-link" href={link.kultur(k.id)}>{k.name}</a>: <Grenze f={f} />
              <span className="punkt-meta">
                {tief <= grenze ? 'erreicht oder unterschritten' : 'nicht erreicht'}
                {feld === 'frei' ? ' · steht derzeit üblicherweise nicht auf dem Feld' : ''}
                {feld === 'unbekannt' ? ' · ob sie derzeit auf dem Feld steht: Keine Angabe' : ''}
              </span>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
