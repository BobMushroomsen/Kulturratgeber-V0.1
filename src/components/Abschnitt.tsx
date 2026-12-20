import type { AbschnittKey, KulturMitDaten } from '../schema';
import { sichtbar } from '../format';
import { fachwertZu } from '../daten';
import { BbchAbbildungen } from './BbchAbbildungen';
import type { RegionFilter } from '../zustand';
import { AngabeKarte } from './Angabe';
import { KartenKopf, QuellenDetails, StatusAbzeichen, WertInhalt, WertKachel } from './Fachwert';
import { useState } from 'react';

interface Props {
  kultur: KulturMitDaten;
  abschnitt: AbschnittKey;
  region: RegionFilter;
}

function Einleitung({ text }: { text?: string }) {
  return text ? <p style={{ margin: '0 0 4px' }} className="gedaempft">{text}</p> : null;
}

export function AbschnittInhalt({ kultur, abschnitt, region }: Props) {
  const a = kultur.abschnitte;
  switch (abschnitt) {
    case 'standortFruchtfolge': {
      const s = a.standortFruchtfolge;
      const block = (titel: string, ids?: string[]) => {
        const werte = (ids ?? []).map((id) => fachwertZu(id)).filter((x) => !!x && sichtbar(x.f, region));
        return (
          <section className="karte" aria-label={titel}>
            <KartenKopf
              titel={titel}
              werte={werte.map((x) => ({ f: x!.f, titel: `${x!.f.region} · ${x!.f.bezeichnung}${x!.kultur.id === kultur.id ? '' : ` (Steckbrief ${x!.kultur.name})`}` }))}
            />
            {werte.length === 0 ? (
              <div className="keine-angabe"><strong>Keine Angabe.</strong></div>
            ) : (
              <div className="werte">
                {werte.map((x) => (
                  <WertKachel
                    key={x!.f.id}
                    f={x!.f}
                    titel={`${x!.f.region} · ${x!.f.bezeichnung}${x!.kultur.id === kultur.id ? '' : ` (Steckbrief ${x!.kultur.name})`}`}
                  />
                ))}
              </div>
            )}
          </section>
        );
      };
      return (
        <>
          <Einleitung text={s.einleitung} />
          {block('Vorfrucht: was passt, was nicht', s.vorfrucht)}
          {block('Folgefrucht: was passt, was nicht', s.folgefrucht)}
          {s.angaben.map((x) => <AngabeKarte key={x.id} angabe={x} region={region} />)}
        </>
      );
    }
    case 'bodenbearbeitung':
    case 'ernteQualitaet': {
      const s = a[abschnitt];
      return (
        <>
          <Einleitung text={s.einleitung} />
          {s.angaben.map((x) => <AngabeKarte key={x.id} angabe={x} region={region} />)}
        </>
      );
    }
    case 'aussaat': {
      const s = a.aussaat;
      return (
        <>
          <Einleitung text={s.einleitung} />
          {s.angaben.map((x) => <AngabeKarte key={x.id} angabe={x} region={region} />)}
          <h3 className="marke" style={{ marginTop: 12 }}>Kriterien für die Sortenwahl</h3>
          {s.sortenkriterien.map((x) => <AngabeKarte key={x.id} angabe={x} region={region} />)}
          <h3 className="marke" style={{ marginTop: 12 }}>Beispielsorten</h3>
          <div className="hinweis-warn"><strong>Hinweis:</strong> {s.beispielsortenHinweis}</div>
          {s.beispielsorten.map((b) => (
            <section key={b.name} className="karte">
              <KartenKopf titel={b.name} werte={b.merkmale.map((f) => ({ f }))} />
              <div className="werte">{b.merkmale.map((f) => <WertKachel key={f.id} f={f} />)}</div>
            </section>
          ))}
        </>
      );
    }
    case 'naehrstoffe': {
      const s = a.naehrstoffe;
      return (
        <>
          <Einleitung text={s.einleitung} />
          <section className="karte" aria-labelledby="n-bedarf">
            <KartenKopf
              id="n-bedarf"
              titel={`Stickstoff: ${s.nBedarf.ausgangswert.thema}`}
              werte={s.nBedarf.ausgangswert.werte.filter((f) => sichtbar(f, region)).map((f) => ({ f }))}
            />
            <div className="werte">
              {s.nBedarf.ausgangswert.werte.filter((f) => sichtbar(f, region)).map((f) => (
                <WertKachel key={f.id} f={f} gross />
              ))}
            </div>
            <div className="hinweis-warn" role="note">
              <strong>Ausgangswert – keine Düngeempfehlung.</strong>{' '}
              {s.nBedarf.hinweis.replace(/^Ausgangswert, keine Düngeempfehlung:\s*/, '')}
            </div>
          </section>
          <h3 className="marke" style={{ marginTop: 12 }}>Zu- und Abschläge zum N-Bedarfswert</h3>
          {s.nBedarf.zuUndAbschlaege.map((x) => <AngabeKarte key={x.id} angabe={x} region={region} />)}
          <h3 className="marke" style={{ marginTop: 12 }}>Phosphor, Kalium, Magnesium, Schwefel</h3>
          {s.angaben.map((x) => <AngabeKarte key={x.id} angabe={x} region={region} />)}
        </>
      );
    }
    case 'bbch':
      return (
        <>
          <Einleitung text={a.bbch.einleitung} />
          <ol className="zeitleiste">
            {a.bbch.stadien.map((st) => (
              <li key={st.code}>
                <span className="code">{st.code}</span>
                <span className="linie" aria-hidden>
                  <span className="punkt" />
                  <span className="strich" />
                </span>
                <section className="karte" aria-label={`BBCH ${st.code} ${st.name}`}>
                  <KartenKopf
                    titel={st.name}
                    extra={<StatusAbzeichen status={st.beschreibung.status} />}
                    werte={[st.beschreibung, st.zeitraum, ...st.massnahmen.filter((m) => sichtbar(m, region))].map((f) => ({ f }))}
                  />
                  <WertInhalt f={st.beschreibung} />
                  <BbchAbbildungen kulturId={kultur.id} bereich={st.code} />
                  <WertKachel f={st.zeitraum} />
                  {st.massnahmen.filter((m) => sichtbar(m, region)).map((m) => <WertKachel key={m.id} f={m} />)}
                </section>
              </li>
            ))}
          </ol>
        </>
      );
    case 'krankheitenSchaedlinge': {
      const s = a.krankheitenSchaedlinge;
      const gruppen = (['Krankheit', 'Schädling'] as const).map((art) => ({ art, eintraege: s.eintraege.filter((e) => e.art === art) }));
      return (
        <>
          <Einleitung text={s.einleitung} />
          {gruppen.map((g) => (
            <div key={g.art} style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              <h3 className="marke" style={{ marginTop: 12 }}>{g.art === 'Krankheit' ? 'Krankheiten' : 'Schädlinge'}</h3>
              {g.eintraege.map((e) => <KrankheitKarte key={e.id} e={e} region={region} />)}
            </div>
          ))}
        </>
      );
    }
  }
}

