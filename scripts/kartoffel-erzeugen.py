"""Erzeugt data/kartoffel.json. Aufruf: python3 scripts/kartoffel-erzeugen.py data/quellen.json data/kartoffel.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "ka", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-kartoffel-2026": "2026-11-01", "jki-bbch": "2018", "dwd-handbuch": "2015", "dwd-phaeno-ka": "2024"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-kartoffel-2026"; LK = "lfl-kartoffelkrankheiten"; KK = "lfl-kartoffelkaefer"; KV = "lfl-kartoffelvirus"
DW = "lfl-drahtwurm-kartoffel"; DWDH = "dwd-handbuch"; DH = "Phänologische Sofortmeldung, Kartoffel (S. 149)"
DH2 = "Phänologische Sofortmeldung, Kartoffel (S. 150)"; DQ = "dwd-phaeno-ka"

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Kartoffeln wachsen auf den meisten Böden außer schweren und tonigen; am besten auf sandigem Lehm und lehmigem Sand. Sie sind frostempfindlich, und die Fruchtfolge ist die wichtigste Vorbeugung gegen bodenbürtige Krankheiten.",
  "angaben": [
    ang("standort.boden", "Boden",
        fw("standort.boden.de", "Geeignete Böden", T("Mit Ausnahme schwerer und toniger Böden sind die meisten Böden geeignet. Die günstigsten Ertragsvoraussetzungen bieten sandige Lehmböden und lehmige Sandböden."),
           DWDH, DH),
        fw("standort.boden.schorf", "pH-Wert und Schorf", T("Leichte, gut durchlüftete Böden mit einem pH-Wert über 6 fördern Kartoffelschorf. Auf anfälligen Standorten verbessern Humusgaben (Gründüngung oder Stallmist) Wasserhaushalt und Bodenleben."),
           LK, "Steckbrief Kartoffelschorf", region="BY")),
    ang("standort.klima", "Temperatur und Wasser",
        fw("standort.klima.frost", "Frostschäden ab etwa", Z(-1), DWDH, DH, einheit="°C",
           hinweis="Nach Spätfrösten erholen sich die Pflanzen meist schnell, solange der Vegetationspunkt nicht erfroren ist."),
        fw("standort.klima.hitze", "Knollenbildung stark vermindert über", Z(30), DWDH, DH, einheit="°C"),
        fw("standort.klima.wasser", "Wasserbedarf (Niederschlag)", S(300, 400), DWDH, DH, einheit="mm",
           hinweis="Hohe Erträge bei guter Qualität nur bei ausreichender Wasserversorgung während des Knollenwachstums.")),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.krebs", "Kartoffelanteil in gefährdeten Gebieten", Z(25), LK, "Steckbrief Kartoffelkrebs", einheit="% der Fruchtfolge", region="BY",
           hinweis="Höchstens anstreben; auf Flächen mit Kartoffelkrebs ist der Kartoffelanbau verboten."),
        fw("standort.fruchtfolge.by", "Enge Kartoffelfruchtfolgen vermeiden",
           T("Enge Fruchtfolgen fördern Kartoffelkrebs, Pulverschorf, Wurzeltöter (Rhizoctonia) und Verticillium-Welke. Weite Fruchtfolgen sind die wichtigste Vorbeugung gegen diese bodenbürtigen Erreger."),
           LK, "Steckbriefe Kartoffelkrebs, Pulverschorf, Wurzeltöterkrankheit und Verticillium-Welke", region="BY"),
        fw("standort.fruchtfolge.drahtwurm", "Drahtwurm-Risiko", T("Nach Umbruch von Grünland oder grünlandähnlichen Flächen ist über mehrere Jahre mit starken Drahtwurmschäden zu rechnen. Auch Zwischenfruchtbau, Feldfutter und auf dem Feld verbleibendes Getreidestroh fördern Drahtwürmer."),
           DW, "Einleitung", region="BY")),
    ang("standort.vorfruchtwert", "Kartoffel als Vorfrucht",
        fw("standort.vorfruchtwert.duev", "N-Abschlag bei der Folgekultur nach Kartoffeln", Z(0), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Ziel ist ein schnelles Auflaufen in erwärmtem Boden und ein Bestand, der rasch abtrocknet. Die Stoppelbearbeitung in der Vorfrucht hilft gegen Drahtwürmer.",
  "angaben": [
    ang("boden.damm", "Dämme und Reihen",
        fw("boden.damm.by", "Ausrichtung", T("Weiter Reihenabstand und Dämme (Bifänge) in Hauptwindrichtung, damit die Pflanzen schneller abtrocknen; das mindert Krautfäule."),
           LK, "Steckbrief Kraut- und Knollenfäule", region="BY"),
        fw("boden.damm.abstand", "Reihenabstand in cm", KA("In den gelesenen Quellen keine Zahl für den Reihenabstand gefunden."),
           LK, "Steckbrief Kraut- und Knollenfäule", einheit="cm", region="BY")),
    ang("boden.stoppel", "Stoppelbearbeitung in der Vorfrucht",
        fw("boden.stoppel.by", "Gegen Drahtwürmer", T("Mehrfache Stoppelbearbeitung schädigt die trockenheitsempfindlichen Eier und Larven der Drahtwürmer oder tötet sie mechanisch ab."),
           DW, "Abschnitt ackerbauliche Möglichkeiten", region="BY")),
    ang("boden.organisch", "Organische Substanz",
        fw("boden.organisch.by", "Keine organische Düngung direkt vor Kartoffeln", T("Viel unverrottete organische Masse im Boden fördert den Wurzeltöter (Rhizoctonia); deshalb keine organische Düngung unmittelbar vor Kartoffeln."),
           LK, "Steckbrief Wurzeltöterkrankheit", region="BY")),
    ang("boden.kalk", "Kalkung",
        fw("boden.kalk.by", "Nur über Kopf kalken", T("Wenn gekalkt werden muss, dann nur über Kopf und nicht vor dem Legen – außer der pH-Wert steigt dadurch deutlich über 7. Physiologisch sauer wirkende Dünger mindern Schorf."),
           LK, "Steckbrief Kartoffelschorf", region="BY")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat (Pflanzung) ----------------
def sorte(name, kid, reife, verw, jahr, res, qual, seite_q):
    m = [fw(f"bsp.{kid}.reife", "Reifegruppe und Verwendung", T(f"{reife}; {verw}; zugelassen {jahr}"), BSL, "Sortenübersicht (S. 8–10)")]
    for key, bez, wert, fund in res:
        m.append(fw(f"bsp.{kid}.{key}", bez, wert, BSL, fund, einheit=None if wert["typ"] == "text" else "Note 1–9"))
    for key, bez, note in qual:
        m.append(fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, f"Ertrags- und Qualitätseigenschaften, S. {seite_q}", einheit="Note 1–9"))
    return {"name": name, "merkmale": m}

aussaat = {
  "einleitung": "Bei Kartoffeln wird gepflanzt (gelegt), nicht gesät. Die Sorte wird nach Reifegruppe und Verwendung (Speise oder Stärke) gewählt; Resistenzen gegen Nematoden, Krebs und Virus Y sind oft entscheidend. Pflanzgutmenge, Legetiefe und Reihenabstand fanden sich in den frei erreichbaren Quellen nicht als Zahl.",
  "angaben": [
    ang("aussaat.saatzeit", "Pflanztermin",
        fw("aussaat.saatzeit.dwd", "Beobachteter Pflanzbeginn (DWD-Sofortmeldungen 2015–2024)",
           T("Median 18. April; die mittlere Hälfte der Meldungen lag zwischen 10. und 24. April."), DQ, "Sofortmelder Kartoffel, Phase Beginn der Bestellung (BBCH 00)",
           hinweis="Sofortmelder melden das erste bepflanzte Feld im Beobachtungsgebiet; die Termine liegen daher eher früh. Beobachtung, keine Empfehlung."),
        fw("aussaat.saatzeit.by", "Nicht zu früh legen", T("Ein zügiges Auflaufen schützt vor Schwarzbeinigkeit und Wurzeltöter: in erwärmten Boden pflanzen, nicht zu früh und nicht zu tief legen."),
           LK, "Steckbriefe Schwarzbeinigkeit und Wurzeltöterkrankheit", region="BY")),
    ang("aussaat.vorkeimen", "Vorkeimen",
        fw("aussaat.vorkeimen.by", "Wirkung", T("Vorkeimen oder Keimstimulierung verlegt das Wachstum in die befallsfreie Zeit vor der Krautfäule und fördert schnelles Auflaufen (gegen Rhizoctonia)."),
           LK, "Steckbriefe Kraut- und Knollenfäule und Wurzeltöterkrankheit", region="BY"),
        fw("aussaat.vorkeimen.de", "Auflaufdauer", T("Vorgekeimte Frühkartoffeln können bei sehr guter Witterung in weniger als 14 Tagen auflaufen; nicht vorgekeimte Knollen in manchen Jahren erst 6 Wochen nach dem Legen."),
           DWDH, DH2)),
    ang("aussaat.saatstaerke", "Pflanzgutmenge",
        fw("aussaat.saatstaerke.de", "Pflanzgutmenge bzw. Knollen je ha", KA("In den gelesenen Quellen (LfL, LKSH, LTZ, DWD, Bundessortenamt) keine Angabe gefunden."),
           LK, "Diagnosehilfe Kartoffelkrankheiten", einheit="dt/ha", region="BY")),
    ang("aussaat.saattiefe", "Legetiefe",
        fw("aussaat.saattiefe.de", "Legetiefe in cm", KA("Die Quellen sagen nur „nicht zu tief legen“, nennen aber keine Zahl."),
           LK, "Steckbriefe Schwarzbeinigkeit und Wurzeltöterkrankheit", einheit="cm", region="BY")),
    ang("aussaat.pflanzgut", "Pflanzgut",
        fw("aussaat.pflanzgut.by", "Gesundes, anerkanntes Pflanzgut", T("Nur gesundes, anerkanntes Pflanzgut verwenden. Befallene Pflanzknollen übertragen Schwarzbeinigkeit, Nassfäule, Rhizoctonia (Pusteln), Pulverschorf und Viren."),
           LK, "Steckbriefe Schwarzbeinigkeit, Knollennassfäule, Wurzeltöter, Pulverschorf, Kartoffelkrebs", region="BY"),
        fw("aussaat.pflanzgut.virus", "Virusfreies Pflanzgut", T("Virusfreies Pflanzgut in allen Verwertungsrichtungen einsetzen und Vermehrungsflächen weit von Konsumkartoffeln trennen."),
           KV, "Abschnitt Reduzierung der Infektionsmöglichkeiten", region="BY")),
  ],
  "sortenkriterien": [
    ang("sorte.reife", "Reifegruppe",
        fw("sorte.reife.de", "Einteilung", T("Sehr früh, früh, mittelfrüh und mittelspät bis sehr spät. Außer bei sehr frühen Sorten gilt die Reife als erreicht, wenn etwa 80 % der Pflanze abgestorben sind."),
           BSL, "Hinweise zu den Reifegruppen (S. 6)"),
        fw("sorte.reife.dauer", "Vegetationszeit", S(90, 160), DWDH, DH, einheit="Tage",
           hinweis="Von sehr frühen bis sehr späten Sorten. Je früher die Sorte, desto geringer sind Ertrag und Stärkegehalt.")),
    ang("sorte.verwendung", "Verwendung",
        fw("sorte.verwendung.de", "Speise- und Wirtschaftssorten", T("Speisesorten müssen Anforderungen an äußere Knollenqualität sowie Koch- und Speiseeigenschaften erfüllen. Wirtschaftssorten sollen möglichst viel Stärke liefern und dienen vor allem der Stärke- und Brennereiherstellung."),
           BSL, "Hinweise zum Verwendungszweck (S. 6)")),
    ang("sorte.resistenz", "Resistenzen",
        fw("sorte.resistenz.nematoden", "Nematodenresistenz", T("Resistente Sorten begrenzen die Vermehrung der Kartoffelzystennematoden. In amtlichen Bekämpfungsprogrammen dürfen Sorten mit den Resistenznoten 7, 8, 9 oder R angebaut werden (9 = höchste Resistenz)."),
           BSL, "Erläuterungen, Nematodenresistenz (S. 27)"),
        fw("sorte.resistenz.krebs", "Krebsresistenz", T("Rund 40 % der Sorten sind gegen Pathotyp 1 des Kartoffelkrebses resistent, nur etwa 4 % zusätzlich gegen weitere Pathotypen."),
           BSL, "Erläuterungen, Krebsresistenz (S. 26)"),
        fw("sorte.resistenz.pvy", "Virus Y", T("Gegen das Kartoffelvirus Y gilt der Anbau gering anfälliger oder resistenter Sorten als wichtigste Maßnahme."),
           BSL, "Erläuterungen, Virusanfälligkeit (S. 28)"),
        fw("sorte.resistenz.krautfaeule", "Krautfäule", T("Note 1–9; je niedriger die Note, desto geringer die Anfälligkeit für Krautfäule."),
           BSL, "Erläuterungen, Krautfäuleanfälligkeit (S. 29)")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste Kartoffel 2026 – keine Sortenempfehlung. Noten 1–9: niedrige Noten bedeuten eine schwache, hohe eine starke Ausprägung (bei Anfälligkeiten ist niedrig günstig). Nematodenresistenz: 9 = höchste Resistenz, R = resistent (vor 2010 geprüft).",
  "beispielsorten": [
    sorte("Belana", "belana", "früh (fr)", "Speisesorte", 2000,
          [("nematoden", "Resistenz gegen Nematoden, Pathotyp Ro1", T("R (resistent)"), "Resistenz und Anfälligkeit, S. 31"),
           ("pvy", "Anfälligkeit für Virus Y", Z(1), "Resistenz und Anfälligkeit, S. 31"),
           ("krautfaeule", "Anfälligkeit für Krautfäule", Z(6), "Resistenz und Anfälligkeit, S. 31")],
          [("schorf", "Anfälligkeit für Schorf", 3), ("rhizoctonia", "Anfälligkeit für Rhizoctonia", 2), ("ertrag", "Knollenertrag", 5), ("staerke", "Stärkegehalt", 5)], 43),
    sorte("Corinna", "corinna", "sehr früh (sfr)", "Speisesorte", 2015,
          [("nematoden", "Resistenz gegen Nematoden, Pathotyp Ro1", Z(9), "Resistenz und Anfälligkeit, S. 31"),
           ("pvy", "Anfälligkeit für Virus Y", Z(1), "Resistenz und Anfälligkeit, S. 31"),
           ("krautfaeule", "Anfälligkeit für Krautfäule", Z(5), "Resistenz und Anfälligkeit, S. 31")],
          [("schorf", "Anfälligkeit für Schorf", 3), ("rhizoctonia", "Anfälligkeit für Rhizoctonia", 1), ("ertrag", "Knollenertrag", 6), ("staerke", "Stärkegehalt", 4)], 43),
    sorte("Jonas", "jonas", "mittelspät bis sehr spät (msp-sp)", "Wirtschaftssorte (Stärke)", 2020,
          [("nematoden", "Resistenz gegen Nematoden, Pathotyp Ro1", Z(8), "Resistenz und Anfälligkeit, S. 33"),
           ("nematoden.pa", "Resistenz gegen Nematoden, Pathotypen Pa2 / Pa3", T("Pa2: 9; Pa3: 8"), "Resistenz und Anfälligkeit, S. 33"),
           ("pvy", "Anfälligkeit für Virus Y", Z(1), "Resistenz und Anfälligkeit, S. 33"),
           ("krautfaeule", "Anfälligkeit für Krautfäule", Z(4), "Resistenz und Anfälligkeit, S. 33")],
          [("ertrag", "Knollenertrag", 8), ("staerke", "Stärkegehalt", 6), ("staerkeertrag", "Stärkeertrag", 9)], 46),
  ],
}

# ---------------- 4 Nährstoffe ----------------
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
LFLB = "lfl-basisdaten"; LFLD = "lfl-leitfaden-duengung"
naehr = {
  "einleitung": "Die Düngeverordnung nennt für Kartoffeln und Frühkartoffeln getrennte N-Bedarfswerte. In Bayern gilt für Veredelungskartoffeln ein höherer Wert. Kartoffeln haben einen geringen Schwefelbedarf; im Pflanzkartoffelbau ist eine verhaltene N-Düngung wichtig gegen Viren.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        duev("n.bedarf.de", "Kartoffel bei 450 dt/ha", Z(180), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 450 dt/ha – keine Düngeempfehlung."),
        duev("n.bedarf.frueh", "Frühkartoffel bei 400 dt/ha", Z(220), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 400 dt/ha – keine Düngeempfehlung."),
        fw("n.bedarf.by", "Kartoffel (Veredelung) bei 450 dt/ha", Z(200), LFLD, "Basisdaten-Tabelle 9a", einheit="kg N/ha", region="BY",
           hinweis="Bayerische Basisdaten; Speise- und Stärkekartoffeln dort 180 kg N/ha. Die Düngeverordnung nennt nur „Kartoffel“ mit 180 kg N/ha – siehe OFFENE_FRAGEN.md. Ausgangswert, keine Düngeempfehlung.")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Der Düngebedarf ergibt sich erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 50 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha brauchen die Zustimmung der zuständigen Behörde."),
            duev("n.ertrag.ab", "Mindestabschlag je 50 dt/ha Minderertrag", Z(10), "Anlage 4, Tabelle 3")),
        ang("n.nmin", "Verfügbarer Stickstoff im Boden (Nmin)",
            duev("n.nmin.de", "Abschlag", T("Der im Frühjahr gemessene oder nach Richtwerten angesetzte Nmin-Gehalt wird abgezogen."),
                 "§ 4 Absatz 1 Nr. 3 und Absatz 4", einheit=None),
            fw("n.nmin.by", "Probenahmetiefe", T("Mindestens 60 cm; bei Kartoffeln wird der Nmin-Wert nicht bis 90 cm berechnet."), LFLD,
               "Basisdaten-Tabelle 9a", region="BY")),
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
                 T("Nichtleguminosen: abgefroren 0, nicht abgefroren und im Frühjahr eingearbeitet 20, im Herbst eingearbeitet 0. Leguminosen: abgefroren 10, nicht abgefroren im Frühjahr 40, im Herbst 10."),
                 "Anlage 4, Tabelle 7", einheit=None)),
    ],
  },
  "angaben": [
    ang("naehr.pflanzkartoffel", "Stickstoff im Pflanzkartoffelbau",
        fw("naehr.pflanzkartoffel.by", "Verhaltene N-Düngung", T("Hohe N-Gaben locken Blattläuse an, steigern ihre Vermehrung und erleichtern die Virusvermehrung; verhaltene Düngung beschleunigt Knollenbildung und Abreife. Im Pflanzkartoffelbau muss das Düngungsniveau deshalb deutlich niedriger liegen als in anderen Verwertungsrichtungen."),
           KV, "Abschnitt verhaltene Stickstoffdüngung", region="BY")),
    ang("naehr.n", "Stickstoff im Erntegut",
        fw("naehr.n.knolle", "Knolle", Z(0.35), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="Knolle mit 22 % Trockenmasse."),
        fw("naehr.n.kraut", "Kraut", Z(0.20), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY")),
    ang("naehr.p", "Phosphat (P₂O₅)",
        fw("naehr.p.knolle", "Knolle", Z(0.14), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.kraut", "Kraut", Z(0.04), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY")),
    ang("naehr.k", "Kalium (K₂O)",
        fw("naehr.k.knolle", "Knolle", Z(0.60), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.kraut", "Kraut", Z(0.36), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY")),
    ang("naehr.mg", "Magnesium (MgO)",
        fw("naehr.mg.knolle", "Knolle", Z(0.04), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.kraut", "Kraut", Z(0.08), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY")),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.leicht", "Düngebedarf, leichte Böden", S(10, 20), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Kartoffeln gehören zu den Kulturen mit geringem Schwefelbedarf."),
        fw("naehr.s.mittel", "Düngebedarf, mittlere Böden", S(0, 10), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.schwer", "Düngebedarf, schwere Böden", Z(0), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY")),
    ang("naehr.bor", "Bor (B)",
        fw("naehr.bor.entzug", "Borentzug mit der Knolle (400 dt/ha)", S(60, 160), LFLD, "Tabelle 17 (S. 36)", einheit="g B/ha", region="BY")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Kartoffel, S. {seite}")
def m(id, bez, text, quelle, fund, region="BY"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
def sof(id, phase, bbch, med, q1, q3):
    return fw(f"bbch.{id}.zeitraum", f"Beobachteter Zeitraum: {phase}",
              T(f"{phase} (BBCH {bbch}): Median {med}; mittlere Hälfte der Meldungen {q1}–{q3}"), DQ,
              f"Sofortmelder Kartoffel, Phase {phase}",
              hinweis="Deutschlandweite DWD-Sofortmeldungen 2015–2024, eigene Auswertung. Sofortmelder melden den frühesten Termin im Gebiet; regional und je Jahr verschieden.")
def keinz(id, grund):
    return fw(f"bbch.{id}.zeitraum", "Beobachteter Zeitraum", KA(grund), DQ, "Sofortmelder Kartoffel")

stadien = [
  {"code": "00–09", "name": "Austrieb (Keimung)",
   "beschreibung": bb("00", "Von der ruhenden Knolle (BBCH 00) über erste sichtbare Keime, Ende der Keimruhe und Wurzelbildung bis zum Auflaufen (BBCH 09), wenn die Sprosse die Bodenoberfläche durchbrechen.", 51),
   "zeitraum": sof("00", "Beginn der Bestellung", "00", "18.04.", "10.04.", "24.04."),
   "massnahmen": [m("00.legen", "Legen", "In erwärmten Boden pflanzen, nicht zu früh und nicht zu tief legen; vorgekeimte Knollen laufen schneller auf.", LK, "Steckbriefe Schwarzbeinigkeit und Wurzeltöterkrankheit"),
                  m("00.hygiene", "Infektionsquellen beseitigen", "Kartoffelmieten, Abfallhaufen und Durchwuchs rechtzeitig beseitigen (Krautfäule, Viren).", LK, "Steckbrief Kraut- und Knollenfäule")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Erste Laubblätter spreizen sich ab (BBCH 10); danach Laubblätter über 4 cm am Hauptspross bis 9 und mehr (BBCH 19).", 52),
   "zeitraum": sof("10", "Beginn des Auflaufens", "10", "14.05.", "08.05.", "20.05."),
   "massnahmen": [m("10.phytophthora", "Krautfäule-Prognose", "Ab dem Auflaufen berechnet der DWD wöchentlich, wann die befallsfreie Zeit endet (Phytophthora-Negativprognose); danach Bestände genau kontrollieren.", DWDH, DH2, region="DE"),
                  m("10.kaefer", "Kartoffelkäfer", "Die Käfer kommen bei etwa 15 °C Bodentemperatur zur Zeit des Auflaufens aus dem Boden; ab ihrem Auftreten regelmäßig 25 Pflanzen auf der Blattunterseite kontrollieren.", KK, "Abschnitte Schadensentwicklung und Bekämpfungsstrategie"),
                  m("10.schwarzbeinig", "Schwarzbeinigkeit", "Bestände kontrollieren und befallene Pflanzen samt Knollen entfernen.", LK, "Steckbrief Schwarzbeinigkeit")]},
  {"code": "21–39", "name": "Seitentriebe und Bestandesschluss",
   "beschreibung": bb("30", "Basale Seitentriebe bilden sich (BBCH 21–29); danach schließt sich der Bestand von 10 % (BBCH 31) bis über 90 % (BBCH 39) der Pflanzen, die sich zwischen den Reihen berühren.", 53),
   "zeitraum": sof("30", "Bestand geschlossen", "35", "09.06.", "03.06.", "16.06."),
   "massnahmen": [m("30.wasser", "Wasserversorgung", "Mit dem Bestandesschluss beginnen meist der Knollenansatz und eine Zeit erhöhten Wasserbedarfs.", DWDH, DH2, region="DE"),
                  m("30.kaefer", "Kartoffelkäfer-Larven", "Schwelle: 15 Junglarven je Pflanze. Die jungen Larven (L1/L2) richten kaum Schaden an; den Großteil frisst das letzte Larvenstadium.", KK, "Abschnitte Schadensentwicklung und Bekämpfungsstrategie")]},
  {"code": "40–49", "name": "Knollenbildung",
   "beschreibung": bb("40", "Beginn der Knollenanlage, wenn die Stolonenenden doppelt so dick sind (BBCH 40); 10–70 % der Knollenmasse (BBCH 41–47); maximale Masse, Schale noch nicht fest (BBCH 48); schalenfest bei 95 % der Knollen (BBCH 49).", 54),
   "zeitraum": keinz("40", "Für die Knollenbildung gibt es keine DWD-Phase."),
   "massnahmen": [m("40.schorf", "Schorf vorbeugen", "Trockenheit im Juni und Juli während der Knollenbildung fördert Schorf; gezielt beregnen.", LK, "Steckbrief Kartoffelschorf"),
                  m("40.drahtwurm", "Drahtwurm-Proberodung", "Regelmäßig 15–20 Stauden ausgraben, um den Befall der Tochterknollen zu verfolgen; wird der kritische Wert erreicht, hilft nur sofortiges Ernten.", DW, "Abschnitt ackerbauliche Möglichkeiten")]},
  {"code": "51–69", "name": "Knospen und Blüte",
   "beschreibung": bb("60", "Knospen werden sichtbar (BBCH 51–59); erste offene Blüten im Bestand (BBCH 60), Vollblüte mit 50 % offenen Blüten des ersten Blütenstands (BBCH 65), Ende der Blüte (BBCH 69).", 55),
   "zeitraum": keinz("60", "Für die Blüte gibt es keine DWD-Phase."),
   "massnahmen": [m("60.virus", "Pflanzkartoffeln bereinigen", "Viruskranke Pflanzen und Unkräuter, die Virus Y tragen, bei der Begehung entfernen, sobald Symptome sichtbar sind.", KV, "Abschnitt Reduzierung der Infektionsmöglichkeiten"),
                  m("60.verticillium", "Welkekrankheiten", "Verticillium-Welke zeigt sich erst an voll entwickelten Pflanzen etwa ab der Blüte.", LK, "Steckbrief Verticillium-Welke")]},
  {"code": "91–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Laubblätter beginnen zu vergilben (BBCH 91), die Mehrzahl ist gelb (BBCH 93), 50 % braun (BBCH 95), Blätter und Stängel abgestorben und trocken (BBCH 97); BBCH 99 bezeichnet das Erntegut (Knollen).", 57),
   "zeitraum": keinz("90", "Für Absterben und Ernte gibt es keine DWD-Sofortmelder-Phase."),
   "massnahmen": [m("90.krautabt", "Krautabtötung", "Die Krautabtötung mindert Knolleninfektionen mit Krautfäule; im Pflanzkartoffelbau verhindert sie, dass Viren in die Knollen wandern. Es darf kein Wiederaustrieb entstehen.", KV, "Abschnitt frühzeitige Krautabtötung"),
                  m("90.ernte", "Erntezeitpunkt", "Erst ernten, wenn die Knollen schalenfest sind, und nicht länger als zwei bis drei Wochen nach der Krautabtötung im Boden lassen.", LK, "Steckbriefe Kraut- und Knollenfäule und Wurzeltöterkrankheit")]},
]
bbch = {"einleitung": "Entwicklungsstadien nach BBCH-Skala mit beobachtetem Zeitraum (DWD-Sofortmelder) und den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen). Ab der Knollenbildung gibt es keine DWD-Beobachtungen.",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
ks, eppo = K.ks, K.eppo
def erreger_lfl(id, text, fund):
    return fw(f"ks.{id}.erreger", "Erreger (wissenschaftlicher Name)", T(text), LK, fund, region="BY")

nematoden = ks("nematoden", "Kartoffelzystennematoden", "Schädling",
     fw("ks.nematoden.erreger", "Erreger (wissenschaftlicher Name)", T("Globodera rostochiensis und Globodera pallida"), BSL, "Erläuterungen, Nematodenresistenz (S. 27)"),
     BSL, "Erläuterungen, Nematodenresistenz (S. 27)",
     "-", "Quarantäneschädlinge. Hohe Verseuchungsdichten können auch resistente Sorten schädigen.",
     [fw("ks.nematoden.vorbeugung.1", "Vorbeugung", T("Resistente Sorten anbauen: Sie begrenzen die Vermehrung und halten die Verseuchungsdichte niedrig. In amtlichen Bekämpfungsprogrammen sind Sorten mit Resistenznote 7, 8, 9 oder R zugelassen."),
         BSL, "Erläuterungen, Nematodenresistenz (S. 27)")], region="DE")
nematoden["erkennung"] = fw("ks.nematoden.erkennung", "Erkennungsmerkmale", KA("Die gelesene Quelle beschreibt kein Schadbild."), BSL, "Erläuterungen, Nematodenresistenz (S. 27)")

eintraege = [
  ks("krautfaeule", "Kraut- und Knollenfäule", "Krankheit", eppo("PHYTIN", "Phytophthora infestans", "krautfaeule"), LK, "Steckbrief Kraut- und Knollenfäule",
     "Bei feuchtem Wetter gelblich-grüne Blattflecken, die rasch dunkel werden; auf der Blattunterseite am Rand zum gesunden Gewebe ein grauweißer Pilzrasen, der bei Trockenheit verschwindet. Knollen mit bleigrauen, leicht eingesunkenen Flecken, darunter festes, braunes Gewebe.",
     "Ausgehend von kranken Knollen; hohe Luftfeuchte und 10–23 °C fördern Pilzwachstum und Sporenbildung. Knollen werden durch abgewaschene Sporen und Verletzungen bei der Ernte infiziert.",
     ["Gering anfällige Sorten wählen.", "Mieten, Abfallhaufen und Durchwuchs rechtzeitig beseitigen.", "Vorkeimen, damit das Wachstum früher beginnt.",
      "Weiter Reihenabstand und Dämme in Hauptwindrichtung.", "Primärherde im Bestand beseitigen; Krautabtötung vor der Ernte.", "Erst ernten, wenn die Knollen schalenfest sind."]),
  ks("alternaria", "Dürrfleckenkrankheit", "Krankheit", eppo("ALTESO", "Alternaria solani", "alternaria"), LK, "Steckbrief Dürrfleckenkrankheit",
     "Ab Juni scharf begrenzte, meist runde braune Flecken mit konzentrischen Ringen auf älteren Blättern; sie können aufreißen und zusammenfließen. An der Knolle eingesunkene Flecken mit fester, bräunlich-schwarzer Trockenfäule darunter.",
     "Nicht jedes Jahr gleich stark; nach mehrfachem Wechsel von Hitze und Regen im Sommer häufiger. Höhere Temperaturansprüche als die Krautfäule; Beregnung erhöht das Risiko. Wirtschaftlich nur bei sehr anfälligen, spät abreifenden Sorten bedeutend.",
     ["Wenig anfällige Sorten anbauen.", "Ausgereifte Knollen bei trockenem Boden ernten.", "Optimale Nährstoffversorgung.", "Schnellen Abbau des Krauts fördern."]),
  ks("schwarzbeinigkeit", "Schwarzbeinigkeit und Stängelnassfäule", "Krankheit", eppo("ERWICA", "Pectobacterium carotovorum (und Dickeya-Arten)", "schwarzbeinigkeit"), LK, "Steckbrief Schwarzbeinigkeit, Stängelnassfäule, Bakterienwelke",
     "Meist ab Anfang bis Mitte Juni rollen sich obere Blätter ein oder vergilben und welken. Triebe lassen sich leicht herausziehen; die Stängelbasis ist faul und dunkelbraun bis schwarz. Neuere Form: Welke von unten nach oben bei innen schleimig zersetztem Stängel.",
     "Befallenes Pflanzgut, frühes Legen und nasskalte Witterung zu Vegetationsbeginn; Ernte mit vielen Verletzungen und feuchte Lagerung.",
     ["Nur gesundes Pflanzgut verwenden.", "Nicht zu früh und nicht zu tief legen, damit die Kartoffeln schnell auflaufen.", "Befallene Pflanzen samt Knollen entfernen.",
      "Beschädigungsarm ernten, kühl und trocken lagern.", "Maschinen und Lager reinigen und desinfizieren."]),
  ks("nassfaeule", "Knollennassfäule (Lager)", "Krankheit", eppo("ERWICA", "Pectobacterium carotovorum (und Dickeya-Arten)", "nassfaeule"), LK, "Steckbrief Knollennassfäule",
     "Knollengewebe wird zu weichem Brei mit dunkler Grenzlinie zum gesunden Gewebe und modrigem Geruch; der Brei dunkelt an der Luft braunschwarz nach.",
     "Bricht unter feuchten, sauerstoffarmen Bedingungen im Lager oder beim Transport aus und kann ganze Partien vernichten; Schalenverletzungen und Wasserfilm auf den Knollen beschleunigen den Ausbruch.",
     ["Bei Bodentemperaturen über 10 °C und mit langsamer Siebkette roden.", "Sofort nach dem Einlagern abtrocknend belüften; keine Schwitzschichten oben im Stapel.", "Faule Knollen früh auslesen, schonend auslagern."]),
  ks("rhizoctonia", "Wurzeltöterkrankheit (Rhizoctonia)", "Krankheit", eppo("RHIZSO", "Rhizoctonia solani", "rhizoctonia"), LK, "Steckbrief Wurzeltöterkrankheit",
     "Ungleichmäßiger Aufgang mit Fehlstellen; Keime und unterirdische Stängel stellenweise dunkelbraun und eingesunken. Bei feuchtkühlem Sommer grauweißer Belag am Stängelgrund („Weißhosigkeit“), Wipfelrollen, Luftknollen. Auf den Knollen schwarze Pocken (Sklerotien); oft viele kleine, missgestaltete Knollen.",
     "Wichtigste Infektionsquelle ist Pflanzgut mit Pusteln, daneben der Boden. Gefördert durch enge Fruchtfolge, ungünstige Auflaufbedingungen, späte Ernte und viel unverrottete organische Masse.",
     ["Schnelles Auflaufen fördern: vorkeimen, in erwärmten Boden pflanzen, nicht zu tief legen.", "Befallenes Pflanzgut meiden.", "Keine zu enge Kartoffelfruchtfolge.",
      "Weniger anfällige Sorten anbauen.", "Keine organische Düngung vor Kartoffeln.", "Knollen nach der Krautabtötung höchstens zwei bis drei Wochen im Boden lassen."]),
  ks("schorf", "Kartoffelschorf", "Krankheit", eppo("STRESC", "Streptomyces scabiei (in der Quelle: S. scabies)", "schorf"), LK, "Steckbrief Kartoffelschorf",
     "Ungleichmäßig verteilte, korkartige braune Flecken auf der Schale; Formen von flachem Schorf über Netz- und Buckelschorf bis zum Tiefschorf mit Löchern (nicht mit Pulverschorf verwechseln). Mindert den Marktwert von Speiseware, kaum den Ertrag.",
     "Leichte, gut durchlüftete Böden mit pH über 6; Trockenheit im Juni und Juli während der Knollenbildung; höhere Temperaturen.",
     ["Widerstandsfähige Sorten anbauen.", "Physiologisch sauer wirkende Dünger verwenden; Kalk nur über Kopf.", "Auf anfälligen Standorten ausreichend Humus zuführen.", "Zur Knollenbildung gezielt beregnen."]),
  ks("krebs", "Kartoffelkrebs", "Krankheit", eppo("SYNCEN", "Synchytrium endobioticum", "krebs"), LK, "Steckbrief Kartoffelkrebs",
     "Blumenkohlartige Wucherungen an den Knollen, meist von einem Auge ausgehend, erst gelblich-weiß, später braun und zerfallend; bei starkem Befall auch am Stängel.",
     "Meldepflichtige Quarantänekrankheit. Der Erreger überlebt mehr als 15 Jahre im Boden; gefördert durch sehr enge Fruchtfolge, anfällige Sorten, Pflanzgut unbekannter Herkunft und feuchte Witterung.",
     ["Gesunde Fruchtfolge; in gefährdeten Gebieten höchstens 25 % Kartoffeln.", "Nur anerkanntes Pflanzgut verwenden.", "Resistente Sorten anbauen.",
      "Abfallerde nicht auf Ackerflächen ausbringen; Verschleppung durch Maschinen vermeiden."]),
  ks("pulverschorf", "Pulverschorf", "Krankheit", erreger_lfl("pulverschorf", "Spongospora subterranea", "Steckbrief Pulverschorf"), LK, "Steckbrief Pulverschorf",
     "Zuerst kleine warzenartige Erhebungen auf der Schale, die dunkel werden und sternförmig aufreißen; zurück bleiben Höhlungen ohne Sporenmasse. Kleine weiße, gallertartige Gebilde an Wurzeln und Stolonen.",
     "Schäden nur bei feuchten, kühlen Bedingungen, etwa in höheren Lagen und sehr nassen Jahren; gefördert durch enge Kartoffelfruchtfolge.",
     ["Weite Fruchtfolge.", "Befallene Knollen beseitigen.", "Wenig anfällige Sorten anbauen.", "Nur gesundes Pflanzgut verwenden."]),
  ks("virus", "Viruskrankheiten (Blattroll- und Y-Virus)", "Krankheit", eppo("PVY000", "Potato virus Y (Potyvirus yituberosi); außerdem Kartoffelblattrollvirus (PLRV)", "virus"), KV, "Einleitung und Abschnitt Virusübertragung",
     "Viruskranke Pflanzen bringen weniger Ertrag und schlechtere Knollen. Ein genaues Schadbild beschreibt die Quelle nicht; Stickstoff kann die Symptome überdecken.",
     "Übertragung durch Blattläuse, in blattlausreichen Jahren besonders stark. Das Blattrollvirus braucht etwa 2–3 Tage bis zur Weitergabe; das Y-Virus wird in Sekunden beim Probestich übertragen, deshalb wirken Insektizide dagegen kaum.",
     ["Wenig anfällige Sorten anbauen – der sicherste Weg.", "Verhalten mit Stickstoff düngen.", "Durchwuchs, viruskranke Pflanzen und virustragende Unkräuter beseitigen.",
      "Virusfreies Pflanzgut verwenden; große Vermehrungsschläge weit entfernt von Konsumkartoffeln.", "Kraut frühzeitig abtöten, ohne Wiederaustrieb."]),
  ks("kaefer", "Kartoffelkäfer", "Schädling", eppo("LPTNDE", "Leptinotarsa decemlineata", "kaefer"), KK, "Abschnitt Schadensentwicklung",
     "Orangerote Eigelege (etwa 20 Eier) auf der Blattunterseite; die Larven fressen an den Fiederblättern, in den letzten beiden Stadien bis zum Kahlfraß, sodass nur dickere Stängelteile übrig bleiben.",
     "Käfer ab etwa 15 °C Bodentemperatur zum Auflaufen der Kartoffeln; Larven schlüpfen nach 10–14 Tagen, Larvenzeit drei bis vier Wochen. Meist eine Generation; bei warm-trockener Witterung zwei bis drei. Schwelle: 15 Junglarven je Pflanze.",
     ["Ab dem Auftreten der Käfer regelmäßig 25 Pflanzen auf Larven kontrollieren.",
      fw("ks.kaefer.vorbeugung.2", "Hinweis", T("In allen bayerischen Anbaugebieten wirken Pyrethroide gegen die Larven nicht mehr ausreichend (Resistenz)."), KK, "Abschnitt Insektizide gegen den Kartoffelkäfer", region="BY")]),
  ks("drahtwurm", "Drahtwürmer", "Schädling", eppo("AGRISP", "Agriotes sp.", "drahtwurm"), DW, "Einleitung",
     "Bohrgänge in den Tochterknollen; solche Knollen sind als Speise-, Veredelungs- oder Pflanzkartoffeln nicht mehr vermarktbar und kaum lagerfähig.",
     "Larven der Schnellkäfer mit drei- bis fünfjähriger Entwicklung. Besonders viele nach Grünlandumbruch; Zwischenfrüchte, Feldfutter und liegendes Getreidestroh fördern sie.",
     ["Mehrfache Stoppelbearbeitung.", "Regelmäßige Proberodungen von 15–20 Stauden; bei kritischem Befall sofort ernten.",
      "Auf stark befallenen Flächen weniger empfindliche Kulturen oder Stärkekartoffeln anbauen."]),
  nematoden,
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage und Warndienst (z. B. Krautfäule, Kartoffelkäfer) regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Geerntet wird, wenn die Knollen schalenfest sind. Was als Qualität zählt, hängt von der Verwendung ab: Bei Speisekartoffeln Kochtyp, Farbe und Schalenbild, bei Stärkekartoffeln der Stärkegehalt.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt",
        fw("ernte.zeitpunkt.reife", "Schalenfestigkeit", T("Bei BBCH 48 haben die Knollen ihre maximale Masse, die Schale lässt sich aber noch mit dem Daumen abreiben; bei BBCH 49 sind 95 % der Knollen schalenfest."),
           "jki-bbch", "Kartoffel, S. 54"),
        fw("ernte.zeitpunkt.dwd", "Beobachteter Erntetermin", KA("Der DWD erhebt für Kartoffeln im Sofortmeldeprogramm keine Erntephase."),
           DQ, "Sofortmelder Kartoffel")),
    ang("ernte.rodung", "Rodung",
        fw("ernte.rodung.by", "Beschädigungsarm roden", Z(10), LK, "Steckbrief Knollennassfäule", einheit="°C Bodentemperatur (mindestens)", region="BY",
           hinweis="Bei Bodentemperaturen über 10 °C und langsamer Siebkette roden; Alternaria-Vorbeugung: ausgereifte Knollen bei trockenem Boden ernten.")),
    ang("ernte.qualitaet", "Qualitätsmerkmale",
        fw("ernte.qualitaet.de", "Nach Verwendung", T("Bei Industrie- und Futterkartoffeln steht der Stärkegehalt im Vordergrund, bei Speisekartoffeln Kochfestigkeit und Farbe."),
           DWDH, DH),
        fw("ernte.qualitaet.schorf", "Schalenbild", T("Starker Schorf mindert den Marktwert von Speisekartoffeln erheblich und erhöht die Schälverluste; der Geschmack bleibt unverändert."),
           LK, "Steckbrief Kartoffelschorf", region="BY"),
        fw("ernte.qualitaet.tm", "Trockenmasse der Knolle", Z(22), LFLB, "Tabelle 1a", einheit="%", region="BY")),
    ang("ernte.lagerung", "Lagerung",
        fw("ernte.lagerung.belueftung", "Nach dem Einlagern", T("Sofort abtrocknend belüften und keine Schwitzschichten in der oberen Stapelzone entstehen lassen."),
           LK, "Steckbrief Knollennassfäule", region="BY"),
        fw("ernte.lagerung.temp", "Lagertemperatur", KA("In den gelesenen Quellen keine allgemeine Lagertemperatur gefunden; die LfL nennt nur „kühl und trocken“."),
           LK, "Steckbrief Schwarzbeinigkeit", einheit="°C", region="BY")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['ka.standort.fruchtfolge.by', 'ka.standort.fruchtfolge.drahtwurm', 'ka.standort.fruchtfolge.krebs']
standort["folgefrucht"] = ['ww.standort.vorfrucht.sh', 'wr.standort.fruchtfolge.by', 'ka.standort.vorfruchtwert.duev']

kultur = {"id": "kartoffel", "name": "Kartoffel", "lateinisch": "Solanum tuberosum", "reihenfolge": 5,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
