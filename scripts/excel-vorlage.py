"""Erzeugt die Excel-Datenvorlage vorlage/Kultur-Steckbriefe_Datenvorlage.xlsx.

Aufbau: Kulturen als Spalten, einheitliche Merkmale als Zeilen (für jede Kultur dieselben),
vorbefüllt mit den Werten aus data/*.json. Ein zweites Blatt mit identischem Raster enthält die Belege
(Quelle, Fundstelle, Region, Stand) je Zelle. Krankheiten/Schädlinge und Beispielsorten stehen
wegen ihrer wechselnden Anzahl in eigenen Listen. Werte, die keiner Zeile eindeutig zugeordnet werden
konnten, stehen im Blatt „Nicht zugeordnet“, damit nichts verloren geht.

Aufruf: python3 -I scripts/excel-vorlage.py data vorlage/Kultur-Steckbriefe_Daten.xlsx
(Nur nötig, um die Excel-Datei neu aus den App-Daten aufzubauen; sonst die Datei direkt bearbeiten.)
"""
import glob, json, os, re, sys
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

DATEN, ZIEL = sys.argv[1], sys.argv[2]

# ---------------------------------------------------------------- Zeilenkatalog
# (Schlüssel, Abschnitt, Merkmal, Einheit, Format-Hinweis, Zuordnungsregeln [(abschnitt, regex auf Thema)])
Z = []
def zeile(key, abschnitt, merkmal, einheit='', hinweis='', regeln=()):
    Z.append(dict(key=key, abschnitt=abschnitt, merkmal=merkmal, einheit=einheit, hinweis=hinweis, regeln=list(regeln)))

A0 = '0 Allgemein'
zeile('name', A0, 'Name', '', 'Name in der App')
zeile('latein', A0, 'Lateinischer Name')
zeile('nutzung', A0, 'Nutzungsrichtungen / Verwendung', '', 'z. B. Brotweizen, Futter, Silomais, Stärke',
      [('standortFruchtfolge', r'^Nutzung$'), ('ernteQualitaet', r'^Verw(endung|ertung)$'), ('standortFruchtfolge', r'Sommer- oder|Zwei- oder mehrzeilig')])

A1 = '1 Standort und Fruchtfolge'
zeile('boden', A1, 'Bodenansprüche', '', 'Bodenart, Bodengüte (Ackerzahl), Struktur',
      [('standortFruchtfolge', r'^Boden$|Bodenansprüche|^Boden und Klima$')])
zeile('ph', A1, 'pH-Wert (Zielbereich)', 'pH', 'Spanne, z. B. 6,0–7,0; je Bodenart eigene Zeile „Region: …“',
      [('standortFruchtfolge', r'^pH')])
zeile('klima', A1, 'Klima- und Wärmeansprüche', '°C', 'Temperaturansprüche, Keimtemperatur, Lagen',
      [('standortFruchtfolge', r'Wärmeansprüche|Temperatur und Wasser|^Klima|^Entwicklung$')])
zeile('wasser', A1, 'Wasserbedarf', 'mm', 'Bedarf in der Vegetation, kritische Phasen, Trockenheitstoleranz',
      [('standortFruchtfolge', r'Boden und Wasser|Wasser und Boden')])
zeile('frost', A1, 'Winterhärte / Frostempfindlichkeit', '°C', 'Schadgrenze als Zahl oder Spanne („−17 bis −15“)',
      [('standortFruchtfolge', r'Winterhärte|Frostempfindlichkeit')])
zeile('vf_gut', A1, 'Vorfrucht – geeignet', '', 'Kulturen mit Begründung', [('standortFruchtfolge', r'Günstige Vorfrüchte')])
zeile('vf_schlecht', A1, 'Vorfrucht – ungeeignet', '', 'Kulturen mit Begründung')
zeile('ff_gut', A1, 'Folgefrucht – geeignet', '', 'Kulturen mit Begründung')
zeile('ff_schlecht', A1, 'Folgefrucht – ungeeignet', '', 'Kulturen mit Begründung')
zeile('pause', A1, 'Anbaupause / Selbstverträglichkeit', 'Jahre', 'Mindestabstand im selben Feld',
      [('standortFruchtfolge', r'^Fruchtfolge|Weizen nach Weizen')])
