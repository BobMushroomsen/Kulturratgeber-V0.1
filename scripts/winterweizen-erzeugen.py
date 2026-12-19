import json, sys
# Erzeugt data/winterweizen.json. Alle Werte "ungeprüft"; nur die Nutzerin/der Nutzer setzt "geprüft".
Q = {q['id']: q for q in json.load(open(sys.argv[1]))}
ABRUF = "2026-12"  # Abrufdatum für Webseiten ohne eigenes Datum
STAND = {"duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
         "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018", "dwd-handbuch": "2015",
         "dwd-phaeno-ww": "2024", "lksh-anbautechnik": "2022-03", "ltz-fusarium-merkblatt": "2010-09-30", "ltz-lsv-ww-2026": "2026-10-09"}
P = "ww"
HW_ABRUF = "Stand = Abrufdatum; die Seite nennt kein eigenes Datum."

def fw(id, bez, wert, quelle, fund, einheit=None, region="DE", hinweis=None, url=None, stand=None):
    st = stand or STAND.get(quelle, ABRUF)
    d = {"id": f"{P}.{id}", "bezeichnung": bez, "wert": wert, "einheit": einheit, "region": region,
         "quelle": quelle, "fundstelle": fund, "url": url or Q[quelle]["url"], "stand": st, "status": "ungeprüft"}
    h = hinweis
    if st == ABRUF and not stand:
        h = (h + " " if h else "") + HW_ABRUF
    if h: d["hinweis"] = h
    return d

T = lambda s: {"typ": "text", "text": s}
Z = lambda z: {"typ": "zahl", "zahl": z}
S = lambda a, b: {"typ": "spanne", "von": a, "bis": b}
KA = lambda g: {"typ": "keineAngabe", "grund": g}

