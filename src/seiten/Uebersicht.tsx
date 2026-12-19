import { fachwertZu, quelleZu } from '../daten';
import { formatiereWert, sichtbar } from '../format';
import { datumText, MONATE, tagVon, zeitstrahl, zustandAm, type Ereignis } from '../jahreslauf';
import { link } from '../route';
import type { Angabe, Fachwert, KulturMitDaten } from '../schema';
import type { RegionFilter } from '../zustand';
import { StatusAbzeichen } from '../components/Fachwert';

interface Props {
  kultur: KulturMitDaten;
  region: RegionFilter;
  /** Nur für Tests und Bildschirmfotos: festes Datum statt heute. */
  heute?: Date;
}

/** Wert kurz als Text, mit Einheit. */
function kurz(f: Fachwert): string {
  const w = formatiereWert(f.wert);
  return f.einheit && (f.wert.typ === 'zahl' || f.wert.typ === 'spanne') ? `${w} ${f.einheit}` : w;
}

/** Ein Stichpunkt der Kurzübersicht: Wert, Region, Herausgeber und Prüfstatus. */
function Punkt({ f, kultur, titel }: { f: Fachwert; kultur?: string; titel?: string }) {
  const q = quelleZu(f);
  return (
    <li className="punkt" data-fachwert={f.id}>
      <span>
        {titel && <strong>{titel}: </strong>}
        {kurz(f)}
      </span>
      <span className="punkt-meta">
        {f.region} · {q?.herausgeber.replace(/\s*\(.*\)$/, '') ?? f.quelle}
        {kultur ? ` · aus Steckbrief ${kultur}` : ''} <StatusAbzeichen status={f.status} />
      </span>
    </li>
  );
}

/** Höchstzahl Stichpunkte je Zeile, damit die Übersicht knapp bleibt. */
const MAX = 3;

function angabeMit(k: KulturMitDaten, endung: string): Angabe | undefined {
  return k.abschnitte.aussaat.angaben.find((a) => a.id.endsWith(endung));
}

function Zeile({ titel, werte: alle, region, ziel }: { titel: string; werte: Fachwert[]; region: RegionFilter; ziel?: string }) {
  const werte = alle.filter((f) => f.wert.typ !== 'keineAngabe');
  const sicht = werte.filter((f) => sichtbar(f, region));
  const leer = werte.length === 0 ? 'Keine Angabe (in den Quellen nicht gefunden).' : 'Keine Angabe für die gewählte Region.';
  return (
    <div className="ueberblick-zeile">
      <h4>
        {titel}
        {ziel && (
          <a className="text-link" href={ziel} style={{ marginLeft: 8, fontSize: 12, fontWeight: 400 }}>
            mehr
          </a>
        )}
      </h4>
      <ul className="punkte">
        {sicht.length === 0 ? <li className="gedaempft">{leer}</li> : sicht.slice(0, MAX).map((f) => <Punkt key={f.id} f={f} titel={f.bezeichnung} />)}
        {sicht.length > MAX && ziel && (
          <li className="gedaempft">
            <a className="text-link" href={ziel}>{sicht.length - MAX} weitere Angaben</a>
          </li>
        )}
      </ul>
    </div>
  );
}

function Verweise({ titel, ids, k, region }: { titel: string; ids?: string[]; k: KulturMitDaten; region: RegionFilter }) {
  const eintraege = (ids ?? []).map((id) => fachwertZu(id)).filter((x) => !!x && sichtbar(x.f, region));
  return (
    <div className="ueberblick-zeile">
      <h4>{titel}</h4>
      <ul className="punkte">
        {eintraege.length === 0 ? (
          <li className="gedaempft">Keine Angabe.</li>
        ) : (
          eintraege.map((x) => <Punkt key={x!.f.id} f={x!.f} kultur={x!.kultur.id === k.id ? undefined : x!.kultur.name} />)
        )}
      </ul>
    </div>
  );
}

