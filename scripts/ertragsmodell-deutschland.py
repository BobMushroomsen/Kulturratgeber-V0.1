"""Bundesweites Ertragsmodell Winterweizen je Kreis (eigene Auswertung, keine Fachquelle).

Gleiche Methode wie das hessische Modell des Nutzers (data/ertragsmodelle/winterweizen-hessen.json):
  Ertrag = Kreisniveau + Trend · (Jahr − 2015) + β · (kältester Tag Dez–Feb, Mittel Mai–Juni, Kahlfrost-Tage)
geschätzt über alle Kreise Deutschlands mit mindestens 8 Ertragsjahren 2005–2025.

Eingaben (werden mit den Unterbefehlen geholt, nicht im Repository gespeichert):
  1. Regionalstatistik, Tabelle 41241-01-03-4 (Hektarerträge je Kreis), Flatfile-CSV-Export, eine Datei je Jahresblock
     → scripts/regionalstatistik-holen.sh
  2. Destatis, Gemeindeverzeichnis „Gemeinden in Deutschland nach Fläche, Bevölkerung und Postleitzahl am 31.12.2025“
     (xlsx) → Kreisliste mit flächengewichtetem Mittelpunkt
  3. DWD Climate Data Center, Tageswerte KL (historical + recent) der Stationen im Umkreis von 60 km

Aufruf:
  python3 -I scripts/ertragsmodell-deutschland.py kreise  GV.xlsx           arbeit/kreise.json
  python3 -I scripts/ertragsmodell-deutschland.py dwd     arbeit/kreise.json arbeit/dwd
  python3 -I scripts/ertragsmodell-deutschland.py wetter  arbeit/kreise.json arbeit/dwd arbeit/wetter.json
  python3 -I scripts/ertragsmodell-deutschland.py ertrag  arbeit/rs/*.csv    arbeit/ertrag.json
  python3 -I scripts/ertragsmodell-deutschland.py modell  arbeit/ertrag.json arbeit/wetter.json arbeit/kreise.json \
          data/ertragsmodelle/winterweizen-deutschland.json
"""
import csv, datetime as dt, glob, io, json, math, os, re, statistics as S, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

DWD = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/'
MERKMALE = ['Tmin_Winter', 'T_MaiJuni', 'Kahlfrost_Tage']
JAHRE = range(2005, 2026)       # Erntejahre mit Kreisertrag
WETTERJAHRE = range(2005, 2027)  # Erntejahre mit Wetter (2026: Mai–Juni gemessen)
BEZUG, MIN_JAHRE, UMKREIS_MITTEL, UMKREIS_MAX = 2015, 8, 30, 60
STAND = '2026-12-20'


def holen(url, versuche=4):
    for i in range(versuche):
        try:
            return urllib.request.urlopen(url, timeout=120).read()
        except Exception:
            if i == versuche - 1:
                raise


def km(a, b, c, d):
    x = math.radians(d - b) * math.cos(math.radians((a + c) / 2))
    return 6371 * math.hypot(x, math.radians(c - a))


def kreise(xlsx, ziel):
    import openpyxl
    ws = openpyxl.load_workbook(xlsx, read_only=True).worksheets[1]
    laender, namen, summe, art = {}, {}, {}, {}
    for r in ws.iter_rows(values_only=True):
        if r[0] == '10':
            laender[r[2]] = r[7]
        elif r[0] == '40':
            namen[r[2] + r[3] + r[4]] = r[7]
            art[r[2] + r[3] + r[4]] = 'Stadt' if r[1] in ('41', '42') else 'Landkreis'
        elif r[0] == '60' and r[8] and r[14] not in (None, ''):
            k = r[2] + r[3] + r[4]
            a, lon, lat = float(r[8]), float(str(r[14]).replace(',', '.')), float(str(r[15]).replace(',', '.'))
            s = summe.setdefault(k, [0, 0, 0])
            s[0] += a; s[1] += a * lon; s[2] += a * lat
    # Gleichnamige Stadt und Landkreis im selben Land (z. B. Passau) unterscheiden
    doppelt = {(k[:2], n) for k, n in namen.items() if sum(1 for j, m in namen.items() if j[:2] == k[:2] and m == n) > 1}
    namen = {k: f'{n} ({art[k]})' if (k[:2], n) in doppelt else n for k, n in namen.items()}
    out = {k: {'name': namen[k], 'land': k[:2], 'lon': round(s[1] / s[0], 4), 'lat': round(s[2] / s[0], 4)} for k, s in summe.items() if k in namen}
    json.dump({'laender': laender, 'kreise': out}, open(ziel, 'w'), ensure_ascii=False)
    print(len(laender), 'Länder,', len(out), 'Kreise')