def ang(id, thema, *werte):
    return {"id": f"{P}.{id}", "thema": thema, "werte": list(werte)}

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Welche Böden, Klimabedingungen und Vorfrüchte zu Winterweizen passen.",
  "angaben": [
    ang("standort.boden", "Bodenansprüche",
        fw("standort.boden.de", "Geeignete Böden",
           T("Hohe Ansprüche an Boden und Wasserversorgung: am besten nährstoffreiche, tiefgründige Böden, deren Wasservorrat über Herbst und Winter aufgefüllt wird."),
           "dwd-handbuch", "Beschreibung der Pflanzen, Getreide (S. 92)"),
        fw("standort.boden.sh", "Geeignete Böden",
           T("Kalkhaltige, nährstoffreiche und tiefgründige Böden. Hohe Erträge ab etwa 50 Bodenpunkten; Anbau auf Grenzstandorten ab etwa 25–30 Bodenpunkten."),
           "lksh-anbautechnik", "Tabelle Anbautechnik, Zeile Boden", region="SH")),
    ang("standort.klima", "Klima und Winterhärte",
        fw("standort.klima.de", "Frostverträglichkeit ohne Schneedecke",
           Z(-20), "dwd-handbuch", "Beschreibung der Pflanzen, Getreide (S. 92)", einheit="°C",
           hinweis="Kahlfrost bis etwa −20 °C wird ohne schützende Schneedecke vertragen; lange Schneedecke und Winternässe übersteht Weizen vergleichsweise gut."),
        fw("standort.klima.bw.temp", "Optimale Temperatur während der Kornfüllung", S(19, 22), "ltz-lsv-ww-2026",
           "Kapitel 2, Saison LSV-Winterweizen 2026 (S. 8)", einheit="°C", region="BW",
           hinweis="Laut Bericht (unter Verweis auf Untersuchungen aus Frankreich) kostet jeder Tag über 25 °C in der Kornfüllung etwa 0,8 g Tausendkornmasse und 0,15 t/ha Ertrag."),
        fw("standort.klima.bw.dauer", "Dauer der Kornfüllung (Ende Ährenschieben bis Teigreife)", T("42 ± 9 Tage."),
           "ltz-lsv-ww-2026", "Kapitel 2, Saison LSV-Winterweizen 2026 (S. 8)", region="BW")),
    ang("standort.ph", "pH-Wert des Bodens",
        fw("standort.ph.sh", "Günstiger pH-Wert für Winterweizen", S(6.5, 7.0), "lksh-anbautechnik",
           "Tabelle Anbautechnik, Zeile Boden", einheit="pH", region="SH"),
        fw("standort.ph.by.sand", "Anzustrebender pH, Sand (Ackerböden ≤ 4 % Humus)", S(5.4, 5.8),
           "lfl-leitfaden-duengung", "Tabelle 5 (S. 19)", einheit="pH", region="BY",
           hinweis="Allgemeiner Zielbereich für Ackerböden, nicht speziell für Weizen."),
        fw("standort.ph.by.slsand", "Anzustrebender pH, schwach lehmiger Sand", S(5.8, 6.3),
           "lfl-leitfaden-duengung", "Tabelle 5 (S. 19)", einheit="pH", region="BY",
           hinweis="Allgemeiner Zielbereich für Ackerböden, nicht speziell für Weizen."),
        fw("standort.ph.by.lehm", "Anzustrebender pH, stark lehmiger Sand bis schluffiger Lehm", S(6.2, 6.8),
           "lfl-leitfaden-duengung", "Tabelle 5 (S. 19)", einheit="pH", region="BY",
           hinweis="6,6–6,8 gilt nur, wenn kein freier Kalk vorhanden ist (Salzsäure-Test). Allgemeiner Zielbereich für Ackerböden."),
        fw("standort.ph.by.ton", "Anzustrebender pH, toniger Lehm bis Ton", S(6.4, 7.2),
           "lfl-leitfaden-duengung", "Tabelle 5 (S. 19)", einheit="pH", region="BY",
           hinweis="6,8–7,2 gilt nur, wenn kein freier Kalk vorhanden ist (Salzsäure-Test). Allgemeiner Zielbereich für Ackerböden.")),
    ang("standort.vorfrucht", "Günstige Vorfrüchte",
        fw("standort.vorfrucht.sh", "Vorfrüchte",
           T("Gut: Blattfrüchte wie Raps, Rüben, Kartoffeln und Ackerfutter; auch Hafer ist geeignet. Nur bedingt geeignet: Sommergerste und Weizen."),
           "lksh-anbautechnik", "Tabelle Anbautechnik, Zeile Vorfrucht", region="SH")),
    ang("standort.selbstfolge", "Weizen nach Weizen (Stoppelweizen)",
        fw("standort.selbstfolge.sh", "Ertragseinbuße gegenüber Weizen nach Raps",
           T("Auf Lehmböden bis etwa 10 %, in der Marsch etwa 5–8 % weniger Ertrag."),
           "lksh-anbautechnik", "Tabelle Anbautechnik, Zeile Vorfrucht", region="SH"),
        fw("standort.selbstfolge.by", "Krankheitsrisiko bei Selbstfolge",
           T("Weizen nach Weizen erhöht das Risiko für Schwarzbeinigkeit, Halmbruch und DTR-Blattdürre. Nach einer Anbaupause der anfälligen Getreidearten sinkt das Risiko deutlich."),
           "lfl-weizenkrankheiten", "Steckbriefe Halmbruch, Schwarzbeinigkeit, DTR-Blattdürre", region="BY")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Grundbodenbearbeitung und Saatbett, mit Blick auf Ernterückstände der Vorfrucht als Infektionsquelle.",
  "angaben": [
    ang("boden.grund", "Grundbodenbearbeitung (Pflug oder Mulchsaat)",
        fw("boden.grund.de", "Pflug oder pfluglos nach Mais",
           T("Einpflügen der Maisreste senkt den Infektionsdruck für Ährenfusarium im einzelnen Jahr, ist aber für Boden- und Erosionsschutz kritisch. Bei pflugloser Bestellung ist eine konsequente Rotteförderung nötig; Direktsaat von Weizen nach Körnermais vermeiden. Auch nach dem Pflug bleiben rottefördernde Maßnahmen nötig."),
           "ltz-fusarium-merkblatt", "Abschnitte 4.2 und 4.4",
           hinweis="Länderübergreifendes Merkblatt der Pflanzenschutzdienste, bereitgestellt vom LTZ Baden-Württemberg."),
        fw("boden.grund.by", "Stroh und Bearbeitung nach der Ernte",
           T("Stroh mit scharfen Messern häckseln und gleichmäßig verteilen. Sobald der Boden es zulässt, flach bearbeiten, um die Kapillarität zu brechen und Wasser zu sparen."),
           "lfl-ww-trockenheit", "Abschnitt Strohmanagement und Bodenbearbeitung", region="BY")),
    ang("boden.rueckstaende", "Umgang mit Stoppeln und Ernterückständen",
        fw("boden.rueckstaende.by", "Ernterückstände",
           T("Stoppeln und Stroh sorgfältig einarbeiten und die Rotte beschleunigen; aufgelaufenes Ausfallgetreide beseitigen. Befallene Rückstände an der Oberfläche sind Infektionsquelle für Halmbruch, DTR, Septoria und Rostpilze."),
           "lfl-weizenkrankheiten", "Vorbeugende Bekämpfung in den Steckbriefen", region="BY")),
    ang("boden.maisvorfrucht", "Bodenbearbeitung nach Maisvorfrucht",
        fw("boden.maisvorfrucht.by", "Fusariumrisiko",
           T("Maisvorfrucht zusammen mit nicht wendender Bodenbearbeitung hat das höchste Risiko für Ährenfusarium. Eine Bearbeitung, die Maisstoppeln rasch zersetzt, senkt das Risiko."),
           "lfl-fusarium", "Abschnitt Fruchtfolge und Bodenbearbeitung", region="BY"),
        fw("boden.maisvorfrucht.tiefe", "Einmischtiefe für zerkleinertes Maisstroh (pfluglos)", S(8, 15),
           "ltz-fusarium-merkblatt", "Abschnitt 4.4 Rottefördernde Maßnahmen", einheit="cm",
           hinweis="Ziel 8–10 cm, höchstens 15 cm; vorher Maisstroh mit Häcksler oder Mulcher stark zerkleinern. Länderübergreifendes Merkblatt, bereitgestellt vom LTZ Baden-Württemberg.")),
    ang("boden.saatbett", "Saatbett",
        fw("boden.saatbett.sh", "Anforderungen an das Saatbett", T("Unten fest, oben locker."),
           "lksh-anbautechnik", "Tabelle Anbautechnik, Zeile Saatbett", region="SH")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
BSL = "bsa-bsl-getreide-2026"
def sorte(name, gruppe, werte, seite_agr="S. 114", seite_q="S. 115"):
    kid = name.lower()
    m = [fw(f"bsp.{kid}.qualitaet", "Qualitätsgruppe", T(gruppe), BSL, f"Tabelle Winterweizen, {seite_q}")]
    for key, bez, note in werte:
        fund = seite_q if key == "fallzahl" else seite_agr
        einh = "Stufe 1–9" if key == "fallzahl" else "Note 1–9"
        m.append(fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, f"Tabelle Winterweizen, {fund}", einheit=einh))
    return {"name": name, "merkmale": m}

aussaat = {
  "einleitung": "Sorte nach Verwertung und Standort wählen; Saatzeit, Saatstärke und Saattiefe hängen voneinander ab.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.sh.huegel", "Östliches Hügelland",
           T("Frühsaat 15.–25. September, Normalsaat 25. September – 10. Oktober, Spätsaat ab 15. Oktober. Saaten ab November nur nach Zuckerrüben oder Mais."),
           "lksh-anbautechnik", "Tabelle Anbautechnik, Zeile Saatzeit", region="SH"),
        fw("aussaat.saatzeit.sh.marsch", "Marsch", T("Ab etwa 25. September."),
           "lksh-anbautechnik", "Tabelle Anbautechnik, Zeile Saatzeit", region="SH"),
        fw("aussaat.saatzeit.by", "Bayern",
           T("Meist passend ist ein Termin nach der ersten Oktoberdekade. Sehr frühe Saat erhöht das Risiko für Verzwergungsviren und frühen Septoria-Befall."),
           "lfl-ww-trockenheit", "Abschnitt Saatgut", region="BY"),
        fw("aussaat.saatzeit.bw", "Baden-Württemberg",
           KA("Beim LTZ Augustenberg keine allgemeine Saatzeitempfehlung gefunden, nur Saattermine einzelner Versuchsstandorte."),
           "ltz-kulturpflanzen", "Kulturpflanzen, Weizen", region="BW"),
        fw("aussaat.saatzeit.de", "Beobachtete Bestellung (DWD-Meldungen 2015–2024)",
           T("Median 8. Oktober; die mittlere Hälfte der Meldungen lag zwischen 30. September und 15. Oktober."),
           "dwd-phaeno-ww", "Phase 10 „Bestellung“ (BBCH 00)",
           hinweis="Beobachtete Termine, keine Empfehlung. Eigene Auswertung der DWD-Rohdaten.")),
    ang("aussaat.saatstaerke", "Saatstärke",
        fw("aussaat.saatstaerke.sh.frueh", "Frühsaat", S(220, 240), "lksh-anbautechnik",
           "Tabelle Anbautechnik, Zeile Saatstärke", einheit="keimf. Körner/m²", region="SH",
           hinweis="Hybridweizen bei Frühsaat etwa 150 Körner/m²."),
        fw("aussaat.saatstaerke.sh.normal", "Normalsaat", S(260, 320), "lksh-anbautechnik",
           "Tabelle Anbautechnik, Zeile Saatstärke", einheit="keimf. Körner/m²", region="SH"),
        fw("aussaat.saatstaerke.sh.spaet", "Spätsaat", S(350, 380), "lksh-anbautechnik",
           "Tabelle Anbautechnik, Zeile Saatstärke", einheit="keimf. Körner/m²", region="SH",
           hinweis="In Einzelfällen bis 400 Körner/m²."),
        fw("aussaat.saatstaerke.by.hybrid", "Hybridweizen (Bayern)",
           T("In den bayerischen Landessortenversuchen mit 75 % der normalen Saatstärke geprüft. Niedrige Saatstärken passen nicht zu jeder Anbausituation; frühe Saat wegen Verzwergungsviren meiden."),
           "lfl-ww-praxis", "Sortenbeschreibung SU Hybingo", region="BY"),
        fw("aussaat.saatstaerke.by", "Saatstärke in Körnern/m² (Bayern)",
           KA("In den gelesenen LfL-Seiten keine Saatstärke in Körnern/m² gefunden."),
           "lfl-pflanzenbau", "Getreide, Winterweizen", einheit="keimf. Körner/m²", region="BY"),
        fw("aussaat.saatstaerke.bw", "Saatstärke in Körnern/m² (Baden-Württemberg)",
           KA("Beim LTZ Augustenberg keine allgemeine Saatstärkeempfehlung gefunden."),
           "ltz-kulturpflanzen", "Kulturpflanzen, Weizen", einheit="keimf. Körner/m²", region="BW")),
    ang("aussaat.bestandesdichte", "Angestrebte Bestandesdichte",
        fw("aussaat.bestandesdichte.by", "Ährentragende Halme", S(500, 550), "lfl-ww-trockenheit",
           "Abschnitt Bestandesdichte", einheit="ährentragende Halme", region="BY",
           hinweis="Sortenabhängig; dichtere Bestände senken die Kornzahl je Ähre. Die Quelle nennt den Flächenbezug nicht ausdrücklich.")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.sh", "Ablagetiefe", S(2, 4), "lksh-anbautechnik",
           "Tabelle Anbautechnik, Zeile Saattiefe", einheit="cm", region="SH")),
  ],
  "sortenkriterien": [
    ang("sorte.qualitaet", "Qualitätsgruppe (E, A, B, C)",
        fw("sorte.qualitaet.de", "Bedeutung der Gruppen",
           T("E = Eliteweizen, A = Qualitätsweizen, B = Brotweizen, C = sonstiger Weizen (z. B. Futter). Die Gruppe richtet sich nach Backqualitätsmerkmalen wie Fallzahl, Sedimentationswert und Volumenausbeute."),
           BSL, "Erläuterungen Backqualitätsgruppen (S. 155)")),
    ang("sorte.krankheiten", "Anfälligkeit für Krankheiten und Lager",
        fw("sorte.krankheiten.de", "Notenskala",
           T("Noten 1–9: 1 = fehlend oder sehr gering, 5 = mittel, 9 = sehr stark. Niedrige Noten sind günstig."),
           BSL, "Erläuterungen zur Notenskala")),
    ang("sorte.fallzahl", "Fallzahl und Auswuchs",
        fw("sorte.fallzahl.de", "Einstufung",
           T("Ausprägungsstufen 1–9; höhere Stufen bedeuten höhere Fallzahl. Zusätzlich beschreibt die Liste die Fallzahlstabilität in 5 Abstufungen."),
           BSL, "Erläuterungen 1.2 Fallzahl (S. 148–149)")),
    ang("sorte.ipsplus", "Resistente Sorten als Vorgabe (Baden-Württemberg)",
        fw("sorte.ipsplus.bw", "IPSplus",
           T("Der Anbau resistenter oder toleranter Sorten ist in Baden-Württemberg eine Wahlmaßnahme (A 1.2w) der landesspezifischen Vorgaben nach § 17c LLG (IPSplus). Grundlage für die Auswahl sind die Landessortenversuche."),
           "ltz-lsv-ww-2026", "Kapitel 8, Sortenwahl/IPSplus (S. 79)", region="BW")),
    ang("sorte.lsv", "Regionale Prüfung",
        fw("sorte.lsv.sh", "Landessortenversuche",
           T("Die Landwirtschaftskammer veröffentlicht Ergebnisse der Landessortenversuche und Sortenempfehlungen, getrennt nach Marsch, Hügelland und Geest."),
           "lksh-winterweizen", "Seite Winterweizen, Versuchsergebnisse", region="SH")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 – keine Sortenempfehlung. Regionale Ergebnisse der Landessortenversuche beachten.",
  "beispielsorten": [
    sorte("Axioma", "E", [("lager", "Neigung zu Lager", 4), ("mehltau", "Mehltau", 2), ("septoria", "Blattseptoria", 4),
                          ("gelbrost", "Gelbrost", 3), ("braunrost", "Braunrost", 4), ("fusarium", "Ährenfusarium", 3),
                          ("fallzahl", "Fallzahl", 8)]),
    sorte("Absint", "A", [("lager", "Neigung zu Lager", 3), ("mehltau", "Mehltau", 3), ("septoria", "Blattseptoria", 5),
                          ("gelbrost", "Gelbrost", 4), ("braunrost", "Braunrost", 4), ("fusarium", "Ährenfusarium", 4),
                          ("fallzahl", "Fallzahl", 9)]),
    sorte("Benchmark", "B", [("lager", "Neigung zu Lager", 4), ("mehltau", "Mehltau", 3), ("septoria", "Blattseptoria", 5),
                             ("gelbrost", "Gelbrost", 7), ("braunrost", "Braunrost", 5), ("fusarium", "Ährenfusarium", 5),
                             ("fallzahl", "Fallzahl", 7)]),
  ],
}

# ---------------- 4 Nährstoffe ----------------
NB_HW = "Ausgangswert bei einem Ertragsniveau von 80 dt/ha – keine Düngeempfehlung."
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
LFLB = "lfl-basisdaten"
naehr = {
  "einleitung": "Der N-Bedarfswert der Düngeverordnung ist der Ausgangspunkt der Düngebedarfsermittlung. P, K und Mg richten sich nach Bodenuntersuchung und Nährstoffabfuhr mit dem Korn, Schwefel nach Standort.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert bei 80 dt/ha",
        duev("n.bedarf.ab", "Qualitätsgruppe A, B", Z(230), "Anlage 4, Tabelle 2", hinweis=NB_HW),
        duev("n.bedarf.c", "Qualitätsgruppe C", Z(210), "Anlage 4, Tabelle 2", hinweis=NB_HW),
        duev("n.bedarf.e", "Qualitätsgruppe E", Z(260), "Anlage 4, Tabelle 2", hinweis=NB_HW)),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Aus dem Bedarfswert ergibt sich der Düngebedarf erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 10 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha insgesamt nur mit Genehmigung der zuständigen Stelle."),
            duev("n.ertrag.ab", "Mindestabschlag je 10 dt/ha Minderertrag", Z(15), "Anlage 4, Tabelle 3")),
        ang("n.nmin", "Verfügbarer Stickstoff im Boden (Nmin)",
            duev("n.nmin.de", "Abschlag", T("Der im Frühjahr gemessene oder nach Richtwerten angesetzte Nmin-Gehalt (0–90 cm) wird voll abgezogen."),
                 "§ 4 Absatz 1 Nr. 3 und Absatz 4; Anlage 4, Tabelle 1", einheit=None)),
        ang("n.humus", "Hoher Humusgehalt",
            duev("n.humus.de", "Mindestabschlag bei mehr als 4 % Humus", Z(20), "Anlage 4, Tabelle 6")),
        ang("n.organisch", "Organische Düngung im Vorjahr",
            duev("n.organisch.de", "Abschlag für Nachwirkung", Z(10), "§ 4 Absatz 1 Nr. 5", einheit="% des Gesamt-N",
                 hinweis="Bei Kompost geringere Sätze (4 % bzw. 3 %).")),
        ang("n.vorfrucht", "Vorfrucht und Zwischenfrucht (Mindestabschläge)",
            duev("n.vorfrucht.gruenland", "Grünland, Dauerbrache, Luzerne, Klee, Kleegras, Rotationsbrache mit Leguminosen", Z(20), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.raps", "Raps, Körnerleguminosen, Kohlgemüse, Feldgras, Zuckerrüben ohne Blattbergung, Rotationsbrache ohne Leguminosen", Z(10), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.getreide", "Getreide, Silo- und Körnermais, Kartoffeln, Gemüse ohne Kohl", Z(0), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.zf", "Zwischenfrüchte",
                 T("Nichtleguminosen: abgefroren 0, nicht abgefroren und im Frühjahr eingearbeitet 20, im Herbst eingearbeitet 0. Leguminosen: abgefroren 10, nicht abgefroren im Frühjahr 40, im Herbst 10. Futterleguminosen mit Nutzung 10, andere Zwischenfrüchte mit Nutzung 0 (jeweils kg N/ha)."),
                 "Anlage 4, Tabelle 7", einheit=None)),
    ],
  },
  "angaben": [
    ang("naehr.n", "N-Bedarf: Stickstoff im Korn",
        fw("naehr.n.c", "N-Gehalt Korn, Gruppe C", Z(1.81), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY"),
        fw("naehr.n.ab", "N-Gehalt Korn, Gruppe A/B", Z(2.11), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY"),
        fw("naehr.n.e", "N-Gehalt Korn, Gruppe E", Z(2.41), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY",
           hinweis="Korn mit 86 % Trockenmasse.")),
    ang("naehr.nteilung", "N-Bedarf: Aufteilung der Gaben",
        fw("naehr.nteilung.sh", "Gabenteilung",
           T("1. Gabe zu Vegetationsbeginn 35–40 %, 2. Gabe zu BBCH 30–32 35–40 %, 3. Gabe zu BBCH 39–47 20–30 % der Gesamtmenge."),
           "lksh-anbautechnik", "Tabelle Anbautechnik, Zeile N-Düngung", region="SH")),
    ang("naehr.p", "Phosphat (P₂O₅) im Korn",
        fw("naehr.p.by", "Gehalt im Korn (alle Gruppen)", Z(0.80), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY",
           hinweis="Grundlage für die Abfuhr; die Düngung richtet sich nach der Gehaltsklasse des Bodens.")),
    ang("naehr.k", "Kalium (K₂O) im Korn",
        fw("naehr.k.by", "Gehalt im Korn (alle Gruppen)", Z(0.55), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY")),
    ang("naehr.mg", "Magnesium (MgO) im Korn",
        fw("naehr.mg.by", "Gehalt im Korn (alle Gruppen)", Z(0.20), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY")),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.leicht", "Düngebedarf, leichte Böden", S(10, 30), "lfl-leitfaden-duengung", "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.mittel", "Düngebedarf, mittlere Böden", S(5, 20), "lfl-leitfaden-duengung", "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.schwer", "Düngebedarf, schwere Böden", S(0, 10), "lfl-leitfaden-duengung", "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Schwefel hat sich zusammen mit der ersten N-Gabe bewährt.")),
    ang("naehr.s.pflanze", "Schwefel: ausreichende Versorgung der Pflanze",
        fw("naehr.s.pflanze.by", "S-Gehalt in der Pflanze zu Schossbeginn bis 1-Knoten-Stadium", Z(0.30), "lfl-leitfaden-duengung",
           "Tabelle 15", einheit="% S i. TM", region="BY", hinweis="Werte über 0,30 % gelten als ausreichend.")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"
def dwd(id, phase, bbch, med, q1, q3):
    return fw(f"bbch.{id}.zeitraum", f"Beobachteter Zeitraum: {phase}",
              T(f"{phase} (BBCH {bbch}): Median {med}; mittlere Hälfte der Meldungen {q1}–{q3}" if bbch else
                f"{phase}: Median {med}; mittlere Hälfte der Meldungen {q1}–{q3}"),
              "dwd-phaeno-ww", f"Jahresmelder Winterweizen, Phase {phase}",
              hinweis="Deutschlandweite DWD-Meldungen 2015–2024, eigene Auswertung. Regional und je Jahr verschieden.")
def keinz(id, grund):
    return fw(f"bbch.{id}.zeitraum", "Beobachteter Zeitraum", KA(grund), "dwd-phaeno-ww", "Jahresmelder Winterweizen")
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Getreide, S. {seite}")
def m(id, bez, text, quelle, fund, region="DE"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Samen über Quellung und Austritt von Keimwurzel und Keimscheide bis zum Auflaufen (BBCH 09): Keimscheide durchbricht die Bodenoberfläche.", 18),
   "zeitraum": dwd("00", "Bestellung", "00", "08.10.", "30.09.", "15.10."),
   "massnahmen": [m("00.saat", "Aussaat", "Saatbett unten fest, oben locker; Ablage 2–4 cm tief.", "lksh-anbautechnik", "Tabelle Anbautechnik", "SH")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Erstes Blatt tritt aus der Keimscheide (BBCH 10); danach je ein entfaltetes Laubblatt pro Stufe bis 9 und mehr Blätter (BBCH 19).", 18),
   "zeitraum": dwd("10", "Auflaufen", "10", "21.10.", "12.10.", "29.10."),
   "massnahmen": [m("10.blattlaus", "Blattläuse im Herbst kontrollieren",
                    "Schwelle: 10 % befallene Pflanzen bei Saat bis 15. Oktober, 20 % bei Saat ab 16. Oktober. Eine Bekämpfung möglichst bei 2–3 Blättern (Virusübertragung).",
                    "isip-blattlaus", "Bekämpfungsrichtwerte Winterweizen")]},
  {"code": "20–29", "name": "Bestockung",
   "beschreibung": bb("20", "Vom ersten sichtbaren Bestockungstrieb (BBCH 21) bis zur maximalen Zahl der Bestockungstriebe (BBCH 29). Bestockung kann schon ab dem 3-Blatt-Stadium beginnen.", 19),
   "zeitraum": keinz("20", "Die DWD-Jahresmelder erfassen beim Winterweizen keine Bestockungsphase."),
   "massnahmen": [m("20.n1", "1. N-Gabe", "Zu Vegetationsbeginn etwa 35–40 % der geplanten N-Menge.", "lksh-anbautechnik", "Tabelle Anbautechnik, N-Düngung", "SH"),
                  m("20.halmbruch", "Halmbruch-Risiko verfolgen", "Das Halmbruch-Prognosemodell rechnet die Infektionsbedingungen ab BBCH 23 bis zum 2-Knoten-Stadium (BBCH 32).", "isip-halmbruch", "Modellbeschreibung")]},
  {"code": "30–39", "name": "Schossen",
   "beschreibung": bb("30", "Halme strecken sich (BBCH 30), Knoten werden sichtbar (BBCH 31–33). Mit BBCH 37 erscheint das Fahnenblatt, bei BBCH 39 ist es voll entwickelt.", 19),
   "zeitraum": dwd("30", "Beginn des Schossens", "31", "20.04.", "12.04.", "29.04."),
   "massnahmen": [m("30.n2", "2. N-Gabe", "Zu BBCH 30–32 etwa 35–40 % der geplanten N-Menge.", "lksh-anbautechnik", "Tabelle Anbautechnik, N-Düngung", "SH"),
                  m("30.halmbruch", "Halmbruch-Entscheidung", "Zum 2-Knoten-Stadium (BBCH 32): Behandlung nach Prognose nicht nötig unter 25 % Starkbefall, erwägen bei 25–40 %, empfohlen über 40 %.", "isip-halmbruch", "Handlungsempfehlungen"),
                  m("30.blatt", "Blattkrankheiten kontrollieren", "Typische Behandlungstermine gegen Blattkrankheiten liegen bei BBCH 30–31 und 37–39; ob behandelt wird, richtet sich nach Warndienst und Befall.", "lksh-anbautechnik", "Tabelle Anbautechnik, Pflanzenschutz", "SH")]},
  {"code": "41–49", "name": "Ähren-/Rispenschwellen",
   "beschreibung": bb("40", "Blattscheide des Fahnenblattes verlängert sich und schwillt an (BBCH 41–45), öffnet sich (BBCH 47); bei BBCH 49 werden Grannenspitzen sichtbar.", 20),
   "zeitraum": keinz("40", "Die DWD-Jahresmelder erfassen dieses Stadium beim Winterweizen nicht."),
   "massnahmen": [m("40.n3", "3. N-Gabe", "Zu BBCH 39–47 etwa 20–30 % der geplanten N-Menge.", "lksh-anbautechnik", "Tabelle Anbautechnik, N-Düngung", "SH")]},
  {"code": "51–59", "name": "Ährenschieben",
   "beschreibung": bb("50", "Ährenspitze tritt aus der Blattscheide (BBCH 51); bei BBCH 59 ist die Ähre vollständig sichtbar.", 20),
   "zeitraum": dwd("50", "Beginn des Ährenschiebens", "51", "28.05.", "22.05.", "02.06."),
   "massnahmen": [m("50.gallmuecke", "Weizengallmücken zählen", "Abends Mücken an den Ähren zählen. Schwelle: zu Beginn des Ährenschiebens 1 Gelbe Weizengallmücke je Ähre, zum Ende 1 Orangerote Weizengallmücke je 2 Ähren.", "lfl-getreideschaedlinge", "Steckbrief Weizengallmücken", "BY"),
                  m("50.gallmuecke.lsv", "Orangerote Weizengallmücke (zweite Angabe)", "Bei massenhaftem Auftreten am Abend Orientierungswert 1 Mücke je Pflanze; nach Blühbeginn ist eine Behandlung zwecklos.", "lfl-ww-lsv", "Abschnitt Orangerote Weizengallmücke", "BY"),
                  m("50.haehnchen", "Getreidehähnchen kontrollieren", "Eier und Junglarven auf den Fahnenblättern zählen. Schwelle für Weizen: 0,5–1,0 Eier oder Larven je Fahnenblatt.", "lfl-getreideschaedlinge", "Steckbrief Getreidehähnchen", "BY")]},
  {"code": "61–69", "name": "Blüte",
   "beschreibung": bb("60", "Erste Staubgefäße sichtbar (BBCH 61), Mitte der Blüte bei 50 % reifen Staubgefäßen (BBCH 65), Ende der Blüte (BBCH 69).", 21),
   "zeitraum": keinz("60", "Die DWD-Jahresmelder erfassen die Blüte nur bei Winterroggen, nicht bei Winterweizen."),
   "massnahmen": [m("60.fusarium", "Ährenfusarium beachten", "Infektionen sind von der Mitte des Ährenschiebens bis Ende der Blüte bei wechselfeuchter Witterung über 16 °C möglich; Warndienst beachten.", "lfl-fusarium", "Einleitung", "BY"),
                  m("60.blattlaus", "Blattläuse an Ähren zählen", "Schwelle zum Ende der Blüte: 60–80 % der Ähren befallen.", "lfl-getreideschaedlinge", "Steckbrief Blattläuse", "BY")]},
  {"code": "71–79", "name": "Kornbildung",
   "beschreibung": bb("70", "Körner wachsen von wässrigem Inhalt (BBCH 71) zur Milchreife; bei BBCH 75 haben alle Körner ihre endgültige Größe, Inhalt milchig, Körner noch grün.", 21),
   "zeitraum": dwd("70", "Beginn der Milchreife", "75", "25.06.", "18.06.", "02.07."),
   "massnahmen": [m("70.blattlaus", "Blattläuse", "Schwelle zur Milchreife: 10 Läuse je Ähre.", "lfl-getreideschaedlinge", "Steckbrief Blattläuse", "BY")]},
  {"code": "83–89", "name": "Reife",
   "beschreibung": bb("80", "Teigreife (BBCH 85): Fingernageleindruck geht zurück. Gelbreife (BBCH 87): Eindruck bleibt. Vollreife (BBCH 89): Korn hart, mit dem Daumennagel kaum zu brechen.", 22),
   "zeitraum": dwd("80", "Beginn der Gelbreife", "87", "11.07.", "05.07.", "18.07."),
   "massnahmen": [m("80.blattlaus", "Keine Blattlausbehandlung mehr", "Ab der Teigreife ist keine Blattlausbehandlung mehr notwendig.", "lfl-getreideschaedlinge", "Steckbrief Blattläuse", "BY")]},
  {"code": "92–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Totreife (BBCH 92): Korn lässt sich mit dem Daumennagel nicht mehr eindrücken. BBCH 99 bezeichnet das Erntegut.", 22),
   "zeitraum": dwd("90", "Ernte", None, "30.07.", "22.07.", "07.08."),
   "massnahmen": [m("90.stoppel", "Nach der Ernte", "Stoppeln und Stroh sorgfältig einarbeiten und Ausfallgetreide beseitigen, um Krankheitserreger für die Folgefrucht zu reduzieren.", "lfl-weizenkrankheiten", "Vorbeugende Bekämpfung", "BY")]},
]
bbch = {"einleitung": "Entwicklungsstadien nach BBCH-Skala mit beobachtetem Zeitraum (DWD) und den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen).",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
LW = "lfl-weizenkrankheiten"; LS = "lfl-getreideschaedlinge"
def eppo(code, name):
    return fw(f"ks.{code.lower()}.erreger", "Erreger (wissenschaftlicher Name)", T(name), "eppo-gd", f"Taxon {code}",
              region="INT", url=f"https://gd.eppo.int/taxon/{code}")
def ks(id, name, art, erreger, erkennung, zeitraum, vorbeugung, q=LW, fund=None):
    f = fund or f"Steckbrief {name}"
    return {"id": id, "name": name, "art": art, "erreger": erreger,
            "erkennung": fw(f"ks.{id}.erkennung", "Erkennungsmerkmale", T(erkennung), q, f, region="BY"),
            "zeitraum": fw(f"ks.{id}.zeitraum", "Zeitraum und Befallsbedingungen", T(zeitraum[0]), zeitraum[1], zeitraum[2],
                           region=zeitraum[3] if len(zeitraum) > 3 else "BY"),
            "vorbeugung": [fw(f"ks.{id}.vorbeugung.{i+1}", "Vorbeugung", T(v), q, f, region="BY") for i, v in enumerate(vorbeugung)]}

eintraege = [
  ks("septoria", "Septoria-Blattdürre", "Krankheit", eppo("SEPTTR", "Zymoseptoria tritici"),
     "Ovale, gelbgrüne bis graugrüne Flecken zuerst auf älteren Blättern, die zu unregelmäßigen abgestorbenen Flächen zusammenwachsen. In den Flecken stehen in Reihen kleine schwarze Fruchtkörper (Pyknidien), mit bloßem Auge sichtbar.",
     ("Ab dem zeitigen Frühjahr, Infektion schon im Herbst und Winter möglich (ab Tagesminimum etwa 4 °C, günstig 8–20 °C). Neue Infektionen werden erst nach 3–4 Wochen sichtbar.", LW, "Steckbrief Septoria-Blattdürre"),
     ["Keine zu engen Getreidefruchtfolgen.", "Extreme Frühsaaten vermeiden.", "Wenig anfällige Sorten wählen.", "Halme nicht übermäßig einkürzen."]),
  ks("gelbrost", "Gelbrost", "Krankheit", eppo("PUCCST", "Puccinia striiformis"),
     "Gelborange Pusteln, die streifenförmig zwischen den Blattadern liegen, später auch auf Blattscheiden und Ähren. Blätter vergilben erst streifig, dann ganz. Tritt anfangs nesterweise auf. Ähnliche Streifen kann Fraß des Getreidehähnchens verursachen.",
     ("Frühjahr und Frühsommer bei feuchtkühler Witterung (günstig 7–15 °C, über 20–25 °C gehemmt). Risiko steigt nach mildem Winter und Gelbrost in der Region im Vorjahr.", LW, "Steckbrief Gelbrost"),
     ["Ausfallgetreide beseitigen.", "Resistente Sorten wählen.", "Keine frühe Saat.", "Winter- und Sommerweizen räumlich trennen.", "N-Düngung nicht überhöhen."]),
  ks("braunrost", "Braunrost", "Krankheit", eppo("PUCCRT", "Puccinia triticina"),
     "Ovale, rostbraune Pusteln mit pulvrigem Inhalt, verstreut oder in Nestern, vor allem auf der Blattoberseite. Kurz vor der Reife schwarze, von der Blatthaut bedeckte Sporenlager.",
     ("Wegen höherer Wärmeansprüche meist spät, oft erst nach dem Ährenschieben; warme Nächte (15–20 °C) mit kurzer Blattnässe fördern die Ausbreitung.", LW, "Steckbrief Braunrost"),
     ["Ausfallgetreide großräumig beseitigen.", "Wenig anfällige, auch frühreife Sorten wählen.", "Winterweizen nicht zu früh säen.", "Keine überhöhte und keine reifeverzögernde späte N-Düngung."]),
  ks("mehltau", "Echter Mehltau", "Krankheit", eppo("ERYSGT", "Blumeria graminis f. sp. tritici"),
     "Weiße, watteartige Pusteln auf den Blättern, später schmutziggraue, abwischbare Beläge mit kleinen schwarzen Fruchtkörpern. Befallene Stellen vergilben. Auf Ähren beginnt die Verbräunung an den Spelzenkanten.",
     ("Warme Witterung (günstig 15–22 °C) bei unterschiedlicher Luftfeuchte, ohne starke Niederschläge; mastige, stark mit N versorgte Bestände.", LW, "Steckbrief Mehltau"),
     ["Strohreste und Ausfallgetreide beseitigen.", "Wenig anfällige Sorten wählen.", "Winterweizen nicht zu früh bestellen.", "N-Düngung nicht überhöhen."]),
  ks("dtr", "DTR-Blattdürre", "Krankheit", eppo("PYRNTR", "Pyrenophora tritici-repentis"),
     "Erst kleine, ovale gelbbraune Flecken mit dunklem Punkt in der Mitte, später längliche abgestorbene Flächen mit deutlichem gelbem Hof. Die Blattdürre schreitet von der Blattspitze her fort; Blattachseln bleiben lange gesund.",
     ("Bei warmer Witterung (Optimum um 25 °C) mit kurzer Taunässe und gelegentlichem Regen; Infektionsquelle sind Weizenstoppeln an der Oberfläche.", LW, "Steckbrief DTR-Blattdürre"),
     ["Ernterückstände gut einarbeiten.", "Kein Weizen nach Weizen.", "Wenig anfällige Sorten wählen.", "Quecken bekämpfen."]),
  ks("fusarium", "Ährenfusarium", "Krankheit", eppo("GIBBZE", "Fusarium graminearum"),
     "Einzelne Ährchen oder der obere Ährenteil bleichen an der noch grünen Ähre vorzeitig aus; auf Spelzen und Körnern rosafarbener Pilzbelag. Folgen sind Schmachtkorn und Mykotoxine wie DON. Bei spätem Befall oft kaum sichtbar.",
     ("Von der Mitte des Ährenschiebens bis Ende der Blüte bei wechselfeuchter Witterung über 16 °C. Wichtigste Infektionsquelle sind Maisstoppeln an der Bodenoberfläche.", "lfl-fusarium", "Einleitung"),
     ["Keine zu engen Getreide- und Maisfruchtfolgen.", "Ernterückstände gut zerkleinern und einarbeiten, vor allem nach Mais.", "Keine starke Halmverkürzung.", "Ausgeglichene Nährstoffversorgung.", "Wenig anfällige Sorten wählen."],
     fund="Steckbrief Partielle Taubährigkeit"),
  ks("halmbruch", "Halmbruch", "Krankheit", eppo("PSDCHE", "Oculimacula yallundae (Synonym: Pseudocercosporella herpotrichoides)"),
     "Ende der Bestockung scharf begrenzte, glasig-braune Flecken auf den Blattscheiden am Boden. Zur Milchreife augenförmige Verbräunungen an der Halmbasis, Vermorschung, umknickende Halme und vorzeitig weiße Ähren.",
     ("Flecken ab Ende der Bestockung, Halmbasis-Schäden zur Milchreife. Gefördert durch lang anhaltend feuchtkühle Witterung (4–13 °C), vor allem im April und Mai.", LW, "Steckbrief Halmbruchkrankheit"),
     ["Stoppeln sorgfältig einarbeiten und die Rotte fördern.", "Nicht zu früh, zu dicht und zu tief säen.", "Wenig anfällige Sorten wählen.", "Mindestens zwei Jahre Anbaupause für Weizen und Triticale senkt das Risiko deutlich."],
     fund="Steckbrief Halmbruchkrankheit"),
  ks("schwarzbeinigkeit", "Schwarzbeinigkeit", "Krankheit", eppo("GAEUGT", "Gaeumannomyces tritici"),
     "Wurzeln verbräunen ab dem Frühjahr, später ist ein großer Teil des Wurzelwerks schwarz und morsch, ebenso Halmbasis und untere Blattscheiden. Pflanzen bleiben klein und reifen vorzeitig mit weißen, schlecht gefüllten Ähren ab.",
     ("Symptome ab dem Frühjahr, deutlich zur Abreife. Gefördert durch Weizen nach Getreide, Frühsaat, leichte neutrale bis alkalische Böden und Bodentemperaturen über 15 °C mit Feuchtigkeit.", LW, "Steckbrief Schwarzbeinigkeit"),
     ["Weizen erst nach mindestens einjähriger Pause anfälliger Getreidearten.", "Quecken und Ausfallgetreide bekämpfen.", "Bodenverdichtungen vermeiden.", "Nicht zu früh und zu dicht säen."]),
  ks("blattlaeuse", "Blattläuse und Gelbverzwergungsvirus", "Schädling",
     fw("ks.blattlaeuse.erreger", "Arten", T("Sitobion avenae, Metopolophium dirhodum, Rhopalosiphum padi; Virus: Barley yellow dwarf virus (BYDV)"),
        LS, "Steckbrief Blattläuse", region="BY"),
     "Große Getreideblattlaus grün bis rötlich mit schwarzen Hinterleibsröhren, an Fahnenblatt und Ähre. Nach Virusinfektion im Herbst vergilben ältere Blätter, Pflanzen bleiben zwergig; nach Frühjahrsinfektion färbt sich das Fahnenblatt von der Spitze her rot oder gelb, oft in Nestern und am Feldrand.",
     ("Im Herbst als Virusüberträger an der jungen Saat; im Sommer Zuflug von Mitte Mai bis Ende Juni, Vermehrung bei 15–25 °C und trockenem Wetter.", LS, "Steckbrief Blattläuse"),
     ["Ausfallgetreide im Herbst früh beseitigen.", "In Befallslagen keine Frühsaat.", "Hohe, reifeverzögernde N-Gaben vermeiden.", "Nützlinge schonen."],
     q=LS, fund="Steckbrief Blattläuse"),
  ks("getreidehaehnchen", "Getreidehähnchen", "Schädling",
     fw("ks.getreidehaehnchen.erreger", "Arten", T("Oulema melanopus (Rothalsiges), Oulema lichenis (Blaues Getreidehähnchen)"),
        LS, "Steckbrief Getreidehähnchen", region="BY"),
     "Käfer 4–6 mm, metallisch blau, beim Rothalsigen Halsschild und Beine rötlich; sie fressen Streifen in die Blätter. Die gelblichen Larven mit Schleimhülle schaben Fenster in die Blätter, nur die untere Blatthaut bleibt.",
     ("Käfer ab Anfang Mai bei über 12 °C; Larvenfraß dauert 2–3 Wochen. Warmes, trockenes Wetter fördert die Vermehrung.", LS, "Steckbrief Getreidehähnchen"),
     [], q=LS, fund="Steckbrief Getreidehähnchen"),
  ks("gallmuecken", "Weizengallmücken", "Schädling",
     fw("ks.gallmuecken.erreger", "Arten", T("Contarinia tritici (Gelbe), Sitodiplosis mosellana (Orangerote Weizengallmücke)"),
        LS, "Steckbrief Weizengallmücken", region="BY"),
     "Zur Kornbildung saugen gelbe bzw. orangerote, etwa 2,5 mm große Larven an den Kornanlagen. Die Spelzen sind an der Basis gebräunt, einzelne Körner verkümmern oder sind missgebildet.",
     ("Eiablage während des Ährenschiebens an windstillen Abenden ab etwa 15 °C. Wirtschaftlich nur in einzelnen Gebieten und Jahren bedeutend.", LS, "Steckbrief Weizengallmücken"),
     ["Weite Fruchtfolge.", "Wenig anfällige Sorten wählen."], q=LS, fund="Steckbrief Weizengallmücken"),
]
eintraege[10]["vorbeugung"].append(fw("ks.gallmuecken.vorbeugung.3", "Vorbeugung",
    T("Gegen die Orangerote Weizengallmücke gibt es resistente Sorten (in Bayern geprüft); gegen die Gelbe Weizengallmücke derzeit nicht."),
    "lfl-ww-lsv", "Abschnitt Orangerote Weizengallmücke", region="BY"))
eintraege[5]["erreger"]["hinweis"] = "Wichtige Art; Ährenfusariosen werden von mehreren Fusarium-Arten verursacht (LfL Bayern, Ährenfusariosen in Weizen)."
# Getreidehähnchen: keine vorbeugenden Maßnahmen in der Quelle
eintraege[9]["vorbeugung"] = [fw("ks.getreidehaehnchen.vorbeugung.1", "Vorbeugung",
    KA("Die gelesene Quelle nennt keine vorbeugenden Maßnahmen, nur Kontrolle und Schwellenwert."), LS, "Steckbrief Getreidehähnchen", region="BY")]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Erntezeitpunkt und die Qualitätsmerkmale, nach denen Weizen beschrieben und vermarktet wird.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt",
        fw("ernte.zeitpunkt.de", "Beobachteter Erntetermin (DWD 2015–2024)",
           T("Median 30. Juli; die mittlere Hälfte der Meldungen lag zwischen 22. Juli und 7. August."), "dwd-phaeno-ww", "Phase Ernte",
           hinweis="Beobachtete Termine, eigene Auswertung; regional und je Jahr verschieden."),
        fw("ernte.reife.de", "Reifestadien", T("Gelbreife BBCH 87, Vollreife BBCH 89 (Korn hart), Totreife BBCH 92."), BB, "Getreide, S. 22")),
    ang("ernte.kornfeuchte", "Kornfeuchte für die Lagerung",
        fw("ernte.kornfeuchte.de", "Maximale Kornfeuchte für die Lagerung",
           KA("In den gelesenen Quellen keine Angabe gefunden."), "lksh-winterweizen", "Seite Winterweizen", einheit="%", region="SH")),
    ang("ernte.protein", "Rohproteingehalt",
        fw("ernte.protein.bsl", "Rolle in der Sortenbeschreibung",
           T("Rohprotein ist seit 2019 kein Kriterium mehr für die Einstufung in die Qualitätsgruppen, wird aber weiter beschrieben und ist für Handel und Export wichtig."),
           BSL, "Erläuterungen 1.3 Rohproteingehalt (S. 149, 156)"),
        fw("ernte.protein.by.c", "Bezugswert Gruppe C", Z(12), LFLB, "Tabelle 1a", einheit="% i. TM", region="BY",
           hinweis="Bezugswert für die Berechnung der Nährstoffabfuhr, keine Qualitätsanforderung."),
        fw("ernte.protein.by.ab", "Bezugswert Gruppe A/B", Z(14), LFLB, "Tabelle 1a", einheit="% i. TM", region="BY"),
        fw("ernte.protein.by.e", "Bezugswert Gruppe E", Z(16), LFLB, "Tabelle 1a", einheit="% i. TM", region="BY"),
        fw("ernte.protein.by.markt", "Vermarktung in Bayern",
           T("Für Qualitätsweizen gilt im Handel meist ein Rohproteingehalt von 13 %, für Eliteweizen meist mindestens 14 % als Voraussetzung."),
           "lfl-ww-praxis", "Abschnitte Produktionsziel Eliteweizen und Qualitätsweizen", region="BY")),
    ang("ernte.bedingungen", "Erntebedingungen und Mykotoxine",
        fw("ernte.bedingungen.de", "Kornfeuchte bei der Ernte", T("Lager und schlechte Erntebedingungen, etwa eine Kornfeuchte über 18 %, fördern Fusarium und die Bildung von Mykotoxinen. Auf Vorreinigung und Lagerbedingungen achten."),
           "ltz-fusarium-merkblatt", "Abschnitt 4.6 Weitere Einflussfaktoren",
           hinweis="Länderübergreifendes Merkblatt, bereitgestellt vom LTZ Baden-Württemberg. Kein Grenzwert für die Lagerung.")),
    ang("ernte.fallzahl", "Fallzahl",
        fw("ernte.fallzahl.gruppen", "Mindest-Ausprägungsstufe je Qualitätsgruppe", T("E: Stufe 6, A: Stufe 5, B: Stufe 4."), BSL, "Anforderungen Backqualitätsgruppen (S. 155)"),
        fw("ernte.fallzahl.stufe5", "Stufe 5 entspricht", S(271, 300), BSL, "Stufenbeispiel (S. 156)", einheit="s")),
    ang("ernte.sedi", "Sedimentationswert",
        fw("ernte.sedi.gruppen", "Mindest-Ausprägungsstufe je Qualitätsgruppe", T("E: Stufe 7, A: Stufe 5, B: Stufe 3."), BSL, "Anforderungen Backqualitätsgruppen (S. 155)"),
        fw("ernte.sedi.stufe5", "Stufe 5 entspricht", S(30, 36), BSL, "Stufenbeispiel (S. 156)", einheit="ml")),
    ang("ernte.hl", "Hektolitergewicht",
        fw("ernte.hl.de", "Spannweite der beschriebenen Sorten", S(75, 83), BSL, "Erläuterungen 1.1 Hektolitergewicht (S. 148)", einheit="kg/hl",
           hinweis="Ungefähre Spannweite („ca.“) laut Quelle.")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['ww.standort.vorfrucht.sh', 'wr.standort.vorfruchtwert.de', 'ma.standort.vorfruchtwert.fusarium']
standort["folgefrucht"] = ['zr.standort.fruchtfolge.rhizoctonia', 'wro.standort.fruchtfolge.sh', 'wg.standort.fruchtfolge.halmbruch']

kultur = {"id": "winterweizen", "name": "Winterweizen", "lateinisch": "Triticum aestivum", "reihenfolge": 1,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
json.dump(kultur, open(sys.argv[2], "w"), ensure_ascii=False, indent=2)
