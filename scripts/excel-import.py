"""Liest die Excel-Datei vorlage/Kultur-Steckbriefe_Daten.xlsx und schreibt daraus die Abschnitte der Kulturdateien in data/.

Die Excel-Datei ist die Datengrundlage für Standort/Fruchtfolge, Bodenbearbeitung, Aussaat, Nährstoffe,
die Maßnahmen je BBCH-Makrostadium sowie Ernte und Qualität. Unverändert aus data/*.json übernommen werden:
Name, BBCH-Stadien (Beschreibung, Zeitraum), Krankheiten und Schädlinge, Beispielsorten.

Blätter:
  Werte   – je Zelle eine Zeile pro Angabe: „REG (Bezeichnung): Wert“ oder „REG: Wert“
  Belege  – gleiche Zeilenfolge: „REG: quellen-id · Fundstelle · Stand MM/JJJJ“
  IDs     – (ausgeblendet) gleiche Zeilenfolge: Fachwert-ID; leere Zeile = neue Angabe, ID wird vergeben
  Quellen – neue Quellen werden in data/quellen.json ergänzt

Status: Eine Angabe mit bekannter ID behält ihren Status aus data/*.json; neue Angaben sind „ungeprüft“.
Zahlen bleiben Zahlen, solange der Text in Excel unverändert ist; neue Texte der Form „12 cm“ oder „2–3 cm“
werden als Zahl bzw. Spanne gelesen, wenn die Einheit schon in den Daten vorkommt.

Aufruf: python3 -I scripts/excel-import.py vorlage/Kultur-Steckbriefe_Daten.xlsx data
"""
import glob, json, os, re, sys
import openpyxl

XLSX, DATEN = sys.argv[1], sys.argv[2]

# Zeilen-Schlüssel → Ziel in den Daten und Titel der Karte
ZIEL = {
    'nutzung': ('standortFruchtfolge', 'Nutzung'),
    'boden': ('standortFruchtfolge', 'Boden'),
    'ph': ('standortFruchtfolge', 'pH-Wert'),
    'klima': ('standortFruchtfolge', 'Klima und Wärme'),
    'wasser': ('standortFruchtfolge', 'Wasser'),
    'frost': ('standortFruchtfolge', 'Winterhärte und Frost'),
    'pause': ('standortFruchtfolge', 'Anbaupause und Selbstverträglichkeit'),
    'ff_anteil': ('standortFruchtfolge', 'Maximaler Anteil in der Fruchtfolge'),
    'vf_wert': ('standortFruchtfolge', 'Vorfruchtwert für die Folgekultur'),
    'stoppel': ('bodenbearbeitung', 'Stoppelbearbeitung'),
    'grund': ('bodenbearbeitung', 'Grundbodenbearbeitung'),
    'saatbett': ('bodenbearbeitung', 'Saatbett'),
    'rueckstaende': ('bodenbearbeitung', 'Ernterückstände'),
    'unkraut': ('bodenbearbeitung', 'Unkraut und Ungras (ackerbaulich)'),
    'verdichtung': ('bodenbearbeitung', 'Verdichtung, Staunässe, Erosion'),
    'kalk': ('bodenbearbeitung', 'Kalkung und organische Dünger vor der Saat'),
    'saatzeit': ('aussaat', 'Saatzeit'),
    'saatstaerke': ('aussaat', 'Saatstärke'),
    'bestand': ('aussaat', 'Bestandesdichte'),
    'saattiefe': ('aussaat', 'Saattiefe'),
    'reihe': ('aussaat', 'Reihenabstand'),
    'tkm': ('aussaat', 'Tausendkornmasse'),
    'bodentemp': ('aussaat', 'Bodentemperatur zur Saat'),
    'saatgut': ('aussaat', 'Saat- und Pflanzgut'),
    'sortenkrit': ('sortenkriterien', 'Wichtige Kriterien'),
    'n_bedarf': ('nBedarf', 'N-Bedarfswert'),
    'n_ertrag': ('zu', 'Abweichendes Ertragsniveau'),
    'n_nmin': ('zu', 'Verfügbarer Stickstoff im Boden (Nmin)'),
    'n_humus': ('zu', 'Hoher Humusgehalt'),
    'n_org': ('zu', 'Organische Düngung im Vorjahr'),
    'n_vf': ('zu', 'Vorfrucht und Zwischenfrucht'),
    'n_herbst': ('naehrstoffe', 'Stickstoff im Herbst'),
    'n_teilung': ('naehrstoffe', 'Aufteilung der N-Gaben'),
    'abfuhr_n': ('naehrstoffe', 'Stickstoff im Erntegut'),
    'abfuhr_p': ('naehrstoffe', 'Phosphat (P₂O₅)'),
    'abfuhr_k': ('naehrstoffe', 'Kalium (K₂O)'),
    'abfuhr_mg': ('naehrstoffe', 'Magnesium (MgO)'),
    'schwefel': ('naehrstoffe', 'Schwefel (S)'),
    'spuren': ('naehrstoffe', 'Spurennährstoffe'),
    'organisch': ('naehrstoffe', 'Organische Düngung'),
    'erntezeit': ('ernteQualitaet', 'Erntezeitraum'),
    'erntereife': ('ernteQualitaet', 'Erntereife'),
    'ernteverf': ('ernteQualitaet', 'Ernteverfahren'),
    'ertrag': ('ernteQualitaet', 'Ertragsniveau'),
    'lagerfeuchte': ('ernteQualitaet', 'Lagerfeuchte'),
    'lagerung': ('ernteQualitaet', 'Lagerung'),
    'protein': ('ernteQualitaet', 'Rohprotein'),
    'fallzahl': ('ernteQualitaet', 'Fallzahl'),
    'hlg': ('ernteQualitaet', 'Hektolitergewicht'),
    'oel': ('ernteQualitaet', 'Öl-, Stärke- bzw. Zuckergehalt'),
    'quali_sonst': ('ernteQualitaet', 'Weitere Qualitätsmerkmale'),
    'myko': ('ernteQualitaet', 'Mykotoxine und Mutterkorn'),
}
FRUCHTFOLGE = {'vf_gut': ('vorfrucht', 'geeignet'), 'vf_schlecht': ('vorfrucht', 'ungeeignet'),
               'ff_gut': ('folgefrucht', 'geeignet'), 'ff_schlecht': ('folgefrucht', 'ungeeignet')}