def stationen():
    txt = holen(DWD + 'historical/KL_Tageswerte_Beschreibung_Stationen.txt').decode('latin-1').splitlines()[2:]
    st = {}
    for l in txt:
        p = l.split()
        if len(p) >= 7:
            st[p[0]] = dict(von=int(p[1]), bis=int(p[2]), lat=float(p[4]), lon=float(p[5]))
    hist = {m.group(1): m.group(0) for m in re.finditer(r'tageswerte_KL_(\d+)_\d+_\d+_hist\.zip', holen(DWD + 'historical/').decode())}
    rec = set(re.findall(r'tageswerte_KL_(\d+)_akt\.zip', holen(DWD + 'recent/').decode()))
    return st, hist, rec


def zuordnung(kr, st, hist, rec):
    zu = {}
    for k, v in kr['kreise'].items():
        s = sorted((km(v['lat'], v['lon'], x['lat'], x['lon']), i) for i, x in st.items()
                   if x['bis'] >= 20050601 and x['von'] <= 20260101 and (i in hist or i in rec))
        zu[k] = [(i, round(d, 1)) for d, i in s if d <= UMKREIS_MAX][:10] or [(s[0][1], round(s[0][0], 1))]
    return zu


def station_tage(sid, histname, hatrec):
    daten = {}
    for url in ([DWD + 'historical/' + histname] if histname else []) + ([DWD + f'recent/tageswerte_KL_{sid}_akt.zip'] if hatrec else []):
        z = zipfile.ZipFile(io.BytesIO(holen(url)))
        zeilen = z.read([n for n in z.namelist() if n.startswith('produkt_klima_tag')][0]).decode('latin-1').splitlines()
        h = [c.strip() for c in zeilen[0].split(';')]
        iD, iT, iN, iS = (h.index(x) for x in ('MESS_DATUM', 'TMK', 'TNK', 'SHK_TAG'))
        f = lambda v: None if v in ('-999', '') else float(v)
        for l in zeilen[1:]:
            p = [c.strip() for c in l.split(';')]
            if len(p) >= len(h) and '20041101' <= p[iD] <= '20260731':
                daten[p[iD]] = [f(p[iT]), f(p[iN]), f(p[iS])]
    return daten


def dwd(kreisdatei, ordner):
    kr = json.load(open(kreisdatei))
    st, hist, rec = stationen()
    zu = zuordnung(kr, st, hist, rec)
    os.makedirs(ordner + '/tage', exist_ok=True)
    json.dump(zu, open(ordner + '/zuordnung.json', 'w'))
    ids = sorted({i for v in zu.values() for i, _ in v})

    def eine(i):
        p = f'{ordner}/tage/{i}.json'
        if not os.path.exists(p):
            json.dump(station_tage(i, hist.get(i), i in rec), open(p, 'w'), separators=(',', ':'))
    with ThreadPoolExecutor(10) as ex:
        list(ex.map(eine, ids))
    print(len(ids), 'Stationen')


def tage_zwischen(a, b):
    return [(a + dt.timedelta(i)).strftime('%Y%m%d') for i in range((b - a).days)]