/** Kurzübersicht: die wichtigsten Angaben als Stichpunkte, jeweils mit Quelle. */
export function Kurzuebersicht({ kultur: k, region }: Props) {
  const a = k.abschnitte;
  const werte = (x?: Angabe) => x?.werte ?? [];
  const krank = a.krankheitenSchaedlinge.eintraege;
  return (
    <section className="karte" aria-labelledby="kurz">
      <div className="karte-kopf">
        <h3 id="kurz">Auf einen Blick</h3>
      </div>
      <Verweise titel="Vorfrucht" ids={a.standortFruchtfolge.vorfrucht} k={k} region={region} />
      <Verweise titel="Folgefrucht" ids={a.standortFruchtfolge.folgefrucht} k={k} region={region} />
      <Zeile titel="Saatzeit" werte={werte(angabeMit(k, 'aussaat.saatzeit'))} region={region} ziel={link.kultur(k.id, 'aussaat')} />
      <Zeile titel="Saatstärke" werte={werte(angabeMit(k, 'aussaat.saatstaerke'))} region={region} ziel={link.kultur(k.id, 'aussaat')} />
      <Zeile titel="Saattiefe" werte={werte(angabeMit(k, 'aussaat.saattiefe'))} region={region} ziel={link.kultur(k.id, 'aussaat')} />
      <Zeile titel="N-Bedarfswert (Ausgangswert, keine Düngeempfehlung)" werte={werte(a.naehrstoffe.nBedarf.ausgangswert)} region={region} ziel={link.kultur(k.id, 'naehrstoffe')} />
      <div className="ueberblick-zeile">
        <h4>
          Krankheiten und Schädlinge
          <a className="text-link" href={link.kultur(k.id, 'krankheiten')} style={{ marginLeft: 8, fontSize: 12, fontWeight: 400 }}>
            mehr
          </a>
        </h4>
        <ul className="punkte">
          <li>
            <span className="punkt-meta">Krankheiten:</span> {krank.filter((e) => e.art === 'Krankheit').map((e) => e.name).join(', ')}
          </li>
          <li>
            <span className="punkt-meta">Schädlinge:</span> {krank.filter((e) => e.art === 'Schädling').map((e) => e.name).join(', ')}
          </li>
        </ul>
      </div>
    </section>
  );
}

const zeitraum = (e: Ereignis) => `um den ${datumText(e.median)} (meist ${datumText(e.von)}–${datumText(e.bis)})`;

function Abbildungsplatz() {
  return (
    <div className="platzhalter" data-platzhalter style={{ fontSize: 12 }}>
      [Abbildung aus der BBCH-Monografie] folgt, sobald die Bilder hochgeladen und die Nutzungsrechte geklärt sind.
    </div>
  );
}