STANDARD_BEZ = {'vf_gut': 'Vorfrucht geeignet', 'vf_schlecht': 'Vorfrucht ungeeignet',
                'ff_gut': 'Folgefrucht geeignet', 'ff_schlecht': 'Folgefrucht ungeeignet'}
SEC_SLUG = {'standortFruchtfolge': 'standort', 'bodenbearbeitung': 'boden', 'aussaat': 'aussaat',
            'sortenkriterien': 'aussaat', 'naehrstoffe': 'naehrstoffe', 'zu': 'naehrstoffe', 'nBedarf': 'naehrstoffe',
            'ernteQualitaet': 'ernte'}

# ---------------------------------------------------------------- Hilfen
def zahl_text(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.').replace('.', ',').replace('-', '−')

def wert_text(f):
    w = f['wert']
    t = {'zahl': lambda: zahl_text(w['zahl']), 'text': lambda: w['text'], 'keineAngabe': lambda: 'Keine Angabe',
         'spanne': lambda: (f"{zahl_text(w['von'])} bis {zahl_text(w['bis'])}" if min(w['von'], w['bis']) < 0
                            else f"{zahl_text(w['von'])}–{zahl_text(w['bis'])}"),
         'platzhalter': lambda: 'Platzhalter'}[w['typ']]()
    return t + (f" {f['einheit']}" if f.get('einheit') and w['typ'] in ('zahl', 'spanne') else '')

def zeile_zerlegen(t):
    """„REG (Bezeichnung): Wert“ → (REG, Bezeichnung, Wert); Klammern in der Bezeichnung sind erlaubt."""
    t = re.sub(r'^BBCH [\d–]+: ', '', t.strip())
    m = re.match(r'^([A-Z]{2,3})', t)
    if not m:
        raise ValueError(f'Zeile ohne Regionskürzel: {t!r}')
    reg, rest = m.group(1), t[m.end():]
    if rest.startswith(': '):
        return reg, '', rest[2:].strip()
    if not rest.startswith(' ('):
        raise ValueError(f'Zeile nicht lesbar: {t!r}')
    tiefe = 0
    for i, ch in enumerate(rest[1:], 1):
        tiefe += ch == '('
        tiefe -= ch == ')'
        if tiefe == 0:
            if rest[i + 1:i + 3] != ': ':
                raise ValueError(f'Nach der Bezeichnung fehlt „: “: {t!r}')
            return reg, rest[2:i], rest[i + 3:].strip()
    raise ValueError(f'Klammer nicht geschlossen: {t!r}')

def fruchtfolge_zerlegen(t):
    """Vor-/Folgefrucht gilt bundesweit: „Kulturen“ oder „Grund: Kulturen“; ein Regionskürzel davor wird ignoriert."""
    t = re.sub(r'^[A-Z]{2,3}(?=[ :])\s*', '', t.strip())
    if t.startswith(': '):
        t = t[2:]
    if t.startswith('('):
        tiefe = 0
        for i, ch in enumerate(t):
            tiefe += ch == '('
            tiefe -= ch == ')'
            if tiefe == 0:
                if t[i + 1:i + 3] == ': ':
                    return 'DE', t[1:i], t[i + 3:].strip()
                break
    if ': ' in t:
        bez, _, text = t.partition(': ')
        return 'DE', bez.strip(), text.strip()
    return 'DE', '', t

def beleg_zerlegen(t):
    m = re.match(r'^(?:([A-Z]{2,3}): )?(.*?) · (.*) · Stand (.*)$', t.strip())
    if not m:
        raise ValueError(f'Beleg nicht lesbar: {t!r}')
    return m.group(2), m.group(3), m.group(4)

def stand_iso(s):
    s = s.strip()
    if m := re.match(r'^(\d{1,2})\.(\d{1,2})\.(\d{4})$', s):
        return f'{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}'
    if m := re.match(r'^(\d{1,2})/(\d{4})$', s):
        return f'{m.group(2)}-{int(m.group(1)):02d}'
    if re.match(r'^\d{4}(-\d{2}(-\d{2})?)?$', s):
        return s
    raise ValueError(f'Stand nicht lesbar: {s!r}')

def zahl_lesen(s):
    return float(s.replace('−', '-').replace('.', '').replace(',', '.'))

def wert_lesen(text, einheiten):
    """Zahl oder Spanne mit bekannter Einheit, sonst Text."""
    m = re.match(r'^(−?\d[\d.]*(?:,\d+)?)(?:(?:–| bis )(−?\d[\d.]*(?:,\d+)?))? (.+)$', text)
    if m and m.group(3) in einheiten:
        von = zahl_lesen(m.group(1))
        if m.group(2):
            bis = zahl_lesen(m.group(2))
            return {'typ': 'spanne', 'von': min(von, bis), 'bis': max(von, bis)}, m.group(3)
        return {'typ': 'zahl', 'zahl': von}, m.group(3)
    if text.startswith('Keine Angabe'):
        return {'typ': 'keineAngabe', 'grund': text}, None
    return {'typ': 'text', 'text': text}, None

def zeilen(zelle):
    return [x for x in str(zelle or '').split('\n') if x.strip()]

# ---------------------------------------------------------------- Daten laden
dateien = {}
for p in sorted(glob.glob(os.path.join(DATEN, '*.json'))):
    if os.path.basename(p) == 'quellen.json':
        continue
    dateien[p] = json.load(open(p, encoding='utf-8'))
quellen_pfad = os.path.join(DATEN, 'quellen.json')
quellen = json.load(open(quellen_pfad, encoding='utf-8'))
q_index = {q['id']: q for q in quellen}

alt = {}
def sammle(o):
    if isinstance(o, dict):
        if 'wert' in o and 'quelle' in o and 'id' in o:
            alt[o['id']] = o
        for v in o.values():
            sammle(v)
    elif isinstance(o, list):
        for v in o:
            sammle(v)
for k in dateien.values():
    sammle(k)
einheiten = {f['einheit'] for f in alt.values() if f.get('einheit')}

wb = openpyxl.load_workbook(XLSX)
W, B, I = wb['Werte'], wb['Belege'], wb['IDs']

# Neue Quellen aus dem Blatt „Quellen“
Q = wb['Quellen']
kopf = [c.value for c in Q[1]]
neu_q = 0
for r in range(2, Q.max_row + 1):
    z = {kopf[i]: Q.cell(r, i + 1).value for i in range(len(kopf))}
    qid = (z.get('Quellen-ID') or '').strip()
    if not qid or qid in q_index:
        continue
    url = (z.get('URL') or '').strip()
    q = {'id': qid, 'titel': z['Titel'].strip(), 'herausgeber': z['Herausgeber'].strip(), 'art': z['Art'].strip()}
    if url.startswith('http'):
        q['url'] = url
    if z.get('Hinweis'):
        q['hinweis'] = str(z['Hinweis']).strip()
    quellen.append(q); q_index[qid] = q; neu_q += 1

# ---------------------------------------------------------------- Zellen lesen
spalte = {W.cell(2, c).value: c for c in range(5, W.max_column + 1) if W.cell(2, c).value}
zeile_von = {I.cell(r, 1).value: r for r in range(3, I.max_row + 1) if I.cell(r, 1).value}
alle_ids = set()
for r in zeile_von.values():
    for c in spalte.values():
        alle_ids.update(zeilen(I.cell(r, c).value))

def fachwerte(kid, key, prefix, ids_vergeben):
    r, c = zeile_von[key], spalte[kid]
    w, b, i = zeilen(W.cell(r, c).value), zeilen(B.cell(r, c).value), zeilen(I.cell(r, c).value)
    if len(w) != len(b):
        raise ValueError(f'{kid}/{key}: {len(w)} Werte, aber {len(b)} Belege')
    i += [''] * (len(w) - len(i))
    neue_ids = []
    out = []
    for n, (wt, bt, fid) in enumerate(zip(w, b, i)):
        reg, bez, text = fruchtfolge_zerlegen(wt) if key in FRUCHTFOLGE else zeile_zerlegen(wt)
        quelle, fundstelle, stand = beleg_zerlegen(bt)
        if quelle not in q_index:
            raise ValueError(f'{kid}/{key}: Quelle „{quelle}“ fehlt im Blatt Quellen')
        fid = fid.strip()
        if not fid:
            n_id = 1
            while (fid := f"{prefix}.x.{key.replace('_', '-')}.{n_id}") in alle_ids:
                n_id += 1
            alle_ids.add(fid); ids_vergeben.append((r, c))
        neue_ids.append(fid)
        a = alt.get(fid)
        if a and wert_text(a) == text:
            wert, einheit = a['wert'], a.get('einheit')
        else:
            wert, einheit = wert_lesen(text, einheiten)
        f = {'id': fid, 'bezeichnung': bez or STANDARD_BEZ.get(key) or (a or {}).get('bezeichnung') or ZIEL.get(key, ('', key))[1],
             'wert': wert, 'einheit': einheit, 'region': reg, 'quelle': quelle, 'fundstelle': fundstelle}
        url = q_index[quelle].get('url')
        if url:
            f['url'] = url
        f['stand'] = stand_iso(stand)
        f['status'] = a['status'] if a else 'ungeprüft'
        if a and a.get('hinweis') and wert is a['wert']:
            f['hinweis'] = a['hinweis']
        out.append(f)
    if any(not x for x in i[:len(w)]):
        I.cell(r, c).value = '\n'.join(neue_ids)
    return out

nicht_zugeordnet = []
if 'Nicht zugeordnet' in wb.sheetnames:
    N = wb['Nicht zugeordnet']
    for r in range(2, N.max_row + 1):
        z = [N.cell(r, c).value for c in range(1, 5)]
        if all(z):
            nicht_zugeordnet.append(tuple(str(x).strip() for x in z))

# ---------------------------------------------------------------- Kulturen schreiben
zaehler = {'angaben': 0, 'neu': 0}
for pfad, k in dateien.items():
    kid = k['id']
    if k.get('bearbeitung') == 'in Vorbereitung' or kid not in spalte:
        continue
    a = k['abschnitte']
    prefix = a['aussaat']['angaben'][0]['id'].split('.')[0] if a['aussaat']['angaben'] else kid[:2]
    vergeben = []
    neu = {'standortFruchtfolge': [], 'bodenbearbeitung': [], 'aussaat': [], 'sortenkriterien': [],
           'naehrstoffe': [], 'zu': [], 'nBedarf': [], 'ernteQualitaet': []}
    ff = {'vorfrucht': {'geeignet': [], 'ungeeignet': []}, 'folgefrucht': {'geeignet': [], 'ungeeignet': []}}
    for key, (ziel, thema) in ZIEL.items():
        werte = fachwerte(kid, key, prefix, vergeben)
        if werte:
            neu[ziel].append({'id': f'{prefix}.{SEC_SLUG[ziel]}.{key.replace("_", "-")}', 'thema': thema, 'werte': werte})
    for key, (art, eignung) in FRUCHTFOLGE.items():
        ff[art][eignung] = fachwerte(kid, key, prefix, vergeben)

    # Werte aus dem Blatt „Nicht zugeordnet“ bleiben in ihrem bisherigen Abschnitt erhalten
    for name, sec, thema, zeile in nicht_zugeordnet:
        if name != k['name'] or sec not in neu:
            continue
        for g in a[sec].get('angaben', []):
            rest = [f for f in g['werte'] if g['thema'] == thema and
                    f"{f['region']}{' (' + f['bezeichnung'] + ')' if f.get('bezeichnung') else ''}: {wert_text(f)}" == zeile]
            if rest:
                neu[sec].append({**g, 'werte': rest})

    # Abschnitte aus Excel: nur Stichpunkte, keine Einleitungstexte
    a['standortFruchtfolge'] = {'angaben': neu['standortFruchtfolge'], **ff}
    a['bodenbearbeitung'] = {'angaben': neu['bodenbearbeitung']}
    for sec in ('aussaat', 'naehrstoffe', 'ernteQualitaet'):
        a[sec].pop('einleitung', None)
    a['aussaat']['angaben'] = neu['aussaat']
    a['aussaat']['sortenkriterien'] = neu['sortenkriterien']
    a['naehrstoffe']['angaben'] = neu['naehrstoffe']
    nb = a['naehrstoffe']['nBedarf']
    if neu['nBedarf']:
        nb['ausgangswert'] = {**neu['nBedarf'][0], 'id': nb['ausgangswert']['id']}
    nb['zuUndAbschlaege'] = neu['zu']
    a['ernteQualitaet']['angaben'] = neu['ernteQualitaet']

    # BBCH-Maßnahmen je Makrostadium
    stadien = a['bbch']['stadien']
    ort = {m['id']: st for st in stadien for m in st['massnahmen']}
    for st in stadien:
        st['massnahmen'] = []
    for d in range(10):
        key = f'bbch{d}_mass'
        if key not in zeile_von:
            continue
        passend = [st for st in stadien if int(st['code'][:2]) // 10 <= d <= int(st['code'][-2:]) // 10]
        for f in fachwerte(kid, key, prefix, vergeben):
            st = ort.get(f['id']) or (passend[0] if passend else None)
            if st is None:
                raise ValueError(f'{kid}: Maßnahme {f["id"]} – kein BBCH-Stadium {d}x vorhanden')
            st['massnahmen'].append(f)

    json.dump(k, open(pfad, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    open(pfad, 'a', encoding='utf-8').write('\n')
    zaehler['angaben'] += 1
    zaehler['neu'] += len(vergeben)

json.dump(quellen, open(quellen_pfad, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(quellen_pfad, 'a', encoding='utf-8').write('\n')
wb.save(XLSX)
print(f"{zaehler['angaben']} Kulturen geschrieben, {neu_q} neue Quellen, {zaehler['neu']} neue IDs vergeben")