def wetter(kreisdatei, ordner, ziel):
    """Je Station und Erntejahr: kältester Tag Dez–Feb (TNK), Mittel Mai–Juni (TMK), Tage Dez–Feb mit TNK ≤ −10 °C und
    Schneehöhe 0 cm. Gültig bei ≥ 90 % Tagen. Je Kreis: Mittel der gültigen Stationen bis 30 km, sonst nächste gültige bis 60 km."""
    kr = json.load(open(kreisdatei))
    zu = json.load(open(ordner + '/zuordnung.json'))
    tage = {}
    cache = {}

    def merkmale(sid, Y):
        if (sid, Y) not in cache:
            if sid not in tage:
                tage[sid] = json.load(open(f'{ordner}/tage/{sid}.json'))
            d = tage[sid]
            w = tage_zwischen(dt.date(Y - 1, 12, 1), dt.date(Y, 3, 1))
            s = tage_zwischen(dt.date(Y, 5, 1), dt.date(Y, 7, 1))
            tn = [d[x][1] for x in w if x in d and d[x][1] is not None]
            kf = [(d[x][1], d[x][2]) for x in w if x in d and d[x][1] is not None and d[x][2] is not None]
            tm = [d[x][0] for x in s if x in d and d[x][0] is not None]
            cache[(sid, Y)] = [min(tn) if len(tn) >= 0.9 * len(w) else None,
                               S.mean(tm) if len(tm) >= 0.9 * len(s) else None,
                               float(sum(1 for a, b in kf if a <= -10 and b == 0)) if len(kf) >= 0.9 * len(w) else None]
        return cache[(sid, Y)]

    out = {}
    for k in kr['kreise']:
        out[k] = {}
        for Y in WETTERJAHRE:
            werte = []
            for i in range(3):
                vs = [merkmale(s, Y)[i] for s, d in zu[k] if d <= UMKREIS_MITTEL and merkmale(s, Y)[i] is not None]
                if not vs:
                    vs = [v for v in [next((merkmale(s, Y)[i] for s, d in zu[k] if merkmale(s, Y)[i] is not None), None)] if v is not None]
                werte.append(round(S.mean(vs), 2) if vs else None)
            out[k][str(Y)] = werte
    json.dump(out, open(ziel, 'w'))
    print('fehlend:', sum(1 for k in out for v in out[k].values() for x in v if x is None))


def ertrag(*args):
    *dateien, ziel = args
    d = {}
    for f in dateien:
        for x in csv.reader(open(f, encoding='latin-1'), delimiter=';'):
            if len(x) > 13 and x[12] == 'Winterweizen' and x[5] == 'KREISE':
                try:
                    v = float(x[13].replace(',', '.'))
                except ValueError:
                    v = None  # „.“, „-“, „/“: kein Wert oder geheim
                d.setdefault(x[7], {})[x[4]] = v
    json.dump(d, open(ziel, 'w'))
    print(len(d), 'Kreise')