/** Seite „Aktueller Zustand“: Stadium, Beschreibung, nächste Maßnahmen und Zeit bis zur Ernte zum heutigen Datum. */
export function AktuellerZustand({ kultur: k, heute = new Date() }: Props) {
  const stadien = k.abschnitte.bbch.stadien;
  const z = zustandAm(k, tagVon(heute));
  const datum = heute.toLocaleDateString('de-DE', { day: 'numeric', month: 'long' });

  let inhalt: JSX.Element;
  if (z.art === 'ohneDaten') {
    inhalt = (
      <div className="keine-angabe">
        <strong>Keine Angabe.</strong> Für {k.name} liegen keine DWD-Zeiträume vor, deshalb lässt sich der übliche Zustand zum
        heutigen Datum nicht ableiten. Die Stadien und Maßnahmen stehen im Abschnitt{' '}
        <a className="text-link" href={link.kultur(k.id, 'bbch')}>BBCH-Stadien</a>.
      </div>
    );
  } else if (z.art === 'nichtAufDemFeld') {
    const s0 = stadien[z.aussaat.stadium];
    inhalt = (
      <>
        <div className="zustand-kopf">
          <span className="zustand-bbch">BBCH 00</span>
          <span>
            <strong>Nicht auf dem Feld.</strong> Die Ernte liegt üblicherweise {zeitraum(z.ernte)}. Als Nächstes steht die Aussaat
            an, {zeitraum(z.aussaat)}, also in etwa {z.tageBisAussaat} Tagen.
          </span>
        </div>
        <Abbildungsplatz />
        <h4 className="marke">Nächste Maßnahme: Aussaat (Drillen)</h4>
        <ul className="punkte">
          <Punkt f={z.aussaat.quelle} titel="Beobachteter Saattermin" />
          {s0.massnahmen.map((m) => <Punkt key={m.id} f={m} titel={m.bezeichnung} />)}
        </ul>
      </>
    );
  } else {
    const aktuell = z.stadien.map((i) => stadien[i]);
    const naechstesStadium = z.naechstes ? stadien[z.naechstes.stadium] : undefined;
    const codes = aktuell.length > 1 ? `${aktuell[0].code.split('–')[0]}–${aktuell[aktuell.length - 1].code.split('–').pop()}` : aktuell[0].code;
    inhalt = (
      <>
        <div className="zustand-kopf">
          <span className="zustand-bbch">BBCH {codes}</span>
          <span>
            Letzter beobachteter Schritt: <strong>{z.letztes.phase}</strong> {zeitraum(z.letztes)}.
            {z.naechstes ? (
              <> Nächster: <strong>{z.naechstes.phase}</strong> {zeitraum(z.naechstes)}.</>
            ) : (
              ' Spätere Zeiträume: Keine Angabe.'
            )}
          </span>
        </div>
        {z.offenesEnde && (
          <div className="keine-angabe">
            <strong>Keine Angabe</strong> zur Ernte: Ohne DWD-Zeitraum für die Ernte lässt sich nicht sagen, ob die Kultur heute noch
            auf dem Feld steht.
          </div>
        )}
        <Abbildungsplatz />
        <h4 className="marke">Stadium und Entwicklung</h4>
        <ul className="punkte">
          {aktuell.map((s) => <Punkt key={s.code} f={s.beschreibung} titel={`BBCH ${s.code} ${s.name}`} />)}
        </ul>
        <h4 className="marke">Maßnahmen in diesem Zeitraum</h4>
        {aktuell.flatMap((s) => s.massnahmen).length === 0 ? (
          <p className="gedaempft" style={{ margin: 0 }}>Für diese Stadien sind keine Maßnahmen hinterlegt.</p>
        ) : (
          <ul className="punkte">
            {aktuell.flatMap((s) => s.massnahmen).map((m) => <Punkt key={m.id} f={m} titel={m.bezeichnung} />)}
          </ul>
        )}
        {naechstesStadium && !aktuell.includes(naechstesStadium) && naechstesStadium.massnahmen.length > 0 && (
          <>
            <h4 className="marke">Danach: BBCH {naechstesStadium.code} {naechstesStadium.name}</h4>
            <ul className="punkte">
              {naechstesStadium.massnahmen.map((m) => <Punkt key={m.id} f={m} titel={m.bezeichnung} />)}
            </ul>
          </>
        )}
        <a className="text-link" href={link.kultur(k.id, 'bbch')} style={{ fontSize: 13 }}>Alle Stadien und Maßnahmen mit Quellen</a>
        <h4 className="marke">Zeit bis zur Ernte</h4>
        {z.ernte && z.tageBisErnte !== null ? (
          <p style={{ margin: 0 }}>
            Etwa <strong>{z.tageBisErnte} Tage</strong>; die Ernte liegt üblicherweise {zeitraum(z.ernte)}.
          </p>
        ) : (
          <div className="keine-angabe"><strong>Keine Angabe.</strong> Für die Ernte liegt kein DWD-Zeitraum vor.</div>
        )}
      </>
    );
  }

  return (
    <section className="karte" aria-labelledby="zustand">
      <div className="karte-kopf">
        <h3 id="zustand">Aktueller Zustand · {datum}</h3>
      </div>
      <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
        Abgeleitet aus den Medianen der DWD-Meldungen 2015–2024 (deutschlandweit). Der Bestand auf einem bestimmten Feld kann je nach
        Region, Saattermin und Jahr deutlich abweichen.
      </p>
      {inhalt}
    </section>
  );
}