zeile('ff_anteil', A1, 'Maximaler Anteil in der Fruchtfolge', '%')
zeile('vf_wert', A1, 'Vorfruchtwert / N-Nachwirkung für die Folgekultur', 'kg N/ha',
      '', [('standortFruchtfolge', r'Vorfruchtwirkung|N-Abschlag bei der Folgekultur|als Vorfrucht$'), ('zu', r'Nachwirkung für die Folgekultur')])

A2 = '2 Bodenbearbeitung'
zeile('stoppel', A2, 'Stoppelbearbeitung nach der Vorfrucht', '', '',
      [('bodenbearbeitung', r'^Stoppel|nach der Ernte|nach Maisvorfrucht|Rapsstoppeln')])
zeile('grund', A2, 'Grundbodenbearbeitung (Pflug, Mulchsaat, Direktsaat)', '', '',
      [('bodenbearbeitung', r'Grundboden|Bestellverfahren|Grünlandumbruch')])
zeile('saatbett', A2, 'Saatbett / Bodenzustand zur Saat', '', '',
      [('bodenbearbeitung', r'Saatbett|Bodenzustand zur Saat|Bodenstruktur|Dämme und Reihen|Sätechnik')])
zeile('rueckstaende', A2, 'Umgang mit Ernterückständen', '', '',
      [('bodenbearbeitung', r'Ernterückstände|Organische Substanz')])
zeile('unkraut', A2, 'Unkraut- und Ungrasvorbeugung (ackerbaulich)', '', 'ohne Pflanzenschutzmittel',
      [('bodenbearbeitung', r'Ungr|Unkraut')])
zeile('verdichtung', A2, 'Verdichtung, Staunässe, Erosionsschutz', '', '',
      [('bodenbearbeitung', r'Verdichtung|Staunässe|Winterbegrünung')])
zeile('kalk', A2, 'Kalkung und organische Dünger vor der Saat', '', '',
      [('bodenbearbeitung', r'Kalk')])

A3 = '3 Aussaat und Sortenwahl'
zeile('saatzeit', A3, 'Saatzeit / Pflanztermin', 'Datum', 'TT.MM.–TT.MM., je Region eine Zeile',
      [('aussaat', r'^Saatzeit$|Pflanztermin')])
zeile('saatstaerke', A3, 'Saatstärke / Pflanzgutmenge', 'Körner/m²', 'Spanne; abweichende Einheit dazuschreiben',
      [('aussaat', r'^Saatstärke|Pflanzgutmenge')])
zeile('bestand', A3, 'Angestrebte Bestandesdichte', 'Pflanzen bzw. Ähren/m²', '',
      [('aussaat', r'Bestandesdichte')])
zeile('saattiefe', A3, 'Saattiefe / Legetiefe', 'cm', '', [('aussaat', r'Saattiefe|Legetiefe')])
zeile('reihe', A3, 'Reihenabstand', 'cm')
zeile('tkm', A3, 'Tausendkornmasse', 'g')
zeile('bodentemp', A3, 'Mindest-Bodentemperatur zur Saat', '°C')
zeile('saatgut', A3, 'Saat- und Pflanzgut: Anforderungen', '', 'zertifiziert, Keimfähigkeit, Vorkeimen …',
      [('aussaat', r'^Saatgut$|^Pflanzgut$|Vorkeimen|Unterfußdüngung')])
zeile('sortenkrit', A3, 'Sortenwahl: wichtige Kriterien', '', 'Stichpunkte; Beispielsorten im Blatt „Beispielsorten“',
      [('aussaat', r'.')], )  # alle Sortenkriterien

A4 = '4 Nährstoffbedarf und Düngung'
zeile('n_bedarf', A4, 'N-Bedarfswert (Ausgangswert DüV, keine Düngeempfehlung)', 'kg N/ha', 'Wert und Ertragsniveau in dt/ha')
zeile('n_ertrag', A4, 'Zu-/Abschlag abweichendes Ertragsniveau', 'kg N/ha je 10 dt/ha', '', [('zu', r'Ertragsniveau')])
zeile('n_nmin', A4, 'Abschlag Nmin im Frühjahr', 'kg N/ha', '', [('zu', r'Nmin')])
zeile('n_humus', A4, 'Abschlag hoher Humusgehalt', 'kg N/ha', '', [('zu', r'Humus')])
zeile('n_org', A4, 'Abschlag organische Düngung im Vorjahr', 'kg N/ha', '', [('zu', r'Organische Düngung im Vorjahr')])
zeile('n_vf', A4, 'Abschlag Vorfrucht / Zwischenfrucht', 'kg N/ha', '', [('zu', r'Vorfrucht und Zwischenfrucht')])
zeile('n_herbst', A4, 'Stickstoff im Herbst', 'kg N/ha', 'Bedarf und Grenzen der Herbstdüngung',
      [('zu', r'Herbst'), ('naehrstoffe', r'Herbst')])