def modell(ertragsdatei, wetterdatei, kreisdatei, ziel):
    import numpy as np
    E, W, G = json.load(open(ertragsdatei)), json.load(open(wetterdatei)), json.load(open(kreisdatei))
    rows = [(k, Y, E[k][str(Y)], W[k][str(Y)]) for k in G['kreise'] for Y in JAHRE
            if E.get(k, {}).get(str(Y)) is not None and None not in W[k][str(Y)]]
    n = {}
    for r in rows:
        n[r[0]] = n.get(r[0], 0) + 1
    rows = [r for r in rows if n[r[0]] >= MIN_JAHRE]
    K = sorted({r[0] for r in rows})

    def fit(rs):
        ks = sorted({r[0] for r in rs}); ix = {k: i for i, k in enumerate(ks)}
        X = np.zeros((len(rs), len(ks) + 4)); y = np.array([r[2] for r in rs])
        for i, (k, Y, v, x) in enumerate(rs):
            X[i, ix[k]] = 1; X[i, len(ks)] = Y - BEZUG; X[i, len(ks) + 1:] = x
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        return {k: b[ix[k]] for k in ks}, b[len(ks)], b[len(ks) + 1:]

    c, trend, beta = fit(rows)
    fk, fu = [], []  # Leave-one-year-out: Fehler mit bekanntem und mit unbekanntem Wetter
    for Y in JAHRE:
        tr = [r for r in rows if r[1] != Y]
        if len(tr) == len(rows):
            continue
        cc, t, bb = fit(tr)
        for k, _, v, x in (r for r in rows if r[1] == Y):
            if k in cc:
                p = cc[k] + t * (Y - BEZUG)
                fk.append((k, v - p - bb @ np.array(x)))
                fu.append((k, v - p - bb @ np.mean([r[3] for r in tr if r[0] == k], axis=0)))
    rm = lambda a: round(float(np.sqrt(np.mean(np.square(a)))), 3)
    laender = G['laender']
    rl = {L: rm([f for k, f in fk if k[:2] == L]) for L in laender if any(k[:2] == L for k, _ in fk)}
    rlu = {L: rm([f for k, f in fu if k[:2] == L]) for L in laender if any(k[:2] == L for k, _ in fu)}
    out = {
        'trend': round(float(trend), 4), 'bezug': BEZUG,
        'beta': {m: round(float(b), 4) for m, b in zip(MERKMALE, beta)},
        'rmseK': rm([f for _, f in fk]), 'rmseU': rm([f for _, f in fu]),
        'rmseLand': rl, 'rmseLandU': rlu, 'kreisjahre': len(rows), 'laender': laender, 'kreise': {},
    }
    for k in K:
        xs = np.array([W[k][str(Y)] for Y in WETTERJAHRE if None not in W[k][str(Y)]])
        out['kreise'][k] = {
            'name': G['kreise'][k]['name'], 'land': k[:2], 'c': round(float(c[k]), 3), 'emz': None,
            'm': {m: round(float(v), 2) for m, v in zip(MERKMALE, xs.mean(0))},
            's': {m: round(float(v), 2) for m, v in zip(MERKMALE, xs.std(0, ddof=1))},
            'j': {str(Y): W[k][str(Y)] for Y in WETTERJAHRE},
            'e': {y: v for y, v in sorted(E[k].items()) if v is not None and int(y) in JAHRE},
        }
    alt = json.load(open(ziel)) if os.path.exists(ziel) else {}
    datei = {
        'id': 'winterweizen-deutschland', 'kultur': 'winterweizen',
        'titel': 'Weizen-Ertragsschätzer Deutschland (Kreise)',
        'art': 'Panelmodell (eigene Auswertung), keine Fachquelle',
        'status': alt.get('status', 'ungeprüft'), 'stand': STAND,
        'herkunft': 'Gleiche Methode wie der „Weizen-Ertragsschätzer Hessen“ des Nutzers, neu geschätzt über alle Kreise mit '
                    f'mindestens {MIN_JAHRE} Ertragsjahren 2005–2025 (scripts/ertragsmodell-deutschland.py).',
        'quellen': [
            {'titel': 'Regionaldatenbank Deutschland, Tabelle 41241-01-03-4: Erträge ausgewählter landwirtschaftlicher Feldfrüchte, '
                      'Kreise und krfr. Städte, Hektarerträge Winterweizen 2005–2025',
             'herausgeber': 'Statistische Ämter des Bundes und der Länder', 'url': 'https://www.regionalstatistik.de/genesis/online?operation=table&code=41241-01-03-4',
             'wofuer': 'Kreiserträge', 'abgerufen': STAND},
            {'titel': 'Gemeinden in Deutschland nach Fläche, Bevölkerung und Postleitzahl am 31.12.2025 (Gemeindeverzeichnis)',
             'herausgeber': 'Statistisches Bundesamt (Destatis)', 'url': 'https://www.destatis.de/DE/Themen/Laender-Regionen/Regionales/Gemeindeverzeichnis/_inhalt.html',
             'wofuer': 'Kreise, Bundesländer und Kreismittelpunkt (flächengewichtet aus den Gemeindemittelpunkten)', 'abgerufen': STAND},
            {'titel': 'Climate Data Center, Tageswerte KL (historical und recent), Stationen bis 60 km um den Kreismittelpunkt (CC BY 4.0)',
             'herausgeber': 'Deutscher Wetterdienst (DWD)', 'url': DWD, 'wofuer': 'Wettermerkmale je Kreis und Jahr', 'abgerufen': STAND},
            {'titel': 'Qualitätsweizenanbau unter den Bedingungen der novellierten DüV (Versuchsserie 103, 2016–2020), 2021',
             'herausgeber': 'Bayerische Landesanstalt für Landwirtschaft (LfL)', 'wofuer': '−2,5 dt/ha je 30 kg N/ha unter Bedarf'},
        ],
        'annahmen': {
            'emzS': 'Bodenzuschlag 0,269 dt/ha je Bodenpunkt aus dem hessischen Modell übertragen; nur mit eigenem Vergleichswert im Kreis.',
            'wetter': 'Kreiswetter = Mittel der Stationen bis 30 km um den Kreismittelpunkt, sonst nächste Station bis 60 km; Höhenunterschiede nicht ausgeglichen.',
        },
        'hessenOriginal': alt.get('hessenOriginal', {}),
        'modell': out,
    }
    json.dump(datei, open(ziel, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f"{len(K)} Kreise, {len(rows)} Kreisjahre, Trend {out['trend']}, β {out['beta']}, RMSE {out['rmseK']} / {out['rmseU']}")


if __name__ == '__main__':
    {'kreise': kreise, 'dwd': dwd, 'wetter': wetter, 'ertrag': ertrag, 'modell': modell}[sys.argv[1]](*sys.argv[2:])