/** Jahres-Zeitstrahl: 12 Monate mit je zwei Hälften, Aussaat, Ernte, Feldzeit und beobachtete Schritte markiert. */
export function Zeitstrahl({ kultur: k, heute = new Date() }: Props) {
  const kacheln = zeitstrahl(k, tagVon(heute));
  const stadien = k.abschnitte.bbch.stadien;
  const leer = !kacheln.some((x) => x.aussaat || x.ernte || x.feld);
  return (
    <section className="karte" aria-labelledby="zeitstrahl">
      <div className="karte-kopf">
        <h3 id="zeitstrahl">Jahreslauf</h3>
      </div>
      {leer ? (
        <div className="keine-angabe">
          <strong>Keine Angabe.</strong> Ohne DWD-Zeiträume lässt sich kein Jahreslauf zeichnen.
        </div>
      ) : (
        <>
          <ul className="legende" aria-label="Legende">
            <li><span className="feld-kachel feld-kachel--aussaat" /> Aussaat</li>
            <li><span className="feld-kachel feld-kachel--feld" /> auf dem Feld</li>
            <li><span className="feld-kachel feld-kachel--ernte" /> Ernte</li>
            <li><span className="feld-kachel feld-kachel--heute" /> heute</li>
            <li><span className="punkt-marke" /> Maßnahmen</li>
          </ul>
          <ol className="zeitstrahl">
            {MONATE.map((name, m) => {
              const zwei = kacheln.filter((x) => x.monat === m);
              const texte: string[] = [];
              if (zwei.some((x) => x.aussaat)) texte.push('Aussaat');
              for (const x of zwei)
                for (const e of x.schritte) {
                  const n = stadien[e.stadium].massnahmen.length;
                  texte.push(`${e.phase}${e.bbch ? ` (BBCH ${e.bbch})` : ''}${n ? ` · ${n} Maßnahme${n > 1 ? 'n' : ''}` : ''}`);
                }
              if (zwei.some((x) => x.ernte)) texte.push('Ernte');
              return (
                <li key={name} className="zeitstrahl-monat">
                  <span className="zeitstrahl-name">{name.slice(0, 3)}</span>
                  <span className="zeitstrahl-kacheln">
                    {zwei.map((x) => {
                      const klassen = ['feld-kachel'];
                      if (x.feld) klassen.push('feld-kachel--feld');
                      if (x.aussaat) klassen.push('feld-kachel--aussaat');
                      if (x.ernte) klassen.push('feld-kachel--ernte');
                      if (x.heute) klassen.push('feld-kachel--heute');
                      const mitMassnahme = x.schritte.some((e) => stadien[e.stadium].massnahmen.length > 0);
                      return (
                        <span
                          key={x.haelfte}
                          className={klassen.join(' ')}
                          title={`${x.haelfte === 0 ? '1.–15.' : '16.–Ende'} ${name}`}
                        >
                          {mitMassnahme && <span className="punkt-marke" />}
                        </span>
                      );
                    })}
                  </span>
                  <span className="zeitstrahl-text">{texte.join(' · ')}</span>
                </li>
              );
            })}
          </ol>
          <p className="gedaempft" style={{ margin: 0, fontSize: 12 }}>
            Markiert sind die mittleren Hälften der DWD-Meldungen für Aussaat und Ernte sowie die Mediane weiterer beobachteter
            Schritte. Maßnahmen gehören zu BBCH-Stadien, nicht zu festen Terminen; Einzelheiten stehen im Abschnitt{' '}
            <a className="text-link" href={link.kultur(k.id, 'bbch')}>BBCH-Stadien</a>.
          </p>
        </>
      )}
    </section>
  );
}