zeile('n_teilung', A4, 'Aufteilung der N-Gaben', '', 'Termine (BBCH) und Anteile',
      [('naehrstoffe', r'Aufteilung|Versorgung im Nachhinein'), ('zu', r'Praxis in')])
zeile('abfuhr_n', A4, 'Nährstoffgehalt N im Ernteprodukt', 'kg N/dt', '', [('naehrstoffe', r'Stickstoff (im Erntegut|im Korn|im Pflanz)|N-Bedarf: Stickstoff im Korn')])
zeile('abfuhr_p', A4, 'Phosphat (P₂O₅)', 'kg/dt', 'Gehalt im Ernteprodukt (Abfuhr)', [('naehrstoffe', r'Phosphat')])
zeile('abfuhr_k', A4, 'Kalium (K₂O)', 'kg/dt', 'Gehalt im Ernteprodukt (Abfuhr)', [('naehrstoffe', r'Kalium')])
zeile('abfuhr_mg', A4, 'Magnesium (MgO)', 'kg/dt', 'Gehalt im Ernteprodukt (Abfuhr)', [('naehrstoffe', r'Magnesium')])
zeile('schwefel', A4, 'Schwefel (S)', 'kg S/ha', 'Bedarf bzw. Gehalt', [('naehrstoffe', r'Schwefel')])
zeile('spuren', A4, 'Spurennährstoffe (B, Mn, Cu, Zn …)', '', '', [('naehrstoffe', r'Bor|Spuren')])
zeile('organisch', A4, 'Organische Düngung (Eignung, Zeitpunkt)', '', '', [('naehrstoffe', r'Organische Düngung|Gülle')])

A5 = '5 Entwicklung (BBCH) und Maßnahmen'
MAKRO = ['Keimung / Austrieb', 'Blattentwicklung', 'Bestockung / Seitentriebe', 'Längenwachstum / Schossen',
         'Entwicklung der Ernteorgane (Knolle, Rübe)', 'Ähren-, Rispen- bzw. Knospenschieben', 'Blüte',
         'Frucht- und Samenbildung', 'Reife', 'Absterben / Ernte']
for m, name in enumerate(MAKRO):
    zeile(f'bbch{m}_zeit', A5, f'BBCH {m}x {name}: üblicher Zeitraum', 'Datum', 'TT.MM.–TT.MM. (DWD-Phänologie)')
    zeile(f'bbch{m}_mass', A5, f'BBCH {m}x {name}: Maßnahmen', '', 'Stichpunkte; ohne Pflanzenschutzmittel und Aufwandmengen')

A6 = '6 Krankheiten und Schädlinge'
zeile('krank', A6, 'Wichtige Krankheiten', '', 'Namen; Details im Blatt „Krankheiten_Schädlinge“')
zeile('schaed', A6, 'Wichtige Schädlinge', '', 'Namen; Details im Blatt „Krankheiten_Schädlinge“')

A7 = '7 Ernte und Qualität'
zeile('erntezeit', A7, 'Erntezeitraum', 'Datum', 'TT.MM.–TT.MM.', [('ernteQualitaet', r'Erntezeitpunkt')])
zeile('erntereife', A7, 'Erntereife / Kriterium für den Erntezeitpunkt', '%', 'Kornfeuchte, TS-Gehalt …',
      [('ernteQualitaet', r'Trockensubstanz|Körnermais und CCM')])