type Eintrag = KulturMitDaten['abschnitte']['krankheitenSchaedlinge']['eintraege'][number];

/** Aufklappbare Karte je Krankheit/Schädling; „Quellen“ öffnet die Karte und zeigt die Quellen aller Werte. */
function KrankheitKarte({ e, region }: { e: Eintrag; region: RegionFilter }) {
  const [offen, setOffen] = useState(false);
  const [quellen, setQuellen] = useState(false);
  const werte = [e.erreger, e.erkennung, e.zeitraum, ...e.vorbeugung.filter((v) => sichtbar(v, region))];
  return (
    <details className="karte" open={offen} onToggle={(ev) => setOffen((ev.currentTarget as HTMLDetailsElement).open)}>
      <summary style={{ cursor: 'pointer', display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, minHeight: 32 }}>
        <h3 style={{ minWidth: 0, overflowWrap: 'break-word' }}>{e.name}</h3>
        <span className="karte-kopf-rechts">
          <button
            type="button"
            className="quellen-knopf"
            aria-expanded={offen && quellen}
            onClick={(ev) => {
              ev.preventDefault();
              ev.stopPropagation();
              const neu = !(offen && quellen);
              setQuellen(neu);
              if (neu) setOffen(true);
            }}
          >
            Quellen ({werte.length})
          </button>
        </span>
      </summary>
      {quellen && (
        <div className="quellen-liste" style={{ marginTop: 12 }}>
          {werte.map((f) => <QuellenDetails key={f.id} f={f} titel={`${f.region} · ${f.bezeichnung}`} />)}
        </div>
      )}
      <div className="werte" style={{ marginTop: 12 }}>
        {werte.map((f) => <WertKachel key={f.id} f={f} />)}
      </div>
    </details>
  );
}
