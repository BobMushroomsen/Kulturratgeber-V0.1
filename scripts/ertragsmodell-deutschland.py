"""Bundesweites Ertragsmodell Winterweizen je Kreis (eigene Auswertung, keine Fachquelle).

Gleiche Methode wie das hessische Modell des Nutzers (data/ertragsmodelle/winterweizen-hessen.json):
  Ertrag = Kreisniveau + Kreistrend · (Jahr − 2015) + β · (kältester Tag Dez–Feb, Mittel Mai–Juni, Kahlfrost-Tage,
           Regen April–Juni) + γ · (Regen April–Juni)²
geschätzt über alle Kreise Deutschlands mit mindestens 8 Ertragsjahren 2005–2025.
Gegenüber dem hessischen Original zusätzlich: eigener Trend je Kreis und Regen April–Juni mit Optimum (quadratisch).
Die DWD-Bodenfeuchte (AMBAV) wurde geprüft (Unterbefehl boden, Vergleich im Unterbefehl modell), senkt den Prüffehler
aber nicht und geht deshalb nicht in die Formel ein.

Eingaben (werden mit den Unterbefehlen geholt, nicht im Repository gespeichert):
  1. Regionalstatistik, Tabelle 41241-01-03-4 (Hektarerträge je Kreis), Flatfile-CSV-Export, eine Datei je Jahresblock
     → scripts/regionalstatistik-holen.sh
  2. Destatis, Gemeindeverzeichnis „Gemeinden in Deutschland nach Fläche, Bevölkerung und Postleitzahl am 31.12.2025“
     (xlsx) → Kreisliste mit flächengewichtetem Mittelpunkt
  3. DWD Climate Data Center, Tageswerte KL (historical + recent) der Stationen im Umkreis von 60 km
  4. DWD Climate Data Center, abgeleitete Bodenfeuchte AMBAV (derived_germany/soil/daily), nur für den Vergleich

Aufruf:
  python3 -I scripts/ertragsmodell-deutschland.py kreise  GV.xlsx           arbeit/kreise.json
  python3 -I scripts/ertragsmodell-deutschland.py dwd     arbeit/kreise.json arbeit/dwd
  python3 -I scripts/ertragsmodell-deutschland.py wetter  arbeit/kreise.json arbeit/dwd arbeit/wetter.json
  python3 -I scripts/ertragsmodell-deutschland.py ertrag  arbeit/rs/*.csv    arbeit/ertrag.json
  python3 -I scripts/ertragsmodell-deutschland.py boden   arbeit/kreise.json arbeit/boden arbeit/boden.json
  python3 -I scripts/ertragsmodell-deutschland.py modell  arbeit/ertrag.json arbeit/wetter.json arbeit/kreise.json \
          data/ertragsmodelle/winterweizen-deutschland.json arbeit/boden.json
"""
import csv, datetime as dt, glob, io, json, math, os, re, statistics as S, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