zeile('ernteverf', A7, 'Ernteverfahren', '', '', [('ernteQualitaet', r'Ernteverfahren|Mähdrusch|Rodung|Silierung')])
zeile('ertrag', A7, 'Übliches Ertragsniveau', 'dt/ha')
zeile('lagerfeuchte', A7, 'Lagerfeuchte (höchstens)', '%', '', [('ernteQualitaet', r'Lagerfeuchte|Kornfeuchte für die Lagerung|Kornfeuchte und Lagerung')])
zeile('lagerung', A7, 'Lagerung', '', '', [('ernteQualitaet', r'^Lagerung')])
zeile('protein', A7, 'Rohproteingehalt', '%', '', [('ernteQualitaet', r'Rohprotein')])
zeile('fallzahl', A7, 'Fallzahl', 's', '', [('ernteQualitaet', r'Fallzahl')])
zeile('hlg', A7, 'Hektolitergewicht', 'kg/hl', '', [('ernteQualitaet', r'Hektoliter')])
zeile('oel', A7, 'Öl-, Stärke- bzw. Zuckergehalt', '%', '', [('ernteQualitaet', r'Ölgehalt|Erucasäure|Glucosinolate|HOLLi')])
zeile('quali_sonst', A7, 'Weitere Qualitätsmerkmale', '', 'Sedimentationswert, Sortierung, TKM, Braugerste …',
      [('ernteQualitaet', r'Qualität|Sediment|Tausendkorn|Braugerste|Futtergerste|Schälhafer|Backqualität')])
zeile('myko', A7, 'Mykotoxine, Mutterkorn, Höchstgehalte', '', '', [('ernteQualitaet', r'Mykotox|Pilzgift|Mutterkorn|Krankheiten|Erntebedingungen')])

# ---------------------------------------------------------------- Daten laden
kulturen = sorted((json.load(open(f)) for f in glob.glob(os.path.join(DATEN, '*.json')) if not f.endswith('quellen.json')),
                  key=lambda k: k.get('reihenfolge', 99))
quellen = json.load(open(os.path.join(DATEN, 'quellen.json')))
fachwert, herkunft = {}, {}
def sammle(o, name):
    if isinstance(o, dict):
        if 'wert' in o and 'quelle' in o and 'id' in o:
            fachwert[o['id']] = o; herkunft[o['id']] = name
        for v in o.values():
            sammle(v, name)
    elif isinstance(o, list):
        for v in o:
            sammle(v, name)
for k in kulturen:
    sammle(k, k['name'])

def zahl(x):
    s = f'{x:.2f}'.rstrip('0').rstrip('.').replace('.', ',')
    return s.replace('-', '−')
def wert_text(f):
    w = f['wert']
    t = {'zahl': lambda: zahl(w['zahl']), 'text': lambda: w['text'], 'keineAngabe': lambda: 'Keine Angabe',
         'spanne': lambda: (f"{zahl(w['von'])} bis {zahl(w['bis'])}" if min(w['von'], w['bis']) < 0 else f"{zahl(w['von'])}–{zahl(w['bis'])}"),
         'platzhalter': lambda: 'Platzhalter'}[w['typ']]()
    return t + (f" {f['einheit']}" if f.get('einheit') and w['typ'] in ('zahl', 'spanne') else '')
def stand(s):
    m = re.match(r'^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$', s or '')
    if not m:
        return s or ''
    j, mo, t = m.groups()
    return f'{t}.{mo}.{j}' if t else f'{mo}/{j}' if mo else j
def zeile_wert(f, mit_bez=True):
    bez = f" ({f['bezeichnung']})" if mit_bez and f.get('bezeichnung') else ''
    return f"{f['region']}{bez}: {wert_text(f)}"
def zeile_beleg(f):
    if f['id'] in FRUCHTFOLGE_IDS:
        return f"{f['quelle']} · {f['fundstelle']} · Stand {stand(f['stand'])}"
    return f"{f['region']}: {f['quelle']} · {f['fundstelle']} · Stand {stand(f['stand'])}"

ZEILEN = {z['key']: z for z in Z}
FRUCHTFOLGE_IDS = {f['id'] for k in kulturen if 'abschnitte' in k for l in ('vorfrucht', 'folgefrucht')
                   for e in ('geeignet', 'ungeeignet') for f in k['abschnitte']['standortFruchtfolge'][l][e]}
inhalt = {(z['key'], k['id']): [] for z in Z for k in kulturen}
hinweise = {}
nicht = []

def zuordnen(abschnitt, thema):
    for z in Z:
        for a, rx in z['regeln']:
            if a == abschnitt and re.search(rx, thema):
                return z['key']
    return None

