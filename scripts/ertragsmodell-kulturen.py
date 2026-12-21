"""Bundesweite Ertragsmodelle je Kreis für Winterroggen, Silomais und Zuckerrübe (eigene Auswertung, keine Fachquelle).

Gleiche Methode wie das Winterweizen-Modell (scripts/ertragsmodell-deutschland.py):
  Ertrag = Kreisniveau + Kreistrend · (Jahr − 2015) + β · Wettermerkmale (+ γ · Regen² für das Optimum)
Der Kreistrend wird zum gemeinsamen Trend hin gezogen (Ridge, Gewicht SCHRUMPF).
Die Wettermerkmale je Kultur wurden aus einfachen, fachlich naheliegenden Fenstern ausgewählt (Hitzetage, Regen,
Temperatur in der Hauptwachstumszeit) und mit zwei Prüfungen verglichen: jedes Jahr weglassen und vorhersagen sowie
2019–2025 nur aus früheren Jahren vorhersagen. Der Vergleich steht in der Ausgabedatei unter modell.vergleich.

Körnermais: Die Regionaldatenbank (Tabelle 41241-01-03-4) enthält keine Kreiserträge für Körnermais, nur Silomais.
Deshalb gibt es für Körnermais kein Kreismodell (siehe OFFENE_FRAGEN.md).

Eingaben wie beim Weizen-Modell (Unterbefehle kreise, dwd, ertrag dort):
  arbeit/kreise.json, arbeit/dwd (Tageswerte mit TMK, TNK, SHK_TAG, RSK, TXK), arbeit/rs/*.csv (Regionalstatistik)

Aufruf:
  python3 -I scripts/ertragsmodell-kulturen.py wetter arbeit/kreise.json arbeit/dwd arbeit/wetter-kulturen.json
  python3 -I scripts/ertragsmodell-kulturen.py modell KULTUR arbeit/rs arbeit/wetter-kulturen.json arbeit/kreise.json data/ertragsmodelle
    KULTUR: winterroggen | silomais | zuckerruebe
"""
import csv, datetime as dt, glob, json, os, statistics as S, sys

JAHRE = range(2005, 2026)
WETTERJAHRE = range(2005, 2027)
BEZUG, MIN_JAHRE, UMKREIS_MITTEL = 2015, 8, 30
SCHRUMPF = 20
STAND = '2026-12-21'
HITZE = 30.0  # Hitzetag: Tageshöchstwert ≥ 30 °C
DWD = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/'

# Merkmal: id → (Art, Monat von, Monat bis, Name, Einheit, Eingabe-Text, quadratisch)
# Art: tmin = kältester Tag (TNK) von Dezember des Vorjahres bis Monat bis; tmittel = Mittel TMK; regen = Summe RSK;
#      hitze = Tage mit TXK ≥ 30 °C
MERKMALE = {
    'Tmin_Winter': ('tmin', 12, 2, 'Winterfrost', '°C', 'Kältester Tag Dez–Feb, °C', False),
    'T_MaiJuni': ('tmittel', 5, 6, 'Temperatur Mai–Juni', '°C', 'Mittel Mai–Juni, °C', False),
    'Regen_AprJun': ('regen', 4, 6, 'Regen April–Juni', 'mm', 'Regen April–Juni, mm', True),
    'Hitze_JunSep': ('hitze', 6, 9, 'Hitzetage Juni–September', 'Tage', 'Hitzetage Juni–Sep. (≥ 30 °C)', False),
    'Regen_JunJul': ('regen', 6, 7, 'Regen Juni–Juli', 'mm', 'Regen Juni–Juli, mm', True),
    'Hitze_MaiSep': ('hitze', 5, 9, 'Hitzetage Mai–September', 'Tage', 'Hitzetage Mai–Sep. (≥ 30 °C)', False),
    'Regen_JunAug': ('regen', 6, 8, 'Regen Juni–August', 'mm', 'Regen Juni–August, mm', True),
    'T_JunAug': ('tmittel', 6, 8, 'Temperatur Juni–August', '°C', 'Mittel Juni–August, °C', False),
}