DWD = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/daily/kl/'
MERKMALE = ['Tmin_Winter', 'T_MaiJuni', 'Kahlfrost_Tage', 'Regen_AprJun']
QUADRAT = 'Regen_AprJun'  # zusätzlich quadratisch (Optimum)
BODEN = 'https://opendata.dwd.de/climate_environment/CDC/derived_germany/soil/daily/'
JAHRE = range(2005, 2026)       # Erntejahre mit Kreisertrag
WETTERJAHRE = range(2005, 2027)  # Erntejahre mit Wetter (2026: Mai–Juni gemessen)
BEZUG, MIN_JAHRE, UMKREIS_MITTEL, UMKREIS_MAX = 2015, 8, 30, 60
SCHRUMPF = 20  # Ridge-Gewicht der Kreistrend-Abweichungen; in Vorwärts- und Jahr-auslassen-Prüfung am besten (5–80 getestet)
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
        iD, iT, iN, iS, iR, iX = (h.index(x) for x in ('MESS_DATUM', 'TMK', 'TNK', 'SHK_TAG', 'RSK', 'TXK'))
        f = lambda v: None if v in ('-999', '') else float(v)
        for l in zeilen[1:]:
            p = [c.strip() for c in l.split(';')]
            if len(p) >= len(h) and '20041101' <= p[iD] <= '20260731':
                daten[p[iD]] = [f(p[iT]), f(p[iN]), f(p[iS]), f(p[iR]), f(p[iX])]  # TXK für scripts/ertragsmodell-kulturen.py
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
    Schneehöhe 0 cm, Niederschlagssumme April–Juni (RSK, mm). Gültig bei ≥ 90 % Tagen. Je Kreis: Mittel der gültigen Stationen bis 30 km, sonst nächste gültige bis 60 km."""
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
            aj = tage_zwischen(dt.date(Y, 4, 1), dt.date(Y, 7, 1))
            rr = [d[x][3] for x in aj if x in d and len(d[x]) > 3 and d[x][3] is not None]
            cache[(sid, Y)] = [min(tn) if len(tn) >= 0.9 * len(w) else None,
                               S.mean(tm) if len(tm) >= 0.9 * len(s) else None,
                               float(sum(1 for a, b in kf if a <= -10 and b == 0)) if len(kf) >= 0.9 * len(w) else None,
                               sum(rr) if len(rr) >= 0.9 * len(aj) else None]
        return cache[(sid, Y)]

    out = {}
    for k in kr['kreise']:
        out[k] = {}
        for Y in WETTERJAHRE:
            werte = []
            for i in range(len(MERKMALE)):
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


def boden(kreisdatei, ordner, ziel):
    """DWD-Bodenfeuchte AMBAV unter Wintergetreide (0–60 cm, % nutzbare Feldkapazität), nur für den Modellvergleich.
    Je Station und Erntejahr: Mittel April–Juni für lehmigen Schluff (BFWL_AG) und Sand (BFWS_AG), Tage Mai–Juni mit
    BFWL < 50 % nFK, Summe April–Juni potenzielle minus reale Verdunstung (VPGFAO − VRWL_AG, mm).
    Je Kreis: Mittel der Stationen bis 30 km, sonst nächste bis 60 km."""
    kr = json.load(open(kreisdatei))
    os.makedirs(ordner, exist_ok=True)
    st = {}
    for l in holen(BODEN + 'historical/derived_germany_soil_daily_historical_stations_list.txt').decode('latin-1').splitlines()[1:]:
        p = [c.strip() for c in l.split(';')]
        if len(p) > 4 and p[0]:
            st[p[0]] = (float(p[2]), float(p[3]))

    def laden(sid):
        pfad = f'{ordner}/{sid}.json'
        if os.path.exists(pfad):
            return
        d = {}
        for teil in ('historical', 'recent'):
            try:
                z = io.TextIOWrapper(io.BytesIO(__import__('gzip').decompress(holen(f'{BODEN}{teil}/derived_germany_soil_daily_{teil}_v2_{sid}.txt.gz'))), 'latin-1').read().splitlines()
            except Exception:
                continue
            h = [c.strip() for c in z[0].split(';')]
            I = [h.index(x) for x in ('Datum', 'BFWS_AG', 'BFWL_AG', 'VRWL_AG', 'VPGFAO')]
            f = lambda v: None if v in ('-999', '', '-99.9') else float(v)
            for l in z[1:]:
                q = [c.strip() for c in l.split(';')]
                if len(q) >= len(h) - 1 and '20040901' <= q[I[0]] <= '20260731':
                    d[q[I[0]]] = [f(q[i]) for i in I[1:]]
        json.dump(d, open(pfad, 'w'), separators=(',', ':'))
    with ThreadPoolExecutor(10) as ex:
        list(ex.map(laden, sorted(st)))
    T = {sid: json.load(open(f'{ordner}/{sid}.json')) for sid in st}
    cache = {}

    def mk(sid, Y):
        if (sid, Y) not in cache:
            d = T[sid]; aj = tage_zwischen(dt.date(Y, 4, 1), dt.date(Y, 7, 1)); mj = tage_zwischen(dt.date(Y, 5, 1), dt.date(Y, 7, 1))
            v = [d[x] for x in aj if x in d and None not in d[x]]
            w = [d[x] for x in mj if x in d and None not in d[x]]
            cache[(sid, Y)] = None if len(v) < 0.9 * len(aj) else [
                S.mean(x[1] for x in v), S.mean(x[0] for x in v), float(sum(1 for x in w if x[1] < 50)), sum(x[3] - x[2] for x in v)]
        return cache[(sid, Y)]
    out = {}
    for k, v in kr['kreise'].items():
        nah = sorted((km(v['lat'], v['lon'], a, b), sid) for sid, (a, b) in st.items())
        out[k] = {}
        for Y in WETTERJAHRE:
            vals = [mk(sid, Y) for d, sid in nah if d <= UMKREIS_MITTEL and mk(sid, Y)]
            if not vals:
                vals = [x for x in [next((mk(sid, Y) for d, sid in nah if d <= UMKREIS_MAX and mk(sid, Y)), None)] if x]
            out[k][str(Y)] = [round(S.mean(x[i] for x in vals), 1) for i in range(4)] if vals else None
    json.dump(out, open(ziel, 'w'))
    print(len(st), 'Stationen; fehlend', sum(1 for k in out for x in out[k].values() if x is None))


BODEN_MERKMALE = {  # Index in boden.json → Name; Varianten für den Vergleich
    'BFWL': 0, 'BFWS': 1, 'Trockentage': 2, 'ET_Defizit': 3}


def modell(ertragsdatei, wetterdatei, kreisdatei, ziel, bodendatei=None):
    import numpy as np
    E, W, G = json.load(open(ertragsdatei)), json.load(open(wetterdatei)), json.load(open(kreisdatei))
    Bd = json.load(open(bodendatei)) if bodendatei else {}
    rows = [(k, Y, E[k][str(Y)], W[k][str(Y)]) for k in G['kreise'] for Y in JAHRE
            if E.get(k, {}).get(str(Y)) is not None and None not in W[k][str(Y)]]
    n = {}
    for r in rows:
        n[r[0]] = n.get(r[0], 0) + 1
    rows = [r for r in rows if n[r[0]] >= MIN_JAHRE]
    K = sorted({r[0] for r in rows})
    iq = MERKMALE.index(QUADRAT)
    x_ = lambda w: list(w) + [w[iq] ** 2]  # Merkmale + Quadrat des Regens

    def fit(rs, kreistrend=True, zusatz=None, ohne_regen=False):
        """Kleinste Quadrate mit Kreisniveau, gemeinsamem Trend und (optional) Kreistrend als Abweichung davon.
        Die Abweichungen werden zum gemeinsamen Trend hin gezogen (Ridge, Gewicht SCHRUMPF), damit kurze oder
        unruhige Reihen keinen extremen Trend bekommen."""
        ks = sorted({r[0] for r in rs}); ix = {k: i for i, k in enumerate(ks)}; nk = len(ks)
        zs = [zusatz(r) for r in rs] if zusatz else [[] for _ in rs]
        nx = 1 + len(MERKMALE) + 1 + len(zs[0])  # gemeinsamer Trend, Merkmale, Regen², Zusatz
        X = np.zeros((len(rs), 2 * nk + nx)); y = np.array([r[2] for r in rs])
        for i, (k, Y, v, w) in enumerate(rs):
            X[i, ix[k]] = 1; X[i, nk + ix[k]] = Y - BEZUG; X[i, 2 * nk:] = [Y - BEZUG] + x_(w) + zs[i]
        if ohne_regen:  # Regenspalten leeren → Koeffizienten 0 (wie bisheriges Modell)
            X[:, 2 * nk + 1 + iq] = 0; X[:, 2 * nk + 1 + len(MERKMALE)] = 0
        if not kreistrend:
            X[:, nk:2 * nk] = 0
        R = np.zeros((nk, X.shape[1])); R[np.arange(nk), nk + np.arange(nk)] = SCHRUMPF
        b = np.linalg.lstsq(np.vstack([X, R]), np.concatenate([y, np.zeros(nk)]), rcond=None)[0]
        t = b[2 * nk]
        return {k: (b[ix[k]], t + b[nk + ix[k]]) for k in ks}, b[2 * nk + 1:]

    def pruef(kreistrend=True, ohne_regen=False, zusatz=None, unbekannt=False, vorwaerts=False):
        """Leave-one-year-out: je Jahr ohne dieses Jahr schätzen und vorhersagen.
        vorwaerts: nur mit früheren Jahren schätzen und 2019–2025 vorhersagen (wie bei einer echten Prognose)."""
        rs = [r for r in rows if not zusatz or zusatz(r) is not None]
        fk, fu = [], []
        for Y in (range(2019, 2026) if vorwaerts else JAHRE):
            tr = [r for r in rs if (r[1] < Y if vorwaerts else r[1] != Y)]
            if len(tr) == len(rs):
                continue
            ck, bb = fit(tr, kreistrend, zusatz, ohne_regen)
            for r in (r for r in rs if r[1] == Y):
                k, _, v, w = r
                if k not in ck:
                    continue
                c, t = ck[k]; p = c + t * (Y - BEZUG)
                z = zusatz(r) if zusatz else []
                fk.append((k, v - p - bb @ np.array(x_(w) + z)))
                if unbekannt:
                    alle = [x_(q[3]) + (zusatz(q) if zusatz else []) for q in tr if q[0] == k]
                    fu.append((k, v - p - bb @ np.mean(alle, axis=0)))
        return fk, fu
    rm = lambda a: round(float(np.sqrt(np.mean(np.square([f for _, f in a])))), 3)

    ck, beta = fit(rows)
    fk, fu = pruef(unbekannt=True)
    laender = G['laender']
    rl = {L: rm([x for x in fk if x[0][:2] == L]) for L in laender if any(k[:2] == L for k, _ in fk)}
    rlu = {L: rm([x for x in fu if x[0][:2] == L]) for L in laender if any(k[:2] == L for k, _ in fu)}

    # Vergleich der Varianten (gleiche Prüfung): ohne Regen, ohne Kreistrend, mit Bodenfeuchte
    alt_rows = rows
    vergleich = []
    def variante(name, **kw):
        f, _ = pruef(**kw); v = {'variante': name, 'rmse': rm(f), 'kreisjahre': len(f)}
        if 'zusatz' not in kw:
            v['rmseVorwaerts'] = rm(pruef(vorwaerts=True, **kw)[0])
        vergleich.append(v); print(v)
    variante('Gewähltes Modell: Kreistrend (zum gemeinsamen Trend gezogen) + Regen April–Juni', kreistrend=True)
    variante('Ohne Kreistrend (gemeinsamer Trend) + Regen April–Juni', kreistrend=False)
    variante('Kreistrend, ohne Regen', ohne_regen=True)
    variante('Bisheriges Modell: gemeinsamer Trend, ohne Regen', kreistrend=False, ohne_regen=True)
    if Bd:
        b = lambda i: (lambda r: None if Bd.get(r[0], {}).get(str(r[1])) is None else [Bd[r[0]][str(r[1])][i] / 10])
        b2 = lambda i: (lambda r: None if Bd.get(r[0], {}).get(str(r[1])) is None else [Bd[r[0]][str(r[1])][i] / 10, (Bd[r[0]][str(r[1])][i] / 10) ** 2])
        variante('+ Bodenfeuchte lehmiger Schluff April–Juni (% nFK)', zusatz=b(0))
        variante('+ Bodenfeuchte lehmiger Schluff April–Juni, mit Optimum', zusatz=b2(0))
        variante('+ Bodenfeuchte Sand April–Juni, mit Optimum', zusatz=b2(1))
        variante('+ Trockentage Mai–Juni (lehmiger Schluff unter 50 % nFK)', zusatz=b(2))
        variante('+ Verdunstungsdefizit April–Juni (potenziell − real)', zusatz=b(3))
    rows = alt_rows

    namen = MERKMALE + [QUADRAT + '_q']
    out = {
        'trend': round(float(np.median([t for _, t in ck.values()])), 4), 'bezug': BEZUG, 'kreistrend': True,
        'beta': {m: float(f'{b:.6g}') for m, b in zip(namen, beta)},
        'rmseK': rm(fk), 'rmseU': rm(fu),
        'rmseLand': rl, 'rmseLandU': rlu, 'kreisjahre': len(rows), 'laender': laender,
        'vergleich': vergleich, 'kreise': {},
    }
    for k in K:
        js = [x_(W[k][str(Y)]) for Y in WETTERJAHRE if None not in W[k][str(Y)]]
        xs = np.array(js)
        out['kreise'][k] = {
            'name': G['kreise'][k]['name'], 'land': k[:2], 'c': round(float(ck[k][0]), 3), 't': round(float(ck[k][1]), 4), 'emz': None,
            'm': {m: round(float(v), 2) for m, v in zip(namen, xs.mean(0))},
            's': {m: round(float(v), 2) for m, v in zip(namen, xs.std(0, ddof=1))},
            'j': {str(Y): W[k][str(Y)] for Y in WETTERJAHRE},
            'e': {y: v for y, v in sorted(E[k].items()) if v is not None and int(y) in JAHRE},
        }
    alt = json.load(open(ziel)) if os.path.exists(ziel) else {}
    datei = {
        'id': 'winterweizen-deutschland', 'kultur': 'winterweizen',
        'titel': 'Weizen-Ertragsschätzer Deutschland (Kreise)',
        'art': 'Panelmodell (eigene Auswertung), keine Fachquelle',
        'status': alt.get('status', 'ungeprüft'), 'stand': STAND,
        'herkunft': 'Aufbauend auf dem „Weizen-Ertragsschätzer Hessen“ des Nutzers, neu geschätzt über alle Kreise mit '
                    f'mindestens {MIN_JAHRE} Ertragsjahren 2005–2025, zusätzlich mit eigenem Trend je Kreis und Regen April–Juni '
                    '(scripts/ertragsmodell-deutschland.py).',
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
            {'titel': 'Climate Data Center, abgeleitete Tageswerte Bodenfeuchte und Verdunstung (AMBAV, v2) unter Wintergetreide, 484 Stationen',
             'herausgeber': 'Deutscher Wetterdienst (DWD)', 'url': BODEN,
             'wofuer': 'Nur Modellvergleich: Bodenfeuchte senkt den Prüffehler nicht und geht nicht in die Formel ein', 'abgerufen': STAND},
            {'titel': 'Qualitätsweizenanbau unter den Bedingungen der novellierten DüV (Versuchsserie 103, 2016–2020), 2021',
             'herausgeber': 'Bayerische Landesanstalt für Landwirtschaft (LfL)', 'wofuer': '−2,5 dt/ha je 30 kg N/ha unter Bedarf'},
        ],
        'annahmen': {
            'emzS': 'Bodenzuschlag 0,269 dt/ha je Bodenpunkt aus dem hessischen Modell übertragen; nur mit eigenem Vergleichswert im Kreis.',
            'wetter': 'Kreiswetter = Mittel der Stationen bis 30 km um den Kreismittelpunkt, sonst nächste Station bis 60 km; Höhenunterschiede nicht ausgeglichen.',
            'kreistrend': f'Eigener Trend je Kreis, zum gemeinsamen Trend hin gezogen (Ridge-Gewicht {SCHRUMPF}); Kreistrends werden über 2025 hinaus fortgeschrieben.',
            'regen': 'Regen April–Juni geht mit Optimum ein (linear + quadratisch); oberhalb des Optimums sinkt der Schätzwert wieder.',
            'bodenfeuchte': 'DWD-Bodenfeuchte (AMBAV) unter Wintergetreide geprüft: Mittel April–Juni (lehmiger Schluff, Sand), Trockentage, '
                            'Verdunstungsdefizit. Keine Variante senkt den Prüffehler gegenüber Regen April–Juni, deshalb nicht in der Formel.',
        },
        'hessenOriginal': alt.get('hessenOriginal', {}),
        'modell': out,
    }
    json.dump(datei, open(ziel, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f"{len(K)} Kreise, {len(rows)} Kreisjahre, Trend {out['trend']}, β {out['beta']}, RMSE {out['rmseK']} / {out['rmseU']}")


if __name__ == '__main__':
    {'kreise': kreise, 'dwd': dwd, 'wetter': wetter, 'ertrag': ertrag, 'boden': boden, 'modell': modell}[sys.argv[1]](*sys.argv[2:])