for k in kulturen:
    a = k['abschnitte']; kid = k['id']
    inhalt[('name', kid)].append(('', k['name'], None))
    inhalt[('latein', kid)].append(('', k['lateinisch'], None))
    for sec in ('standortFruchtfolge', 'bodenbearbeitung', 'aussaat', 'naehrstoffe', 'ernteQualitaet'):
        s = a[sec]
        gruppen = [(sec, g) for g in s.get('angaben', [])]
        if sec == 'aussaat':
            gruppen += [('aussaat_krit', g) for g in s.get('sortenkriterien', [])]
        if sec == 'naehrstoffe':
            gruppen += [('zu', g) for g in s['nBedarf']['zuUndAbschlaege']]
        for art, g in gruppen:
            idkey = g['id'].split('.')[-1].replace('-', '_')
            key = 'sortenkrit' if art == 'aussaat_krit' else idkey if idkey in ZEILEN else zuordnen(art, g['thema'])
            for f in g['werte']:
                if key:
                    inhalt[(key, kid)].append((g['thema'], zeile_wert(f), f))
                else:
                    nicht.append((k['name'], sec, g['thema'], zeile_wert(f), zeile_beleg(f)))
    for f in a['naehrstoffe']['nBedarf']['ausgangswert']['werte']:
        inhalt[('n_bedarf', kid)].append(('', zeile_wert(f), f))
    for liste, eignung, key in (('vorfrucht', 'geeignet', 'vf_gut'), ('vorfrucht', 'ungeeignet', 'vf_schlecht'),
                                ('folgefrucht', 'geeignet', 'ff_gut'), ('folgefrucht', 'ungeeignet', 'ff_schlecht')):
        for f in a['standortFruchtfolge'][liste][eignung]:
            standard = re.match(r'^(Vor|Folge)frucht (geeignet|ungeeignet)$', f['bezeichnung'])
            # bundesweit gültig: ohne Regionskürzel, nur „Grund: Kulturen“ bzw. „Kulturen“
            inhalt[(key, kid)].append(('', (f"{f['bezeichnung']}: " if not standard else '') + wert_text(f), f))
    for st in a['bbch']['stadien']:
        m = re.match(r'(\d)', st['code'])
        if not m:
            continue
        d = m.group(1)
        inhalt[(f'bbch{d}_zeit', kid)].append(('', f"BBCH {st['code']} {st['name']}: {wert_text(st['zeitraum'])}", st['zeitraum']))
        for mm in st['massnahmen']:
            inhalt[(f'bbch{d}_mass', kid)].append(('', f"BBCH {st['code']}: {zeile_wert(mm)}", mm))
    for e in a['krankheitenSchaedlinge']['eintraege']:
        inhalt[('krank' if e['art'] == 'Krankheit' else 'schaed', kid)].append(('', e['name'], None))

# ---------------------------------------------------------------- Arbeitsmappe
wb = Workbook()
SCHRIFT = 'Arial'
f_norm = Font(name=SCHRIFT, size=10)
f_fett = Font(name=SCHRIFT, size=10, bold=True)
f_kopf = Font(name=SCHRIFT, size=10, bold=True, color='FFFFFF')
f_titel = Font(name=SCHRIFT, size=14, bold=True)
f_grau = Font(name=SCHRIFT, size=9, color='666666', italic=True)
fill_kopf = PatternFill('solid', fgColor='1F4E3D')
fill_abschnitt = PatternFill('solid', fgColor='D9EAD3')
fill_eingabe = PatternFill('solid', fgColor='FFFDE7')
fill_beispiel = PatternFill('solid', fgColor='E8F0FE')
duenn = Side(style='thin', color='C8C8C8')
rahmen = Border(left=duenn, right=duenn, top=duenn, bottom=duenn)
oben = Alignment(vertical='top', wrap_text=True)

