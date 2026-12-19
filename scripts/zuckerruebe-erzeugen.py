"""Erzeugt data/zuckerruebe.json. Aufruf: python3 scripts/zuckerruebe-erzeugen.py data/quellen.json data/zuckerruebe.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "zr", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018", "dwd-handbuch": "2015", "dwd-phaeno-zr": "2024",
    "liz-saatgutrechner": "2025-07-17", "liz-miete-vlies": "2026-11-27", "liz-mietenabdeckung-2026": "2026-11-23", "liz-blattkrankheiten-2026": "2026-12-04"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-getreide-2026"; LS = "lfl-ruebenschaedlinge"; SRF = "lfl-spaete-ruebenfaeule"; GS = "lfl-guertelschorf"
VV = "lfl-vergilbungsviren"; LKS = "lksh-zuckerrueben"; DWDH = "dwd-handbuch"; DQ = "dwd-phaeno-zr"
DH = "Beschreibung der Pflanzen, Rübe (S. 116)"; DH2 = "Beschreibung der Pflanzen, Rübe (S. 117)"; DH3 = "Beschreibung der Pflanzen, Rübe (S. 118)"
BSLE = "Erläuterungen Zuckerrübe"
LFLD = "lfl-leitfaden-duengung"

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Zuckerrüben brauchen tiefgründige, biologisch aktive Böden mit guter Wasserspeicherung und ausreichend Kalk. Die Fruchtfolge entscheidet über Nematoden, Späte Rübenfäule und viele Bodenschädlinge.",
  "angaben": [
    ang("standort.boden", "Boden und Wasser",
        fw("standort.boden.de", "Bodenansprüche", T("Tiefgründiger, nicht zu schwerer, biologisch aktiver Boden mit guter Wasserkapazität und genügend Kalk."),
           DWDH, DH),
        fw("standort.boden.wasser", "Wasserbedarf", T("Im Juli und August haben Zuckerrüben einen erheblichen Wasserbedarf; der Bodenwasserhaushalt kann den Ertrag begrenzen."),
           DWDH, DH),
        fw("standort.boden.struktur", "Bodenstruktur", T("Verdichtungen und Staunässe – etwa entlang von Fahrgassen, Vorgewende und Senken – fördern Späte Rübenfäule und Gürtelschorf."),
           SRF, "Abschnitte Symptome und Kontrollmöglichkeiten", region="BY")),
    ang("standort.biologie", "Entwicklung",
        fw("standort.biologie.de", "Zweijährige Pflanze", T("Im ersten Jahr bilden sich Blätter und Rübenkörper, erst im zweiten Jahr Blütenstand und Samen. Schosser im ersten Jahr entstehen durch Kälte im Jugendstadium oder durch Erbänderungen."),
           DWDH, DH)),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.nematoden", "Rübenzystennematoden", T("Mindestens drei Jahre Abstand zwischen Rüben einhalten; bei dichter Rübenfolge keinen Raps anbauen. Spezielle Ölrettichsorten können den Befall eindämmen."),
           LS, "Steckbrief Rübenzystennematoden", region="BY"),
        fw("standort.fruchtfolge.wirte", "Wirts- und Neutralpflanzen der Nematoden", T("Wirte (vermehren die Nematoden): alle Beta-Rüben und viele Kreuzblütler wie Kohl, Raps, Rübsen, Ölrettich und Weißer Senf sowie einige Unkräuter. Neutral: Getreide, Gräser, Phazelie und Leguminosen."),
           BSL, f"{BSLE} (S. 314)"),
        fw("standort.fruchtfolge.rhizoctonia", "Späte Rübenfäule", T("Körnermais nicht direkt vor Zuckerrüben stellen, weil Mais den Erreger anreichert; Winterweizen ist als Vorfrucht günstig. Eine weite Fruchtfolge mit wenigen Wirtspflanzen beugt vor."),
           SRF, "Abschnitt Kontrollmöglichkeiten", region="BY"),
        fw("standort.fruchtfolge.moosknopf", "Rüben nach Rüben", T("Keinesfalls Rüben nach Rüben anbauen; besonders gefährdet für den Moosknopfkäfer sind auch Feldseiten neben Rübenfeldern des Vorjahres."),
           LS, "Steckbrief Moosknopfkäfer", region="BY"),
        fw("standort.fruchtfolge.sh", "Schleswig-Holstein", T("Gegen Drahtwürmer und Nematoden sind günstige Fruchtfolgen besonders wichtig; resistente Sorten gewinnen an Bedeutung."),
           LKS, "Abschnitt Pflanzenschutz", region="SH")),
    ang("standort.vorfruchtwert", "Zuckerrübe als Vorfrucht",
        fw("standort.vorfruchtwert.ohne", "N-Abschlag bei der Folgekultur, Rüben ohne Blattbergung", Z(10), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha"),
        fw("standort.vorfruchtwert.mit", "N-Abschlag bei der Folgekultur, Rüben mit Blattbergung", Z(0), LFLD, "Basisdaten-Tabelle 9f", einheit="kg N/ha", region="BY")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Eine gute Bodengare ohne Verdichtung und Verkrustung ist bei Rüben die wichtigste Vorbeugung gegen Späte Rübenfäule, Gürtelschorf und Schäden durch Bodentiere.",
  "angaben": [
    ang("boden.verdichtung", "Verdichtungen vermeiden",
        fw("boden.verdichtung.by", "Befahren und Saatbett", T("Befahren mit schweren Maschinen in der Vorfrucht (vor allem Mais), eine Pflugsohle und Säen in nassen Boden sind Risikofaktoren. Alles, was Bodengare und Bodenleben fördert, ist günstig."),
           SRF, "Abschnitt Kontrollmöglichkeiten", region="BY"),
        fw("boden.verdichtung.guertelschorf", "Gürtelschorf", T("Eine direkte Bekämpfung ist kaum möglich; nur Maßnahmen, die Bodenstruktur und Durchlüftung verbessern und Staunässe verhindern, senken das Risiko."),
           GS, "Abschnitt Direkte Bekämpfung kaum möglich", region="BY")),
    ang("boden.rueckstaende", "Ernterückstände der Vorfrucht",
        fw("boden.rueckstaende.by", "Zerkleinern und einarbeiten", T("Ernterückstände gleichmäßig verteilen, zerkleinern und einarbeiten, damit sie zügig verrotten; vor allem Maisstoppeln mulchen."),
           SRF, "Abschnitt Kontrollmöglichkeiten", region="BY")),
    ang("boden.organisch", "Organische Dünger und Kalk",
        fw("boden.organisch.by", "Vorsicht vor großen Mengen", T("Vor Rüben keine größeren Mengen Stallmist, Stroh oder Gründüngung einarbeiten, wenn Winter oder Frühjahr trocken sind (Springschwänze, Tausendfüßler). Standortgerecht kalken, damit der Boden nicht verkrustet."),
           LS, "Steckbriefe Springschwänze und Tausendfüßler", region="BY"),
        fw("boden.organisch.bodenschluss", "Bodenschluss", T("Zur Saat auf guten Bodenschluss achten."), LS, "Steckbrief Tausendfüßler", region="BY")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
def sorte(name, kid, seite, fussnoten, noten, jahr):
    m = [fw(f"bsp.{kid}.typ", "Sortentyp und Zulassung", T(f"Monogerm, rizomaniatolerant; zugelassen {jahr}" + (f"; {fussnoten}" if fussnoten else "")),
            BSL, f"Sortenübersicht Zuckerrübe, S. {seite}")]
    for key, bez, note in noten:
        m.append(fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, f"Sortenübersicht Zuckerrübe, S. {seite}", einheit="Note 1–9"))
    return {"name": name, "merkmale": m}
N = lambda cerc, mehl, rost, rfm, bze, zg, kna, amino: [
    ("cercospora", "Anfälligkeit für Cercospora", cerc), ("mehltau", "Anfälligkeit für Mehltau", mehl), ("rost", "Anfälligkeit für Rost", rost),
    ("ruebenmasse", "Rübenfrischmasse", rfm), ("bze", "Bereinigter Zuckerertrag", bze), ("zg", "Zuckergehalt", zg),
    ("kna", "Kalium + Natrium", kna), ("amino", "Aminostickstoff", amino)]

aussaat = {
  "einleitung": "Rüben werden früh im Jahr gesät; eine frühe Saat und rasche Jugendentwicklung helfen gegen Rübenfliege, Erdflöhe und Blattläuse. Für Saatstärke und Saattiefe fand sich in den frei erreichbaren Quellen keine Zahl.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.de", "Übliche Saatzeit", T("Zu Beginn des phänologischen Erstfrühlings."), DWDH, DH2),
        fw("aussaat.saatzeit.dwd", "Beobachtete Bestellung (DWD-Meldungen 2015–2024)",
           T("Median 4. April; die mittlere Hälfte der Meldungen lag zwischen 27. März und 12. April."), DQ, "Jahresmelder Zuckerrübe, Phase Bestellung (BBCH 00)",
           hinweis="Beobachtete Termine, keine Empfehlung. Eigene Auswertung der DWD-Rohdaten."),
        fw("aussaat.saatzeit.by", "Frühe Saat", T("Frühe Saat und gutes Saatbett verschaffen den Rüben einen Wachstumsvorsprung vor Rübenfliege und Erdflöhen und fördern die Altersresistenz gegen virusbedingte Vergilbung."),
           LS, "Steckbriefe Rübenfliege, Erdflöhe und Blattläuse", region="BY")),
    ang("aussaat.saatstaerke", "Saatstärke und Ablage",
        fw("aussaat.saatstaerke.de", "Ablageweite in der Reihe (bei 45 cm Reihenabstand)", S(19, 23), "liz-saatgutrechner", "Tabelle Bestandesdichten", einheit="cm",
           hinweis="Spanne der Tabellenzeilen im Rechner; in Klammern nennt die Tabelle für 50 cm Reihenabstand 17,1–20,7 cm."),
        fw("aussaat.saatstaerke.einheiten", "Aussaatmenge", S(0.97, 1.17), "liz-saatgutrechner", "Tabelle Bestandesdichten", einheit="Einheiten/ha",
           hinweis="Ohne Überlappungen bei der Saat; je kleiner die Ablageweite, desto mehr Saatgut."),
        fw("aussaat.saatstaerke.bestand", "Anzustrebende Bestandesdichte", S(85000, 92000), "liz-saatgutrechner", "Tabelle Bestandesdichten, farbige Markierung", einheit="Pflanzen/ha",
           hinweis="Aus der Farbmarkierung der Tabelle abgelesen (kräftig markierte Felder rund 84.700–91.800). Heller markierte Nachbarfelder reichen von rund 80.800 bis 96.000; die Tabelle erklärt die zwei Farbtöne nicht. Bitte am Original prüfen."),
        fw("aussaat.saatstaerke.endabstand", "Endabstandssaat", T("Wo Drahtwürmer oder Moosknopfkäfer drohen, möglichst keine Endabstandssaat; lückige Bestände werden zudem bevorzugt von Blattläusen besiedelt."),
           LS, "Steckbriefe Drahtwürmer, Moosknopfkäfer und Blattläuse", region="BY")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.de", "Ablagetiefe", KA("In den gelesenen Quellen keine Saattiefe für Zuckerrüben gefunden; die einschlägigen LIZ-Broschüren (z. B. Sägeräte-Check) sind nur mit Login zugänglich."),
           LS, "Rübenschädlinge – Integrierter Pflanzenschutz", einheit="cm", region="BY")),
  ],
  "sortenkriterien": [
    ang("sorte.grund", "Grundeigenschaften",
        fw("sorte.grund.de", "Monogerm und rizomaniatolerant", T("Die Sortenübersicht enthält monogerme, rizomaniatolerante Sorten; Saatgut rizomaniaanfälliger Sorten wird in Deutschland nicht mehr angeboten. Der Zuckergehalt wurde durch Züchtung von etwa 3 auf rund 20 % gesteigert."),
           BSL, f"Sortenübersicht und {BSLE} (S. 290, 313)")),
    ang("sorte.nematoden", "Nematoden: tolerant oder resistent",
        fw("sorte.nematoden.tolerant", "Tolerante Sorten", T("Tolerante Sorten sichern den Ertrag unter Befall; auf Schwerbefallsflächen liefern sie rund 20 % mehr bereinigten Zuckerertrag als anfällige Sorten, senken die Nematodenzahl aber nicht."),
           BSL, f"{BSLE} (S. 313, 315)"),
        fw("sorte.nematoden.resistent", "Resistente Sorten", T("Resistente Sorten senken die Nematodenpopulation. Weil die Resistenz auf nur einem Gen beruht, sollten sie nicht zu häufig auf derselben Fläche stehen."),
           BSL, f"{BSLE} (S. 314–315)")),
    ang("sorte.krankheiten", "Weitere Toleranzen",
        fw("sorte.krankheiten.sbr", "SBR und Vergilbungsviren", T("Toleranz gegen den Krankheitskomplex SBR und gegen Vergilbungsviren ist in der Sortenübersicht per Fußnote gekennzeichnet; die erste virustolerante Sorte wurde 2023 zugelassen."),
           BSL, f"{BSLE} (S. 315–316)"),
        fw("sorte.krankheiten.rhizoctonia", "Rhizoctonia", T("Unter künstlicher Schwerstinfektion sterben bei weniger anfälligen Sorten im Mittel rund 20 % der Rüben ab, bei den besten 12–15 %, bei der anfälligen Vergleichssorte etwa 50 %."),
           BSL, f"{BSLE} (S. 316–317)"),
        fw("sorte.krankheiten.rhizoctonia.by", "Rhizoctonia-tolerante Sorten bei geringem Befall", T("In Jahren mit für den Pilz ungünstiger Witterung und auf Flächen mit geringem Befallsdruck liegt das Ertragspotenzial toleranter Sorten bis zu 20 % unter dem anfälliger Sorten."),
           SRF, "Abschnitt Kontrollmöglichkeiten", region="BY"),
        fw("sorte.krankheiten.cercospora", "Cercospora", T("Geringer anfällige Sorten helfen, Fungizide einzusparen."), BSL, f"{BSLE} (S. 317)")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 – keine Sortenempfehlung. Noten 1–9: niedrige Noten bedeuten eine geringe, hohe eine starke Ausprägung. Bei Krankheitsanfälligkeit, Kalium + Natrium und Aminostickstoff sind niedrige Noten günstig, bei Masse, Zuckerertrag und Zuckergehalt hohe.",
  "beispielsorten": [
    sorte("Bertida KWS", "bertida-kws", 290, "Toleranz gegen Rübennematoden", N(2, 3, 4, 8, 9, 6, 4, 4), 2025),
    sorte("BTS 2030", "bts-2030", 290, None, N(3, 3, 5, 9, 8, 5, 3, 3), 2023),
    sorte("Lorenza KWS", "lorenza-kws", 291, "Toleranz gegen Rübennematoden und gegen den Krankheitskomplex SBR", N(2, 3, 5, 7, 8, 7, 4, 4), 2025),
  ],
}

# ---------------- 4 Nährstoffe ----------------
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
LFLB = "lfl-basisdaten"
naehr = {
  "einleitung": "Der N-Bedarfswert gilt für 650 dt/ha Rüben. Zuckerrüben haben einen geringen Schwefel-, aber einen hohen Borbedarf; Bormangel führt zur Herz- und Trockenfäule.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        duev("n.bedarf.de", "Zuckerrübe bei 650 dt/ha", Z(170), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 650 dt/ha – keine Düngeempfehlung.")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Der Düngebedarf ergibt sich erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 100 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha brauchen die Zustimmung der zuständigen Behörde."),
            duev("n.ertrag.ab", "Mindestabschlag je 100 dt/ha Minderertrag", Z(15), "Anlage 4, Tabelle 3")),
        ang("n.nmin", "Verfügbarer Stickstoff im Boden (Nmin)",
            duev("n.nmin.de", "Abschlag", T("Der im Frühjahr gemessene oder nach Richtwerten angesetzte Nmin-Gehalt wird abgezogen."),
                 "§ 4 Absatz 1 Nr. 3 und Absatz 4", einheit=None),
            fw("n.nmin.by", "Probenahmetiefe", T("Mindestens 60 cm; der Nmin-Wert wird bis 90 cm berechnet."), LFLD,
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
    ang("naehr.n", "Stickstoff im Erntegut",
        fw("naehr.n.ruebe", "Rübe", Z(0.18), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="Rübe mit 23 % Trockenmasse."),
        fw("naehr.n.blatt", "Blatt", Z(0.40), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY")),
    ang("naehr.p", "Phosphat (P₂O₅)",
        fw("naehr.p.ruebe", "Rübe", Z(0.10), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.blatt", "Blatt", Z(0.11), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY")),
    ang("naehr.k", "Kalium (K₂O)",
        fw("naehr.k.ruebe", "Rübe", Z(0.25), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.blatt", "Blatt", Z(0.71), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY")),
    ang("naehr.mg", "Magnesium (MgO)",
        fw("naehr.mg.ruebe", "Rübe", Z(0.08), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.blatt", "Blatt", Z(0.10), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY")),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.leicht", "Düngebedarf, leichte Böden", S(10, 20), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Zuckerrüben gehören zu den Kulturen mit geringem Schwefelbedarf."),
        fw("naehr.s.mittel", "Düngebedarf, mittlere Böden", S(0, 10), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.schwer", "Düngebedarf, schwere Böden", Z(0), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.pflanze", "Ausreichender Gehalt in der Pflanze", T("Mehr als 0,30 % S in der Trockenmasse der Blattspreiten aus dem mittleren Blattkranz zum Bestandesschluss."),
           LFLD, "Tabelle 15 (S. 34)", region="BY")),
    ang("naehr.bor", "Bor (B)",
        fw("naehr.bor.mangel", "Bormangel", T("Rüben haben einen hohen Borbedarf. Mangel zeigt sich als Herz- und Trockenfäule, besonders nach hoher Aufkalkung, in trockenen Jahren und auf kalkreichen, stark tonhaltigen oder sandigen Böden."),
           LFLD, "Abschnitt Bor (S. 36)", region="BY"),
        fw("naehr.bor.leicht.a", "Bordüngung, leichte Böden, Gehaltsklasse A", S(1.0, 1.5), LFLD, "Tabelle 19 (S. 37)", einheit="kg B/ha", region="BY",
           hinweis="Gehaltsklasse C: 0,5 kg B/ha; Klasse E: keine Bordüngung."),
        fw("naehr.bor.schwer.a", "Bordüngung, mittlere und schwere Böden, Gehaltsklasse A", S(1.0, 2.5), LFLD, "Tabelle 19 (S. 37)", einheit="kg B/ha", region="BY",
           hinweis="Gehaltsklasse C: 0,5–1,0 kg B/ha; Klasse E: keine Bordüngung."),
        fw("naehr.bor.entzug", "Borentzug mit der Rübe (600 dt/ha)", S(250, 350), LFLD, "Tabelle 17 (S. 36)", einheit="g B/ha", region="BY")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"; KN = "Zuckerrübe"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Beta-Rüben, S. {seite}")
def m(id, bez, text, quelle, fund, region="BY"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
dwd = lambda *a: K.dwd(DQ, KN, *a)

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Samen über das Austreten der Keimwurzel aus Samen bzw. Pille (BBCH 05) und den Keimspross (BBCH 07) bis zum Auflaufen (BBCH 09).", 46),
   "zeitraum": dwd("00", "Bestellung", "00", "04.04.", "27.03.", "12.04."),
   "massnahmen": [m("00.saat", "Aussaat", "Früh säen und ein gutes Saatbett schaffen; bei Drahtwurm- oder Moosknopfkäfer-Gefahr möglichst keine Endabstandssaat.", LS, "Steckbriefe Rübenfliege, Drahtwürmer, Moosknopfkäfer")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Keimblätter waagerecht entfaltet, erstes Laubblatt stecknadelkopfgroß (BBCH 10); erstes Laubblatt erbsengroß (BBCH 11); danach je ein Laubblatt mehr bis 9 und mehr (BBCH 19).", 46),
   "zeitraum": dwd("10", "Auflaufen", "10", "25.04.", "18.04.", "03.05."),
   "massnahmen": [m("10.erdfloh", "Erdflöhe", "Ab April Fensterfraß an den Blättern; Schwelle: 20 % der Blattfläche zerstört und weiterer Fraß. Nur bis etwa zum 6. Laubblatt bedeutsam.", LS, "Steckbrief Erdflöhe"),
                  m("10.fliege", "Rübenfliege", "Eiablage ab Anfang Mai. Schwelle: durchschnittlich zwei minierende Maden je Blatt bis zum 6. Laubblatt.", LS, "Steckbrief Rübenfliege"),
                  m("10.laus", "Blattläuse", "Zuflug im Mai. Schwelle Grüne Pfirsichblattlaus: eine Laus auf zehn Pflanzen; Warndienst beachten.", LS, "Steckbrief Blattläuse"),
                  m("10.sh", "Unkraut in der Jugend", "Unkrautkonkurrenz im Jugendstadium konsequent beseitigen; auf vielen Betrieben gewinnt die mechanische Unkrautbekämpfung an Bedeutung.", LKS, "Abschnitt Pflanzenschutz", region="SH")]},
  {"code": "31–39", "name": "Rosettenwachstum (Bestandesschluss)",
   "beschreibung": bb("30", "Beginn des Bestandesschlusses, wenn 10 % der Pflanzen sich zwischen den Reihen berühren (BBCH 31), 50 % (BBCH 35) bis über 90 % (BBCH 39).", 47),
   "zeitraum": dwd("30", "Bestand geschlossen", "35", "10.06.", "03.06.", "16.06."),
   "massnahmen": [m("30.wasser", "Wasserversorgung", "Mit dem Bestandesschluss beginnt eine Zeit hoher Verdunstung und großen Wasserbedarfs.", DWDH, DH3, region="DE"),
                  m("30.laus", "Schwarze Rübenlaus", "Schwelle: 20 % der Pflanzen befallen, bei Reihenschluss 50 %.", LS, "Steckbrief Blattläuse"),
                  m("30.schwefel", "Schwefel prüfen", "Pflanzenanalyse zum Bestandesschluss: mehr als 0,30 % S in den mittleren Blättern gilt als ausreichend.", LFLD, "Tabelle 15 (S. 34)")]},
  {"code": "40–49", "name": "Entwicklung des Rübenkörpers",
   "beschreibung": bb("40", "Der Rübenkörper wächst, bis er bei BBCH 49 die erntefähige Größe erreicht hat.", 47),
   "zeitraum": dwd("40", "Ernte", None, "12.10.", "30.09.", "25.10."),
   "massnahmen": [m("40.faeule", "Späte Rübenfäule beobachten", "Ab Juli auf nesterweise Welke und sternförmig abgelegte Blätter achten, zuerst entlang von Fahrgassen und in Senken.", SRF, "Abschnitt Symptome"),
                  m("40.sbr", "SBR", "Ab August können Symptome von SBR auftreten; sie ähneln Vergilbungsviren und Trockenstress, deshalb im Labor abklären lassen.", BSL, f"{BSLE} (S. 315)", region="DE"),
                  m("40.kampagne", "Ernte und Kampagne", "Die Zuckerrübenkampagne beginnt nach den Verträgen der Zuckerfabriken etwa ab der zweiten Septemberdekade.", DWDH, DH3, region="DE")]},
]
bbch = {"einleitung": "Entwicklungsstadien im ersten Standjahr nach BBCH-Skala mit beobachtetem Zeitraum (DWD) und den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen). Schossen und Blüte folgen erst im zweiten Jahr und spielen im Rübenanbau keine Rolle.",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
ks, eppo = K.ks, K.eppo
def ka_ks(eintrag, felder, quelle, fund, grund, region="DE"):
    for f in felder:
        bez = "Erkennungsmerkmale" if f == "erkennung" else "Zeitraum und Befallsbedingungen"
        eintrag[f] = fw(f"ks.{eintrag['id']}.{f}", bez, KA(grund), quelle, fund, region=region)
    return eintrag
def erreger(id, text, quelle, fund, region="BY"):
    return fw(f"ks.{id}.erreger", "Erreger (wissenschaftlicher Name)", T(text), quelle, fund, region=region)

cercospora = ka_ks(ks("cercospora", "Cercospora-Blattflecken", "Krankheit", eppo("CERCBE", "Cercospora beticola", "cercospora"), BSL, f"{BSLE}, Anfälligkeit für Cercospora (S. 317)",
     "-", "-",
     [fw("ks.cercospora.vorbeugung.1", "Vorbeugung", T("Geringer anfällige Sorten wählen; das spart Fungizide und verlängert die Zeit für die Behandlungsentscheidung."), BSL, f"{BSLE}, Anfälligkeit für Cercospora (S. 317)"),
      fw("ks.cercospora.vorbeugung.2", "Hinweis", T("Die wichtigste Blattkrankheit der Rübe in Schleswig-Holstein; der Erreger hat deutschlandweit gegen viele Fungizid-Wirkstoffe Resistenzen entwickelt."), LKS, "Abschnitt Pflanzenschutz", region="SH")], region="DE"),
     ["erkennung"], BSL, f"{BSLE}, Anfälligkeit für Cercospora (S. 317)",
     "Die gelesenen Quellen beschreiben kein Schadbild; die LIZ-Broschüre zu Blattkrankheiten ist nur mit Login zugänglich.")
cercospora["zeitraum"] = fw("ks.cercospora.zeitraum", "Zeitraum und Befallsbedingungen",
     T("Im LIZ-Monitoring 2026 breitete sich der Befall vor allem von August bis Mitte September aus. Anfang September war auf unbehandelten Kontrollflächen etwa jedes zweite Blatt befallen, 2025 über 80 % und 2024 fast alle Blätter."),
     "liz-blattkrankheiten-2026", "Abschnitt Befallsausbreitung", hinweis="Beobachtung eines Jahres im LIZ-Einzugsgebiet, kein allgemeiner Zeitraum.")
mehltau = ka_ks(ks("mehltau", "Echter Mehltau", "Krankheit", eppo("ERYSBE", "Erysiphe betae", "mehltau"), BSL, f"{BSLE}, Anfälligkeit für Mehltau (S. 317)",
     "-", "-",
     [fw("ks.mehltau.vorbeugung.1", "Vorbeugung", T("Sorten mit sehr geringer Mehltauanfälligkeit wählen; starker Befall kann nennenswerte Ertragsausfälle bringen."), BSL, f"{BSLE}, Anfälligkeit für Mehltau (S. 317)")], region="DE"),
     ["erkennung", "zeitraum"], BSL, f"{BSLE}, Anfälligkeit für Mehltau (S. 317)",
     "Die gelesenen Quellen beschreiben kein Schadbild. Laut Bundessortenamt tritt Mehltau relativ häufig auf, laut LKSH in Schleswig-Holstein nur selten stark.")

eintraege = [
  cercospora,
  mehltau,
  ks("rhizoctonia", "Späte Rübenfäule (Rhizoctonia)", "Krankheit", eppo("RHIZSO", "Rhizoctonia solani (Gruppe AG2-2)", "rhizoctonia"), SRF, "Abschnitte Symptome und Erregerbiologie",
     "Ab Juli scheinbar plötzliche Welke; an der Blattstielbasis Verbräunungen, dann sterben erst die älteren, später alle Blätter ab und legen sich sternförmig ab. Am Rübenkörper trockene, scharf begrenzte schwarzbraune Faulstellen, die von oben nach unten zusammenfließen („schwarze Rüben“). Befall in ovalen oder streifigen Nestern.",
     "Primärinfektionen im Mai/Juni bei feuchtwarmem Boden; Pilzwachstum ab 15 °C, Optimum 25–30 °C. Verdichtung, Staunässe und Strohmatten verstärken die Symptome. Etwa 15 000 ha in Deutschland betroffen; Laborbestätigung nötig, da Verwechslung mit anderen Fäulen möglich.",
     ["Auf Befallsstandorten tolerante Sorten anbauen.", "Körnermais nicht direkt vor Zuckerrüben; weite Fruchtfolge mit wenigen Wirtspflanzen.",
      "Ernterückstände, vor allem Maisstoppeln, zerkleinern und einarbeiten.", "Bodenverdichtungen vermeiden, nicht in nassen Boden säen."]),
  ks("guertelschorf", "Gürtelschorf", "Krankheit", eppo("APHACO", "Aphanomyces cochlioides", "guertelschorf"), GS, "Einleitung und Abschnitt Typische Symptome",
     "Oberirdisch wirken die Pflanzen fast gesund; der Rübenkörper unter der Erde ist schorfig, borkenartig rau und oft dunkel, meist gürtelartig rund um die Rübe, dadurch eingeschnürt und verformt. Oft erst bei der Ernte bemerkt.",
     "Der Erreger breitet sich mit schwimmenden Sporen im wassergesättigten Boden aus; hohe Befallsgrade in nassen Sommern und auf verdichteten Böden mit Staunässe.",
     ["Bodenstruktur und Durchlüftung fördern, Staunässe verhindern.", "Sortenunterschiede beachten und für gefährdete Schläge eine weniger anfällige Sorte wählen."]),
  ks("vergilbung", "Virusbedingte Vergilbung", "Krankheit", erreger("vergilbung", "Vergilbungsviruskomplex: Mildes Rübenvergilbungsvirus (BMYV), Chlorotisches Rübenvirus (BChV), Nekrotisches Rübenvergilbungsvirus (BYV); dazu Rübenmosaikvirus (BtMV)", VV, "Abschnitt Hauptverantwortlich sind drei Viren und Blattläuse"),
     VV, "Abschnitte zu den einzelnen Viren",
     "Gelbe bis orange Verfärbungen und Vergilbung, je nach Virus vor allem an oberen oder älteren Blättern; beim BYV zusätzlich rötliche bis bräunliche Punkt- und Strichnekrosen und kreisrunde Befallsnester im späten Frühjahr und Sommer. Verwechslung mit SBR möglich – Klärung nur im Labor.",
     "Übertragung durch Blattläuse, vor allem Grüne Pfirsichblattlaus und Schwarze Bohnenblattlaus; BMYV und BChV persistent, BYV semipersistent, BtMV in Sekunden. Milde Winter begünstigen die Läuse.",
     [fw("ks.vergilbung.vorbeugung.1", "Vorbeugung", T("Frühe Saat und rasche Jugendentwicklung, damit die Rüben ihre Altersresistenz gegen Vergilbung erreichen; lückige Bestände vermeiden."), LS, "Steckbrief Blattläuse", region="BY"),
      fw("ks.vergilbung.vorbeugung.2", "Vorbeugung", T("Sorten mit Toleranz gegen Vergilbungsviren nutzen (erste Zulassung 2023)."), BSL, f"{BSLE} (S. 316)")]),
  ks("sbr", "SBR (Syndrom der niedrigen Zuckergehalte)", "Krankheit", eppo("ARSEPH", "'Candidatus Arsenophonus phytopathogenicus'; seit etwa 2023 zusätzlich 'Candidatus Phytoplasma solani'", "sbr"),
     BSL, f"{BSLE}, Toleranz gegen SBR (S. 315)",
     "Ab August Aufhellungen zwischen den Blattadern älterer Blätter, lanzettliche, chlorotische Herzblätter, verbräunte Leitbündel und glasige Stellen im Rübenkörper; das Phytoplasma verursacht eher Blattwelke und gummiartige Rüben. Ähnelt Vergilbungsviren und Trockenstress – Nachweis im Labor.",
     "Übertragung ab dem Frühsommer durch die Schilf-Glasflügelzikade (Pentastiridius leporinus). Seit einigen Jahren im Südwesten Deutschlands bedeutend, breitet sich rasch aus und senkt Zuckergehalt und Zuckerertrag stark.",
     ["Tolerante Sorten anbauen (in der Sortenliste per Fußnote gekennzeichnet)."], region="DE"),
  ks("ruebenfliege", "Rübenfliege", "Schädling", eppo("PEGOHY", "Pegomya hyoscyami (Synonym: Pegomya betae)", "ruebenfliege"), LS, "Steckbrief Rübenfliege",
     "Zuerst dünne Fraßgänge (Minen) in Keim- und ersten Laubblättern, die länger und breiter werden und zusammenfließen; darin beinlose, walzenförmige Maden. Im Juli und Ende August wiederholt sich das Bild an älteren Blättern.",
     "Eiablage ab Anfang Mai an der Blattunterseite; Fraß etwa drei Wochen. Spätere Generationen schaden nicht mehr. Bis etwa 20 % zerstörte Blattfläche bleiben ohne wirtschaftlichen Schaden. Schwelle: im Mittel zwei minierende Maden je Blatt bis zum 6. Laubblatt.",
     ["Früh säen und ein gutes Saatbett schaffen, damit die Rüben vor Befallsbeginn einen Wachstumsvorsprung haben."]),
  ks("erdfloh", "Erdflöhe", "Schädling", erreger("erdfloh", "Erdflöhe (die Quelle nennt keine Art)", LS, "Steckbrief Erdflöhe"), LS, "Steckbrief Erdflöhe",
     "Bald nach dem Auflaufen weißliche, schüsselförmige Nagestellen auf der Blattoberseite (Fensterfraß), aus denen Löcher werden, die mit dem Blatt wachsen und einreißen. Verwechslung mit Moosknopfkäfer oder Wanzen möglich.",
     "Die am Waldrand überwinternden Käfer fliegen ab April in die auflaufende Saat. Nur bis etwa zum 6. Laubblatt bedeutsam; zügig wachsende Rüben überwachsen den Schaden. Schwelle: 20 % der Blattfläche zerstört und weiterer Fraß.",
     ["Früh säen und das Jugendwachstum fördern."]),
  ks("blattlaeuse", "Blattläuse", "Schädling", erreger("blattlaeuse", "Myzus persicae (Grüne Pfirsichblattlaus) und Aphis fabae (Schwarze Rübenlaus)", LS, "Steckbrief Blattläuse"),
     LS, "Steckbrief Blattläuse",
     "Junge Rüben mit stark gekräuselten Herzblättern; auf der Blattunterseite wachsende Kolonien, verschmutzte Blätter durch Honigtau. Nesterweises Vergilben zeigt Virusübertragung an.",
     "Beide Arten fliegen im Mai ein und besiedeln bevorzugt lückige Bestände; ab Mitte Juli kaum noch Vermehrung. Schwellen: Pfirsichblattlaus eine Laus auf zehn Pflanzen; Schwarze Rübenlaus 20 % befallene Pflanzen, bei Reihenschluss 50 %.",
     ["Lückige Bestände vermeiden.", "Früh säen und die Jugendentwicklung fördern (Altersresistenz gegen Vergilbung)."]),
  ks("nematoden", "Rübenzystennematode", "Schädling", eppo("HETDSC", "Heterodera schachtii", "nematoden"), LS, "Steckbrief Rübenzystennematoden",
     "Nesterweises Kümmern, rasches Welken der Blätter in der Mittagshitze, dichtes Wurzelgeflecht („Wurzelbart“) mit winzigen, erst weißen, dann gelbbraunen Zysten.",
     "Besonders auf warmen Böden und bei dichter Rüben- oder Rüben-Raps-Fruchtfolge; zwei Generationen im Jahr, Zysten bleiben viele Jahre lebensfähig. Schwellen: im Biotest zehn neue Zysten je Gefäß (etwa 10 % Ertragsverlust), im Auswaschverfahren über 1000 Eier und Larven je 100 cm³ Boden.",
     ["Einschleppung von Zysten mit Erde an Maschinen verhindern.", "Mindestens drei Jahre Abstand zwischen Rüben; bei dichter Rübenfolge kein Raps.", "Spezielle Ölrettichsorten als Zwischenfrucht.",
      fw("ks.nematoden.vorbeugung.4", "Vorbeugung", T("Nematodentolerante Sorten anbauen; sie bringen auf Befallsflächen rund 20 % mehr bereinigten Zuckerertrag."), BSL, f"{BSLE} (S. 313)")]),
  ks("kopfaelchen", "Rübenkopfälchen (Stängelälchen)", "Schädling", eppo("DITYDI", "Ditylenchus dipsaci", "kopfaelchen"), LS, "Steckbrief Rübenkopfälchen, Stängelälchen",
     "Verdickte und verdrehte Keimblätter; bei Zuckerrüben erst zur Ernte tiefreichende, schwarze, morsche Zonen in Höhe der Bodenoberfläche. Verwechslung mit Fäulen nach Verletzungen, Hohlherzigkeit oder Bormangel möglich.",
     "Gefährlich auf leichten, warmen Böden; Befall direkt nach der Keimung, stark begünstigt durch feuchten Boden. Mehrere Generationen im Jahr. Bei feuchtem Boden zur Keimung schaden schon wenige Tiere.",
     ["Unkräuter sorgfältig bekämpfen, weil viele Unkräuter Wirte sind.", "Bevorzugt Nichtwirtspflanzen anbauen (Weizen, Gerste, Kartoffeln).",
      fw("ks.kopfaelchen.vorbeugung.3", "Grenzen der Vorbeugung", T("Aushungern durch eine längere Fruchtfolge ist nicht möglich."), LS, "Steckbrief Rübenkopfälchen, Stängelälchen", region="BY")]),
  ks("drahtwurm", "Drahtwürmer", "Schädling", eppo("AGRISP", "Agriotes sp.", "drahtwurm"), LS, "Steckbrief Drahtwürmer",
     "Bald nach dem Auflaufen welken Rübenpflanzen rasch, fallen um und vertrocknen; die Wurzeln sind faserig durchgebissen. An älteren Rüben ringförmige Vertiefungen. Oft mehrere Pflanzen in der Reihe hintereinander an feuchteren Stellen.",
     "Drei- bis fünfjährige Entwicklung; Schäden lokal auf humosen Böden, nach Futterleguminosen und Wiesenumbruch, oft erst zwei bis drei Jahre danach. Schwelle: etwa eine Larve je m² in der Vorfrucht. Nach der Saat ist keine Bekämpfung mehr möglich.",
     ["Vorfrüchte auf absterbende Pflanzen kontrollieren.", "Bei Gefährdung keine Endabstandssaat.",
      fw("ks.drahtwurm.vorbeugung.3", "Vorbeugung", T("Günstige Fruchtfolgen sind gegen Drahtwürmer von großer Bedeutung."), LKS, "Abschnitt Pflanzenschutz", region="SH")]),
  ks("moosknopf", "Moosknopfkäfer", "Schädling", erreger("moosknopf", "Atomaria linearis", LS, "Steckbrief Moosknopfkäfer"), LS, "Steckbrief Moosknopfkäfer",
     "Lückiger Aufgang oder umfallende Jungpflanzen; am Wurzelkörper rasch schwärzende, runde Fraßlöcher, bei starkem Befall durchgebissene Wurzeln. Nach Starkregen und Verkrustung auch Lochfraß an den ersten Blättern.",
     "Käfer erscheinen meist Ende April zur Keimung; viele Käfer nach sehr trockenem, warmem Juni/Juli im Vorjahr. Besonders gefährdet sind Rüben nach Rüben und Feldseiten neben Rübenfeldern des Vorjahres.",
     ["Keinesfalls Rüben nach Rüben anbauen.", "Frohwüchsigkeit fördern: Kalk und Humus für die Bodengare, Verdichtungen vermeiden.", "In gefährdeten Lagen möglichst keine Endabstandssaat."]),
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage und Warndienst (z. B. Cercospora, Blattläuse) regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Den Erntetermin bestimmt vor allem die Kampagne der Zuckerfabrik. Bezahlt wird nach Zuckergehalt; Kalium, Natrium und Aminostickstoff mindern den Anteil an gewinnbarem Zucker.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt",
        fw("ernte.zeitpunkt.de", "Beginn der Kampagne", T("Etwa ab der zweiten Septemberdekade, nach den Verträgen der Zuckerfabriken; der Beginn schwankt mit der Witterung."), DWDH, DH3),
        fw("ernte.zeitpunkt.dwd", "Beobachteter Erntetermin (DWD 2015–2024)",
           T("Median 12. Oktober; die mittlere Hälfte der Meldungen lag zwischen 30. September und 25. Oktober."), DQ, "Jahresmelder Zuckerrübe, Phase Ernte",
           hinweis="Beobachtete Termine, eigene Auswertung."),
        fw("ernte.zeitpunkt.zucker", "Zuckereinlagerung im Herbst", Z(6), DWDH, DH3, einheit="°C Tagesmitteltemperatur",
           hinweis="Über dieser Temperatur lagern Rüben noch Zucker ein; Landwirte mit früher Lieferpflicht erhalten deshalb eine Frühlieferungsprämie.")),
    ang("ernte.qualitaet", "Qualitätsparameter",
        fw("ernte.qualitaet.de", "Beschriebene Merkmale", T("Zuckergehalt und bereinigter Zuckergehalt, Gehalte an Kalium + Natrium und Aminostickstoff; daraus ergibt sich der bereinigte Zuckerertrag."),
           BSL, "Sortenübersicht Zuckerrübe (S. 290)"),
        fw("ernte.qualitaet.gehalt", "Zuckergehalt heutiger Sorten", Z(20), BSL, f"{BSLE} (S. 313)", einheit="%",
           hinweis="Rundwert; durch Züchtung von ursprünglich etwa 3 % gesteigert."),
        fw("ernte.qualitaet.tm", "Trockenmasse der Rübe", Z(23), LFLB, "Tabelle 1a", einheit="%", region="BY")),
    ang("ernte.schaeden", "Qualitätsmindernde Krankheiten",
        fw("ernte.schaeden.by", "Fäulen", T("Späte Rübenfäule senkt Zuckergehalt und gewinnbaren Zucker und macht Partien weniger lagerfähig; auch Gürtelschorf mindert die Lagerfähigkeit."),
           SRF, "Abschnitt Wirtschaftliche Bedeutung", region="BY")),
    ang("ernte.lagerung", "Lagerung (Miete)",
        fw("ernte.lagerung.de", "Zuckerverluste in der Miete", T("Die Rübe atmet nach der Rodung weiter und verbraucht dabei Zucker, umso mehr, je wärmer es ist. Verletzte Rüben verlieren nach britischen Daten drei- bis viermal so viel Zucker wie unbeschädigte; Erde und Blattreste in der Miete behindern den Luftaustausch und lassen warme Stellen entstehen. Schonend roden und sauber lagern ist deshalb entscheidend."),
           "liz-miete-vlies", "Abschnitt Was in der Rübe passiert"),
        fw("ernte.lagerung.vlies", "Abdeckung mit Vlies", T("Vlies puffert die Temperatur, schützt vor Durchfrieren und Auftauen und vor Regen, lässt aber CO₂ und Feuchte entweichen. In kalten oder wechselhaften Lagerperioden kann es die Zuckerverluste auf weniger als die Hälfte senken."),
           "liz-miete-vlies", "Abschnitt Wo das Vlies ansetzt"),
        fw("ernte.lagerung.frost", "Frost", T("Gefroren gerodete Rüben sind weder lager- noch nach wenigen Tagen verarbeitungsfähig. Mieten für die Langzeitlagerung werden abgedeckt, bevor rübenschädigender Frost einsetzt; nach dem Frosteintritt nicht mehr abdecken."),
           "liz-mietenabdeckung-2026", "Meldung vom 23.11.2026", region="NW",
           hinweis="Aktuelle Meldung für das Rheinland; Termine und Fristen gelten nur für die Kampagne 2026."),
        fw("ernte.lagerung.temp", "Lagertemperatur und Lagerdauer", KA("Keine Zahlenwerte zu Temperatur oder Lagerdauer gefunden; die LIZ-Broschüre „Ernte und Lagerung“ ist nur mit Login zugänglich."),
           "liz-miete-vlies", "Hinweis auf die Broschüre „Ernte und Lagerung“")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['zr.standort.fruchtfolge.rhizoctonia', 'zr.standort.fruchtfolge.moosknopf', 'zr.standort.fruchtfolge.nematoden']
standort["folgefrucht"] = ['ww.standort.vorfrucht.sh', 'zr.standort.vorfruchtwert.ohne', 'zr.standort.vorfruchtwert.mit']

kultur = {"id": "zuckerruebe", "name": "Zuckerrübe", "lateinisch": "Beta vulgaris var. altissima", "reihenfolge": 6,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