KULTUREN = {
    'winterroggen': dict(
        kultur='winterroggen', variante=None, spalte='Roggen und Wintermenggetreide', name='Winterroggen',
        ertrag='Kornertrag (Statistik: Roggen und Wintermenggetreide)', einheit='dt/ha',
        merkmale=['Tmin_Winter', 'T_MaiJuni', 'Regen_AprJun'],
        varianten=[('Temperatur Juni + Regen April–Juni', ['T_Jun', 'Regen_AprJun'])],
    ),
    'silomais': dict(
        kultur='mais', variante='silomais', spalte='Silomais', name='Silomais',
        ertrag='Frischmasse (Statistik: Silomais/Grünmais)', einheit='dt/ha',
        merkmale=['Hitze_JunSep', 'Regen_JunJul'],
        varianten=[('Nur Hitzetage Juni–September', ['Hitze_JunSep']), ('Temperatur + Regen Juni–August', ['T_JunAug', 'Regen_JunAug'])],
    ),
    'zuckerruebe': dict(
        kultur='zuckerruebe', variante=None, spalte='Zuckerrüben', name='Zuckerrübe',
        ertrag='Rübenertrag (Frischmasse)', einheit='dt/ha',
        merkmale=['T_JunAug', 'Regen_JunAug'],
        varianten=[('Hitzetage Mai–September + Regen Juni–August', ['Hitze_MaiSep', 'Regen_JunAug']), ('Nur Hitzetage Mai–September', ['Hitze_MaiSep'])],
    ),
}
# Nur für den Variantenvergleich
VERGLEICH = {
    'T_Jun': ('tmittel', 6, 6, 'Temperatur Juni', '°C', '', False),
}
ALLE = {**MERKMALE, **VERGLEICH}


def tage(a, b):
    return [(a + dt.timedelta(i)).strftime('%Y%m%d') for i in range((b - a).days)]


def fenster(Y, art, von, bis):
    if art == 'tmin':
        return tage(dt.date(Y - 1, von, 1), dt.date(Y, bis + 1, 1))
    return tage(dt.date(Y, von, 1), dt.date(Y, bis + 1, 1) if bis < 12 else dt.date(Y + 1, 1, 1))


def wetter(kreisdatei, ordner, ziel):
    """Je Station und Erntejahr alle Merkmale; gültig bei ≥ 90 % Tagen (Summen und Zählungen auf das Fenster hochgerechnet).
    Je Kreis: Mittel der gültigen Stationen bis 30 km, sonst nächste gültige Station bis 60 km (Zuordnung aus dem dwd-Schritt)."""
    kr = json.load(open(kreisdatei))
    zu = json.load(open(ordner + '/zuordnung.json'))
    T, C = {}, {}

    def mk(sid, Y):
        if (sid, Y) not in C:
            if sid not in T:
                T[sid] = json.load(open(f'{ordner}/tage/{sid}.json'))
            d, out = T[sid], {}
            for m, (art, a, b, *_) in ALLE.items():
                w = fenster(Y, art, a, b)
                i = {'tmin': 1, 'tmittel': 0, 'regen': 3, 'hitze': 4}[art]
                v = [d[x][i] for x in w if x in d and len(d[x]) > i and d[x][i] is not None]
                if len(v) < 0.9 * len(w):
                    out[m] = None
                elif art == 'tmin':
                    out[m] = min(v)
                elif art == 'tmittel':
                    out[m] = S.mean(v)
                elif art == 'regen':
                    out[m] = sum(v) * len(w) / len(v)
                else:
                    out[m] = sum(1 for x in v if x >= HITZE) * len(w) / len(v)
            C[(sid, Y)] = out
        return C[(sid, Y)]

    res = {}
    for k in kr['kreise']:
        res[k] = {}
        for Y in WETTERJAHRE:
            r = {}
            for m in ALLE:
                vs = [mk(s, Y)[m] for s, d in zu[k] if d <= UMKREIS_MITTEL and mk(s, Y)[m] is not None]
                if not vs:
                    vs = [v for v in [next((mk(s, Y)[m] for s, d in zu[k] if mk(s, Y)[m] is not None), None)] if v is not None]
                r[m] = round(S.mean(vs), 2) if vs else None
            res[k][str(Y)] = r
    json.dump(res, open(ziel, 'w'))
    print(len(res), 'Kreise')


def ertraege(ordner, spalte):
    d = {}
    for f in sorted(glob.glob(ordner + '/*.csv')):
        for x in csv.reader(open(f, encoding='latin-1'), delimiter=';'):
            if len(x) > 13 and x[12] == spalte and x[5] == 'KREISE':
                try:
                    v = float(x[13].replace(',', '.'))
                except ValueError:
                    v = None  # „.“, „-“, „/“: kein Wert oder geheim
                d.setdefault(x[7], {})[x[4]] = v
    return d