# Blatt 1: Anleitung
ws = wb.active
ws.title = 'Anleitung'
ws.column_dimensions['A'].width = 26
ws.column_dimensions['B'].width = 100
zeilen = [
    ('Kultur-Steckbriefe – Daten', None),
    ('', None),
    ('Zweck', 'Datengrundlage der App: jede Kultur hat dieselben Merkmale. Nach dem Bearbeiten liest scripts/excel-import.py die Datei ein und schreibt daraus data/*.json (Abschnitte 1–4, BBCH-Maßnahmen, Abschnitt 7).'),
    ('Kurz schreiben', 'Stichpunkte statt Sätze. Vor- und Folgefrucht gelten bundesweit: ohne Regionskürzel, nur Kulturen, Komma-getrennt; ein Grund davor mit Doppelpunkt, z. B. „Halmbruch: Weizen, Triticale“. Beleg ohne Kürzel: „quellen-id · Fundstelle · Stand“.'),
    ('Blatt „IDs“ (ausgeblendet)', 'Verbindet jede Zeile mit ihrem Wert in der App. Beim Umstellen von Zeilen die IDs mitziehen; neue Zeilen brauchen keine ID.'),
    ('Blatt „Werte“', 'Kulturen als Spalten, Merkmale als Zeilen. Gelbe Zellen sind zum Ausfüllen. Spalten A–D (Abschnitt, Merkmal, Einheit, Hinweis) bitte nicht ändern, damit die Datei wieder eingelesen werden kann.'),
    ('Blatt „Belege“', 'Gleiches Raster wie „Werte“. Zu jeder Zeile im Werte-Feld gehört eine Zeile im Beleg-Feld, in derselben Reihenfolge.'),
    ('Blatt „Krankheiten_Schädlinge“', 'Eine Zeile je Krankheit oder Schädling und Kultur: Erreger, Erkennung, Zeitraum, Vorbeugung, Beleg.'),
    ('Blatt „Beispielsorten“', 'Eine Zeile je Sorte und Merkmal (Beschreibende Sortenliste).'),
    ('Blatt „Quellen“', 'Alle Quellen mit Kennung (Quellen-ID). In den Belegen wird nur die Kennung genannt. Neue Quellen unten anfügen.'),
    ('Blatt „Nicht zugeordnet“', 'Werte aus der App, die keiner Zeile eindeutig zugeordnet werden konnten. Bitte in die passende Zeile übernehmen oder streichen.'),
    ('Blatt „Regionen“', 'Gültige Regionskürzel.'),
    ('', None),
    ('Format eines Werts', 'Eine Zeile je Region bzw. Quelle (Zeilenumbruch in der Zelle mit Alt+Eingabe):  Region (Bezeichnung): Wert Einheit'),
    ('Format eines Belegs', 'Region: Quellen-ID · Fundstelle · Stand MM/JJJJ'),
    ('Beispiel Wert (Winterweizen, pH)', '\n'.join(t for _, t, _ in inhalt[('ph', 'winterweizen')][:2])),
    ('Beispiel Beleg (dazu)', '\n'.join(zeile_beleg(f) for _, _, f in inhalt[('ph', 'winterweizen')][:2])),
    ('', None),
    ('Regeln', '• Keine Werte ohne Beleg. Ohne Quelle: „Keine Angabe“ eintragen.\n'
               '• Widersprechen sich Quellen, beide Werte untereinander mit Region eintragen.\n'
               '• Zahlen mit Komma, Spannen mit Halbgeviertstrich (6,0–7,0); negative Spannen mit „bis“ (−17 bis −15).\n'
               '• Daten als TT.MM. bzw. TT.MM.–TT.MM.\n'
               '• N-Bedarfswert ist ein Ausgangswert nach DüV, keine Düngeempfehlung.\n'
               '• Keine Pflanzenschutzmittel und Aufwandmengen.\n'
               '• Neue oder geänderte Werte gelten als „ungeprüft“, bis sie freigegeben sind.'),
    ('', None),
    ('Vorbefüllt', f'Aus der App (data/*.json), {len(kulturen)} Kulturen. Zellen mit Kommentar enthalten einen Hinweis zur Überarbeitung (z. B. Vor- und Folgefrucht noch nicht nach geeignet/ungeeignet getrennt). Leere gelbe Zellen: noch keine Angabe in der App.'),
]
for i, (a_, b_) in enumerate(zeilen, 1):
    ws.cell(i, 1, a_).font = f_titel if i == 1 else f_fett
    if b_ is not None:
        c = ws.cell(i, 2, b_); c.font = f_norm; c.alignment = oben
        if a_.startswith('Beispiel'):
            c.fill = fill_beispiel
    ws.cell(i, 1).alignment = oben
    if b_:
        ws.row_dimensions[i].height = 13 * sum(-(-len(t) // 95) or 1 for t in b_.split('\n')) + 4

# Blätter Werte und Belege
def raster(titel, je_zelle):
    w = wb.create_sheet(titel)
    kopf = ['Abschnitt', 'Merkmal', 'Einheit', 'Hinweis / Format'] + [k['name'] for k in kulturen]
    for j, t in enumerate(kopf, 1):
        c = w.cell(1, j, t); c.font = f_kopf; c.fill = fill_kopf; c.alignment = Alignment(vertical='center', wrap_text=True); c.border = rahmen
    w.cell(2, 1, 'Kennung'); w.cell(2, 2, '(nicht ändern)')
    for j, k in enumerate(kulturen, 5):
        w.cell(2, j, k['id'])
    for j in range(1, len(kopf) + 1):
        w.cell(2, j).font = f_grau; w.cell(2, j).border = rahmen
    r = 3; letzter = None
    for z in Z:
        if z['abschnitt'] != letzter:
            for j in range(1, len(kopf) + 1):
                w.cell(r, j).fill = fill_abschnitt; w.cell(r, j).border = rahmen
            w.cell(r, 1, z['abschnitt']).font = f_fett
            letzter = z['abschnitt']; r += 1
        werte = [z['abschnitt'], z['merkmal'], z['einheit'], z['hinweis']]
        for j, v in enumerate(werte, 1):
            c = w.cell(r, j, v); c.font = f_fett if j == 2 else f_norm; c.alignment = oben; c.border = rahmen
        w.cell(r, 1).font = f_grau
        for j, k in enumerate(kulturen, 5):
            teile = inhalt[(z['key'], k['id'])]
            text = je_zelle(teile)
            c = w.cell(r, j, text or None); c.font = f_norm; c.alignment = oben; c.fill = fill_eingabe; c.border = rahmen
            if titel == 'IDs':
                w.cell(r, 1, z['key'])
            if titel == 'Werte' and (z['key'], k['id']) in hinweise:
                c.comment = Comment(hinweise[(z['key'], k['id'])], 'Vorlage')
        hoehe = max([1] + [sum(-(-len(t) // 44) or 1 for t in str(w.cell(r, j).value or '').split('\n')) for j in range(2, len(kopf) + 1)])
        w.row_dimensions[r].height = min(400, 13 * hoehe + 4)
        r += 1
    w.column_dimensions['A'].width = 14
    w.column_dimensions['B'].width = 34
    w.column_dimensions['C'].width = 12
    w.column_dimensions['D'].width = 26
    for j in range(5, len(kopf) + 1):
        w.column_dimensions[get_column_letter(j)].width = 42
    w.freeze_panes = 'E3'
    w.auto_filter.ref = f'A2:{get_column_letter(len(kopf))}{r - 1}'
    return w

raster('Werte', lambda teile: '\n'.join(t for _, t, _ in teile))
raster('Belege', lambda teile: '\n'.join(zeile_beleg(f) for _, _, f in teile if f))
# IDs: verbindet jede Zeile mit ihrem Fachwert (ausgeblendet; neue Zeilen ohne ID bekommen beim Import eine)
raster('IDs', lambda teile: '\n'.join(f['id'] for _, _, f in teile if f)).sheet_state = 'hidden'

# Krankheiten und Schädlinge
w = wb.create_sheet('Krankheiten_Schädlinge')
kopf = ['Kultur', 'Art', 'Name', 'Erreger (wiss. Name)', 'Erkennung', 'Zeitraum', 'Vorbeugung (ackerbaulich)', 'Belege']
breiten = [16, 11, 26, 26, 50, 34, 50, 50]
for j, (t, b) in enumerate(zip(kopf, breiten), 1):
    c = w.cell(1, j, t); c.font = f_kopf; c.fill = fill_kopf; c.border = rahmen
    w.column_dimensions[get_column_letter(j)].width = b
r = 2
for k in kulturen:
    for e in k['abschnitte']['krankheitenSchaedlinge']['eintraege']:
        alle = [e['erreger'], e['erkennung'], e['zeitraum']] + e['vorbeugung']
        werte = [k['name'], e['art'], e['name'], wert_text(e['erreger']), wert_text(e['erkennung']), wert_text(e['zeitraum']),
                 '\n'.join(f"{v['region']}: {wert_text(v)}" for v in e['vorbeugung']),
                 '\n'.join(dict.fromkeys(zeile_beleg(f) for f in alle))]
        for j, v in enumerate(werte, 1):
            c = w.cell(r, j, v); c.font = f_norm; c.alignment = oben; c.border = rahmen
            if j > 2:
                c.fill = fill_eingabe
        r += 1
dv = DataValidation(type='list', formula1='"Krankheit,Schädling"', allow_blank=True)
w.add_data_validation(dv); dv.add(f'B2:B{r + 200}')
w.freeze_panes = 'D2'; w.auto_filter.ref = f'A1:H{r - 1}'

# Beispielsorten
w = wb.create_sheet('Beispielsorten')
kopf = ['Kultur', 'Sorte', 'Merkmal', 'Wert', 'Beleg']
for j, (t, b) in enumerate(zip(kopf, [16, 22, 34, 30, 60]), 1):
    c = w.cell(1, j, t); c.font = f_kopf; c.fill = fill_kopf; c.border = rahmen
    w.column_dimensions[get_column_letter(j)].width = b
r = 2
for k in kulturen:
    for s in k['abschnitte']['aussaat']['beispielsorten']:
        for f in s['merkmale']:
            for j, v in enumerate([k['name'], s['name'], f['bezeichnung'], wert_text(f), zeile_beleg(f)], 1):
                c = w.cell(r, j, v); c.font = f_norm; c.alignment = oben; c.border = rahmen
                if j > 1:
                    c.fill = fill_eingabe
            r += 1
w.freeze_panes = 'C2'; w.auto_filter.ref = f'A1:E{r - 1}'

# Quellen
w = wb.create_sheet('Quellen')
kopf = ['Quellen-ID', 'Herausgeber', 'Titel', 'URL', 'Art', 'Hinweis']
for j, (t, b) in enumerate(zip(kopf, [26, 34, 60, 50, 14, 40]), 1):
    c = w.cell(1, j, t); c.font = f_kopf; c.fill = fill_kopf; c.border = rahmen
    w.column_dimensions[get_column_letter(j)].width = b
for i, q in enumerate(quellen, 2):
    for j, key in enumerate(['id', 'herausgeber', 'titel', 'url', 'art', 'hinweis'], 1):
        c = w.cell(i, j, q.get(key)); c.font = f_norm; c.alignment = oben; c.border = rahmen
w.freeze_panes = 'B2'; w.auto_filter.ref = f'A1:F{len(quellen) + 1}'

# Nicht zugeordnet
w = wb.create_sheet('Nicht zugeordnet')
kopf = ['Kultur', 'Abschnitt in der App', 'Thema in der App', 'Wert', 'Beleg']
for j, (t, b) in enumerate(zip(kopf, [16, 22, 34, 70, 60]), 1):
    c = w.cell(1, j, t); c.font = f_kopf; c.fill = fill_kopf; c.border = rahmen
    w.column_dimensions[get_column_letter(j)].width = b
for i, row in enumerate(nicht, 2):
    for j, v in enumerate(row, 1):
        c = w.cell(i, j, v); c.font = f_norm; c.alignment = oben; c.border = rahmen
if not nicht:
    w.cell(2, 1, 'Alle Werte zugeordnet.').font = f_grau

# Regionen
w = wb.create_sheet('Regionen')
REG = [('DE', 'Deutschland'), ('BW', 'Baden-Württemberg'), ('BY', 'Bayern'), ('BE', 'Berlin'), ('BB', 'Brandenburg'), ('HB', 'Bremen'),
       ('HH', 'Hamburg'), ('HE', 'Hessen'), ('MV', 'Mecklenburg-Vorpommern'), ('NI', 'Niedersachsen'), ('NW', 'Nordrhein-Westfalen'),
       ('RP', 'Rheinland-Pfalz'), ('SL', 'Saarland'), ('SN', 'Sachsen'), ('ST', 'Sachsen-Anhalt'), ('SH', 'Schleswig-Holstein'),
       ('TH', 'Thüringen'), ('INT', 'International')]
for j, t in enumerate(['Kürzel', 'Region'], 1):
    c = w.cell(1, j, t); c.font = f_kopf; c.fill = fill_kopf
for i, (a_, b_) in enumerate(REG, 2):
    w.cell(i, 1, a_).font = f_norm; w.cell(i, 2, b_).font = f_norm
w.column_dimensions['B'].width = 26

for blatt in wb.worksheets:
    blatt.sheet_view.zoomScale = 100
os.makedirs(os.path.dirname(ZIEL) or '.', exist_ok=True)
wb.save(ZIEL)
belegt = sum(1 for v in inhalt.values() if v)
print(f'{len(Z)} Merkmale × {len(kulturen)} Kulturen, {belegt} Zellen vorbefüllt, {len(nicht)} Werte nicht zugeordnet')