def modell(kid, rsordner, wetterdatei, kreisdatei, zielordner):
    import numpy as np
    K_ = KULTUREN[kid]
    E, W, G = ertraege(rsordner, K_['spalte']), json.load(open(wetterdatei)), json.load(open(kreisdatei))
    MM = K_['merkmale']

    def spalten(ms):
        return [(m, False) for m in ms] + [(m, True) for m in ms if ALLE[m][6]]

    def x_(k, Y, ms):
        w = W[k][str(Y)]
        if any(w[m] is None for m in ms):
            return None
        return [w[m] ** 2 if q else w[m] for m, q in spalten(ms)]

    alle_ms = sorted({m for m in MM} | {m for _, v in K_['varianten'] for m in v})
    basis = [(k, Y, E[k][str(Y)]) for k in G['kreise'] for Y in JAHRE
             if E.get(k, {}).get(str(Y)) is not None and x_(k, Y, alle_ms) is not None]
    n = {}
    for r in basis:
        n[r[0]] = n.get(r[0], 0) + 1
    basis = [r for r in basis if n[r[0]] >= MIN_JAHRE]

    def fit(rs, ms, kreistrend=True):
        ks = sorted({r[0] for r in rs}); ix = {k: i for i, k in enumerate(ks)}; nk = len(ks)
        sp = spalten(ms)
        X = np.zeros((len(rs), 2 * nk + 1 + len(sp))); y = np.array([r[2] for r in rs])
        for i, (k, Y, v) in enumerate(rs):
            X[i, ix[k]] = 1; X[i, 2 * nk] = Y - BEZUG; X[i, 2 * nk + 1:] = x_(k, Y, ms)
            if kreistrend:
                X[i, nk + ix[k]] = Y - BEZUG
        R = np.zeros((nk, X.shape[1])); R[np.arange(nk), nk + np.arange(nk)] = SCHRUMPF
        b = np.linalg.lstsq(np.vstack([X, R]), np.concatenate([y, np.zeros(nk)]), rcond=None)[0]
        t = b[2 * nk]
        return {k: (b[ix[k]], t + b[nk + ix[k]]) for k in ks}, b[2 * nk + 1:]

    def pruef(ms, kreistrend=True, vorwaerts=False, unbekannt=False):
        fk, fu = [], []
        for Y in (range(2019, 2026) if vorwaerts else JAHRE):
            tr = [r for r in basis if (r[1] < Y if vorwaerts else r[1] != Y)]
            ck, bb = fit(tr, ms, kreistrend)
            for k, _, v in (r for r in basis if r[1] == Y):
                if k not in ck:
                    continue
                c, t = ck[k]; p = c + t * (Y - BEZUG)
                fk.append((k, v - p - (bb @ np.array(x_(k, Y, ms)) if ms else 0)))
                if unbekannt:
                    mittel = np.mean([x_(q[0], q[1], ms) for q in tr if q[0] == k], axis=0) if ms else 0
                    fu.append((k, v - p - (bb @ mittel if ms else 0)))
        return fk, fu
    rm = lambda a: round(float(np.sqrt(np.mean(np.square([f for _, f in a])))), 3)

    ck, beta = fit(basis, MM)
    fk, fu = pruef(MM, unbekannt=True)
    laender = G['laender']
    rl = {L: rm([x for x in fk if x[0][:2] == L]) for L in laender if any(k[:2] == L for k, _ in fk)}
    rlu = {L: rm([x for x in fu if x[0][:2] == L]) for L in laender if any(k[:2] == L for k, _ in fu)}

    vergleich = []
    def variante(name, ms, **kw):
        v = {'variante': name, 'rmse': rm(pruef(ms, **kw)[0]), 'rmseVorwaerts': rm(pruef(ms, vorwaerts=True, **kw)[0]), 'kreisjahre': len(basis)}
        vergleich.append(v); print(v, flush=True)
    variante('Gewähltes Modell: ' + ' + '.join(ALLE[m][3] for m in MM), MM)
    variante('Gewähltes Modell ohne Kreistrend', MM, kreistrend=False)
    for name, ms in K_['varianten']:
        variante(name, ms)
    variante('Ohne Wetter (nur Kreisniveau und Trend)', [])

    sp = spalten(MM)
    namen = [m + ('_q' if q else '') for m, q in sp]
    K = sorted(ck)
    out = {
        'trend': round(float(np.median([t for _, t in ck.values()])), 4), 'bezug': BEZUG, 'kreistrend': True,
        'merkmale': [{'id': m, 'name': ALLE[m][3], 'einheit': ALLE[m][4], 'eingabe': ALLE[m][5], 'quadrat': ALLE[m][6]} for m in MM],
        'beta': {m: float(f'{b:.6g}') for m, b in zip(namen, beta)},
        'rmseK': rm(fk), 'rmseU': rm(fu), 'rmseVorwaerts': vergleich[0]['rmseVorwaerts'],
        'rmseLand': rl, 'rmseLandU': rlu, 'kreisjahre': len(basis), 'laender': laender,
        'vergleich': vergleich, 'kreise': {},
    }
    for k in K:
        xs = np.array([x_(k, Y, MM) for Y in WETTERJAHRE if x_(k, Y, MM) is not None])
        out['kreise'][k] = {
            'name': G['kreise'][k]['name'], 'land': k[:2], 'c': round(float(ck[k][0]), 2), 't': round(float(ck[k][1]), 3),
            'm': {m: round(float(v), 2) for m, v in zip(namen, xs.mean(0))},
            's': {m: round(float(v), 2) for m, v in zip(namen, xs.std(0, ddof=1))},
            'j': {str(Y): [W[k][str(Y)][m] for m in MM] for Y in WETTERJAHRE if any(W[k][str(Y)][m] is not None for m in MM)},
            'e': {y: v for y, v in sorted(E[k].items()) if v is not None and int(y) in JAHRE},
        }
    ziel = f'{zielordner}/{kid}-deutschland.json'
    alt = json.load(open(ziel)) if os.path.exists(ziel) else {}
    datei = {
        'id': f'{kid}-deutschland', 'kultur': K_['kultur'], 'variante': K_['variante'], 'name': K_['name'],
        'titel': f"{K_['name']}-Ertragsschätzer Deutschland (Kreise)", 'ertrag': K_['ertrag'], 'einheit': K_['einheit'],
        'art': 'Panelmodell (eigene Auswertung), keine Fachquelle',
        'status': alt.get('status', 'ungeprüft'), 'stand': STAND,
        'herkunft': f'Gleiche Methode wie der Winterweizen-Schätzer, geschätzt über alle Kreise mit mindestens {MIN_JAHRE} '
                    'Ertragsjahren 2005–2025 (scripts/ertragsmodell-kulturen.py).',
        'quellen': [
            {'titel': 'Regionaldatenbank Deutschland, Tabelle 41241-01-03-4: Erträge ausgewählter landwirtschaftlicher Feldfrüchte, '
                      f"Kreise und krfr. Städte, Hektarerträge {K_['spalte']} 2005–2025",
             'herausgeber': 'Statistische Ämter des Bundes und der Länder', 'url': 'https://www.regionalstatistik.de/genesis/online?operation=table&code=41241-01-03-4',
             'wofuer': 'Kreiserträge', 'abgerufen': '2026-12-20'},
            {'titel': 'Gemeinden in Deutschland nach Fläche, Bevölkerung und Postleitzahl am 31.12.2025 (Gemeindeverzeichnis)',
             'herausgeber': 'Statistisches Bundesamt (Destatis)', 'url': 'https://www.destatis.de/DE/Themen/Laender-Regionen/Regionales/Gemeindeverzeichnis/_inhalt.html',
             'wofuer': 'Kreise, Bundesländer und Kreismittelpunkt', 'abgerufen': '2026-12-20'},
            {'titel': 'Climate Data Center, Tageswerte KL (historical und recent), Stationen bis 60 km um den Kreismittelpunkt (CC BY 4.0)',
             'herausgeber': 'Deutscher Wetterdienst (DWD)', 'url': DWD, 'wofuer': 'Wettermerkmale je Kreis und Jahr', 'abgerufen': '2026-12-20'},
        ],
        'annahmen': {
            'wetter': 'Kreiswetter = Mittel der DWD-Stationen bis 30 km um den Kreismittelpunkt, sonst nächste Station bis 60 km; Höhenunterschiede nicht ausgeglichen.',
            'kreistrend': f'Eigener Trend je Kreis, zum gemeinsamen Trend hin gezogen (Ridge-Gewicht {SCHRUMPF}); über 2025 hinaus fortgeschrieben.',
            'hitze': 'Hitzetag: Tageshöchsttemperatur mindestens 30 °C an der Station.',
            'feld': 'Schätzt den Kreisdurchschnitt. Boden, Sorte und Düngung des eigenen Feldes gehen nicht ein (keine belegten Zu- und Abschläge).',
        },
        'modell': out,
    }
    json.dump(datei, open(ziel, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f"{kid}: {len(K)} Kreise, {len(basis)} Kreisjahre, Trend {out['trend']}, β {out['beta']}, RMSE {out['rmseK']} / {out['rmseU']}")


if __name__ == '__main__':
    {'wetter': wetter, 'modell': modell}[sys.argv[1]](*sys.argv[2:])
