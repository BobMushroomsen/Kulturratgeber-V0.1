"""Erzeugt data/wintertriticale.json. Aufruf: python3 scripts/wintertriticale-erzeugen.py data/quellen.json data/wintertriticale.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "wt", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018",
    "lfl-triticale-ueberblick": "2026", "lfl-ipz-triticale": "2026", "lksh-lsv-triticale-2026": "2026"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-getreide-2026"; RK = "lfl-roggenkrankheiten"; GK = "lfl-gerstenkrankheiten"; LS = "lfl-getreideschaedlinge"
WK = "lfl-weizenkrankheiten"; WDV = "lfl-wdv"; WDVF = "Abschnitte Schadbild, Epidemiologie und Bekämpfung"
UB = "lfl-triticale-ueberblick"; UBF = "Überblick aus der Praxis"; IPZ = "lfl-ipz-triticale"
GPS = "lfl-gps-getreide"; GPSF = "Abschnitt Anbau und Ernte der Sortenversuche"
LKS = "lksh-wintertriticale"; LKSP = "Abschnitt Pflanzenschutz"; LSV = "lksh-lsv-triticale-2026"
LFLB = "lfl-basisdaten"; LFLD = "lfl-leitfaden-duengung"

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Triticale ist eine Kreuzung aus Weizen und Roggen. Sie wird vor allem als Futtergetreide und zunehmend als Ganzpflanzensilage für Biogas angebaut. Für Boden- und Klimaansprüche fehlt bisher eine belegte Quelle.",
  "angaben": [
    ang("standort.boden", "Boden und Klima",
        fw("standort.boden.de", "Ansprüche an Boden und Klima", KA("In den gelesenen Quellen keine eigene Angabe für Triticale gefunden."),
           IPZ, "Seite Triticale", region="BY")),
    ang("standort.nutzung", "Nutzung",
        fw("standort.nutzung.by", "Korn und Ganzpflanzensilage", T("In Bayern stand 2026 etwa ein Drittel der Wintertriticale für Ganzpflanzensilage; Sommertriticale hat nur geringe Bedeutung."),
           UB, UBF, region="BY"),
        fw("standort.nutzung.gps", "Getreide-GPS in Maisfruchtfolgen", T("Wintergetreide als Ganzpflanzensilage bedeckt den Boden im Winter, mindert Auswaschung und Erosion und lockert maisbetonte Fruchtfolgen auf."),
           GPS, "Einleitung", region="BY")),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.halmbruch", "Anbaupause gegen Halmbruch", T("Nach mindestens zweijähriger Pause der anfälligen Arten Weizen und Triticale sinkt das Befallsrisiko deutlich; enge Wintergetreidefolgen fördern die Krankheit."),
           WK, "Steckbrief Halmbruchkrankheit", region="BY"),
        fw("standort.fruchtfolge.fusarium", "Mais als Vorfrucht", T("Maisstoppeln auf der Bodenoberfläche erhöhen bei feucht-warmer Witterung zur Blüte das Risiko für Ährenfusarium und Pilzgifte."),
           UB, UBF, region="BY"),
        fw("standort.fruchtfolge.schneeschimmel", "Schneeschimmel-Lagen", T("In Lagen mit alljährlichem Schneeschimmel Sommer- statt Wintergetreide anbauen."),
           RK, "Steckbrief Schneeschimmel", region="BY")),
    ang("standort.vorfruchtwert", "N-Abschlag bei der Folgekultur",
        fw("standort.vorfruchtwert.duev", "Nach Getreide", Z(0), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Stoppeln und Ausfallgetreide sorgfältig einzuarbeiten ist die wichtigste vorbeugende Maßnahme gegen Halmbruch, Schneeschimmel, Rhynchosporium, Mehltau und Verzwergungsviren.",
  "angaben": [
    ang("boden.stoppel", "Stoppelbearbeitung",
        fw("boden.stoppel.by", "Ernterückstände", T("Stoppeln sorgfältig einarbeiten und die Stoppelrotte beschleunigen."), RK, "Steckbriefe Halmbruchkrankheit und Rhynchosporium", region="BY"),
        fw("boden.stoppel.ausfall", "Ausfallgetreide", T("Aufgelaufenes Ausfallgetreide vernichten und benachbarte Grasraine im Herbst mähen; beides mindert Verzwergungsviren."), WDV, WDVF, region="BY"),
        fw("boden.stoppel.mutterkorn", "Mutterkorn", T("Ausgefallene Mutterkörner tief einpflügen."), RK, "Steckbrief Mutterkorn", region="BY")),
    ang("boden.ungras", "Unkraut und Ungras",
        fw("boden.ungras.sh", "Wichtigste Arten", T("Unter den Ungräsern hat der Windhalm die größte Bedeutung, auf besseren Standorten auch Ackerfuchsschwanz. Bei den Unkräutern stehen Kamille, Vogelmiere, Ehrenpreis, Ackerstiefmütterchen und Klettenlabkraut im Vordergrund."),
           LKS, LKSP, region="SH"),
        fw("boden.ungras.by", "Quecken und Ungräser", T("Quecken und andere Ungräser in allen Gliedern der Fruchtfolge bekämpfen (Schneeschimmel, Halmbruch, Mutterkorn)."),
           RK, "Steckbriefe Schneeschimmel, Halmbruchkrankheit und Mutterkorn", region="BY")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
def sorte(name, kid, noten):
    return {"name": name, "merkmale": [fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, "Tabelle Wintertriticale, S. 102", einheit="Note 1–9")
                                       for key, bez, note in noten]}
N = lambda lager, mehltau, septoria, gelb, braun, fus, ke1, ke2: [
    ("lager", "Neigung zu Lager", lager), ("mehltau", "Anfälligkeit für Mehltau", mehltau),
    ("septoria", "Anfälligkeit für Blattseptoria", septoria), ("gelbrost", "Anfälligkeit für Gelbrost", gelb),
    ("braunrost", "Anfälligkeit für Braunrost", braun), ("fusarium", "Anfälligkeit für Ährenfusarium", fus),
    ("ertrag1", "Kornertrag Stufe 1 (ohne Fungizid und Wachstumsregler)", ke1), ("ertrag2", "Kornertrag Stufe 2 (praxisüblich)", ke2)]

aussaat = {
  "einleitung": "Triticale nicht zu früh säen: frühe Saaten fördern Mehltau, Halmbruch, Schneeschimmel, Fritfliege und Verzwergungsviren. Für Saatstärke und Saattiefe fehlt bisher eine belegte Quelle.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.by", "Nicht zu früh säen", T("Keine zu frühe Triticalesaat; Wintergetreide nicht zu früh, zu dicht und zu tief säen."),
           RK, "Steckbriefe Mehltau und Halmbruchkrankheit", region="BY"),
        fw("aussaat.saatzeit.gps", "Saattermin in den GPS-Sortenversuchen", T("In den bayerischen GPS-Sortenversuchen wird in der Regel Ende September bis Anfang Oktober gesät."),
           GPS, GPSF, region="BY", hinweis="Versuchspraxis, keine allgemeine Empfehlung."),
        fw("aussaat.saatzeit.dwd", "Beobachtete Bestellung (DWD)", KA("Der DWD beobachtet Triticale nicht."),
           "dwd-phaenologie", "Jahresmelder Kulturpflanzen")),
    ang("aussaat.saatstaerke", "Saatstärke",
        fw("aussaat.saatstaerke.de", "Saatstärke", KA("In den gelesenen Quellen keine Angabe für Triticale gefunden."), IPZ, "Seite Triticale", einheit="keimfähige Körner/m²", region="BY")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.de", "Ablagetiefe", KA("In den gelesenen Quellen keine Angabe für Triticale gefunden."), IPZ, "Seite Triticale", einheit="cm", region="BY")),
    ang("aussaat.saatgut", "Saatgut",
        fw("aussaat.saatgut.sh", "Ziel der Beizung", T("Die Beizung richtet sich bei Triticale vor allem gegen Schneeschimmel."), LKS, LKSP, region="SH"),
        fw("aussaat.saatgut.by", "Gesundes Saatgut", T("Saatgut aus gesund abgereiften, nicht lagernden Beständen, scharf gereinigt und möglichst zertifiziert; frei von Mutterkorn."),
           RK, "Steckbriefe Schneeschimmel und Mutterkorn", region="BY")),
  ],
  "sortenkriterien": [
    ang("sorte.kriterien", "Wichtige Merkmale",
        fw("sorte.kriterien.by", "Ertrag beider Stufen, Standfestigkeit, Resistenz", T("Neben dem Ertrag der intensiven Stufe auch das Ergebnis der extensiven Stufe, die Standfestigkeit und die Resistenzen berücksichtigen. In Jahren mit wenig Krankheit und Lager ist der Anbau ohne Wachstumsregler und Fungizide oft wirtschaftlicher, besonders mit gesunden, standfesten Sorten."),
           UB, UBF, region="BY")),
    ang("sorte.fusarium", "Fusariumresistenz",
        fw("sorte.fusarium.by", "Weniger Pilzgift durch Sortenwahl", T("Mittel bis gering anfällige Sorten halbierten in Versuchen des Bundessortenamts den DON-Gehalt nahezu; Bicross und Cedrico mit guter Resistenz senkten ihn um etwa zwei Drittel. Schweinehalter sollten fusariumresistentere Sorten wählen."),
           UB, UBF, region="BY")),
    ang("sorte.krankheit", "Krankheiten und Sorte",
        fw("sorte.krankheit.sh", "Schleswig-Holstein", T("Wichtig sind vor allem Echter Mehltau und Gelbrost; der Befall hängt stark von der Sorte ab."), LKS, LKSP, region="SH")),
    ang("sorte.stufen", "Ertragsnoten lesen",
        fw("sorte.stufen.de", "Behandlungsstufen", T("Stufe 1 ist der Anbau ohne Fungizid und Wachstumsregler, Stufe 2 der praxisübliche Anbau."),
           BSL, "Erläuterungen, Prüfmethodik (S. 20)"),
        fw("sorte.stufen.sh", "Landessortenversuche Schleswig-Holstein", T("Die Kammer veröffentlicht jährlich Relativerträge und Sortenempfehlungen für Geest und Hügelland."),
           LSV, "Relativerträge und Sortenempfehlung 2026", region="SH")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 – keine Sortenempfehlung. Noten 1–9: bei Lager und Krankheitsanfälligkeit sind niedrige Noten günstig, beim Kornertrag hohe.",
  "beispielsorten": [
    sorte("Bicross", "bicross", N(5, 4, 4, 2, 2, 3, 7, 7)),
    sorte("Lombardo", "lombardo", N(5, 3, 5, 5, 8, 5, 6, 7)),
    sorte("Lumaco", "lumaco", N(6, 2, 4, 2, 3, 4, 7, 7)),
    sorte("RGT Comebac", "rgt-comebac", N(6, 3, 4, 3, 2, 5, 9, 8)),
  ],
}

# ---------------- 4 Nährstoffe ----------------
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
naehr = {
  "einleitung": "Der N-Bedarfswert der Düngeverordnung gilt für 70 dt/ha Korn. Für Triticale als Ganzpflanzensilage nennt die LfL einen eigenen Wert.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        duev("n.bedarf.de", "Wintertriticale bei 70 dt/ha", Z(190), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 70 dt/ha – keine Düngeempfehlung."),
        fw("n.bedarf.gps.by", "Triticale-GPS bei 350 dt/ha (35 % TM)", Z(180), LFLB, "Tabelle 9a", einheit="kg N/ha", region="BY",
           hinweis="Ausgangswert für Ganzpflanzensilage – keine Düngeempfehlung.")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Der Düngebedarf ergibt sich erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 10 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha brauchen die Zustimmung der zuständigen Behörde."),
            duev("n.ertrag.ab", "Mindestabschlag je 10 dt/ha Minderertrag", Z(15), "Anlage 4, Tabelle 3")),
        ang("n.nmin", "Verfügbarer Stickstoff im Boden (Nmin)",
            duev("n.nmin.de", "Abschlag", T("Der im Frühjahr gemessene oder nach Richtwerten angesetzte Nmin-Gehalt wird abgezogen."),
                 "§ 4 Absatz 1 Nr. 3 und Absatz 4", einheit=None),
            fw("n.nmin.by", "Probenahmetiefe", T("Mindestens 60 cm; der Nmin-Wert wird bis 90 cm berechnet."), LFLB, "Tabelle 9a", region="BY")),
        ang("n.humus", "Hoher Humusgehalt",
            duev("n.humus.de", "Mindestabschlag bei mehr als 4 % Humus", Z(20), "Anlage 4, Tabelle 6")),
        ang("n.organisch", "Organische Düngung im Vorjahr",
            duev("n.organisch.de", "Abschlag für Nachwirkung", Z(10), "§ 4 Absatz 1 Nr. 5", einheit="% des Gesamt-N",
                 hinweis="Bei Kompost geringere Sätze (4 % bzw. 3 %).")),
        ang("n.vorfrucht", "Vorfrucht und Zwischenfrucht (Mindestabschläge)",
            duev("n.vorfrucht.gruenland", "Grünland, Dauerbrache, Luzerne, Klee, Kleegras, Rotationsbrache mit Leguminosen", Z(20), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.raps", "Raps, Körnerleguminosen, Kohlgemüse, Feldgras, Zuckerrüben ohne Blattbergung, Rotationsbrache ohne Leguminosen", Z(10), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.getreide", "Getreide, Silo- und Körnermais, Kartoffeln, Gemüse ohne Kohl", Z(0), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.zwischen", "Zwischenfrüchte", T("Je nach Art und ob die Zwischenfrucht abgefroren ist, gelten eigene Abschläge."), "Anlage 4, Tabelle 7", einheit=None)),
    ],
  },
  "angaben": [
    ang("naehr.herbst", "Stickstoff im Herbst",
        duev("naehr.herbst.de", "Herbstdüngung", T("Triticale gehört nicht zu den Kulturen, die nach der Ernte der Vorfrucht im Herbst noch Stickstoff erhalten dürfen; die Ausnahmen gelten nur für Zwischenfrüchte, Winterraps, Feldfutter und Wintergerste nach Getreide."),
             "§ 6 Absatz 8 und 9", einheit=None)),
    ang("naehr.verteilung", "Aufteilung der N-Gaben",
        fw("naehr.verteilung.gps", "GPS-Sortenversuche", T("Die N-Menge wird meist in zwei Gaben geteilt; der Schwerpunkt liegt auf der ersten Gabe zu Vegetationsbeginn, um die Bestockung anzuregen."),
           GPS, GPSF, region="BY", hinweis="Versuchspraxis für Ganzpflanzensilage."),
        fw("naehr.verteilung.korn", "Körnernutzung", KA("In den gelesenen Quellen keine Gabenteilung für Triticale zur Körnernutzung gefunden."), LKS, "Seite Wintertriticale", region="SH")),
    ang("naehr.n", "Stickstoff im Erntegut",
        fw("naehr.n.korn", "Korn", Z(1.65), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="Korn mit 86 % Trockenmasse, 12 % Rohprotein."),
        fw("naehr.n.stroh", "Stroh", Z(0.50), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY")),
    ang("naehr.p", "Phosphat (P₂O₅)",
        fw("naehr.p.korn", "Korn", Z(0.80), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.stroh", "Stroh", Z(0.30), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY")),
    ang("naehr.k", "Kalium (K₂O)",
        fw("naehr.k.korn", "Korn", Z(0.60), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.stroh", "Stroh", Z(1.70), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY")),
    ang("naehr.mg", "Magnesium (MgO)",
        fw("naehr.mg.korn", "Korn", Z(0.20), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.stroh", "Stroh", Z(0.20), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY")),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.allg", "Düngebedarf auf Mangelstandorten", S(10, 30), LFLD, "Abschnitt Schwefel (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Allgemeiner Wert für alle Kulturen, etwa in Höhe der Abfuhr. In Tabelle 16 ist Triticale nicht eigens genannt."),
        fw("naehr.s.pflanze", "Ausreichender Gehalt in der Pflanze", T("Wintergetreide: mehr als 0,30 % S in der Trockenmasse der ganzen oberirdischen Pflanze zu Schossbeginn bzw. im 1-Knoten-Stadium."),
           LFLD, "Tabelle 15 (S. 34)", region="BY")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Getreide, S. {seite}")
def m(id, bez, text, quelle, fund, region="BY"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
def kz(id):
    return fw(f"bbch.{id}.zeitraum", "Beobachteter Zeitraum", KA("Der DWD beobachtet Triticale nicht; eine andere Quelle für Zeiträume wurde nicht gefunden."),
              "dwd-phaenologie", "Jahresmelder Kulturpflanzen")

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Korn über Quellung, Keimwurzel und Keimscheide bis zum Auflaufen (BBCH 09): die Keimscheide durchbricht die Bodenoberfläche.", 18),
   "zeitraum": kz("00"),
   "massnahmen": [m("00.saat", "Aussaat", "Nicht zu früh, zu dicht und zu tief säen.", RK, "Steckbriefe Mehltau und Halmbruchkrankheit")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Erstes Blatt tritt aus der Keimscheide (BBCH 10); danach je ein entfaltetes Laubblatt pro Stufe bis 9 und mehr Blätter (BBCH 19).", 18),
   "zeitraum": kz("10"),
   "massnahmen": [m("10.zikaden", "Verzwergungsviren", "Ein warmer Herbst fördert die Zwergzikaden und damit Infektionen der jungen Saat; Monitoring-Hinweise im Herbst beachten.", WDV, WDVF),
                  m("10.blattlaeuse", "Blattläuse im Herbst", "Richtwert für Wintertriticale: 10 % befallene Pflanzen bei Saat bis 15. Oktober, 20 % bei späterer Saat.", "isip-blattlaus", "Bekämpfungsrichtwerte Winterweizen und Wintertriticale", region="DE"),
                  m("10.fritfliege", "Fritfliege", "Eiablage im Herbst an den Blattscheiden vom Keimblatt- bis zum Dreiblattstadium; frühe Herbstsaaten sind besonders gefährdet.", LS, "Steckbrief Fritfliege")]},
  {"code": "20–29", "name": "Bestockung",
   "beschreibung": bb("20", "Vom ersten sichtbaren Bestockungstrieb (BBCH 21) bis zur maximalen Zahl der Bestockungstriebe (BBCH 29).", 19),
   "zeitraum": kz("20"),
   "massnahmen": [m("20.schneeschimmel", "Nach der Schneeschmelze", "Auf reihen- oder nesterweise am Boden liegende, weißlich-rötlich überzogene Pflanzen achten (Schneeschimmel).", RK, "Steckbrief Schneeschimmel"),
                  m("20.n1", "1. N-Gabe", "In den GPS-Sortenversuchen liegt der Schwerpunkt auf der ersten Gabe zu Vegetationsbeginn.", GPS, GPSF)]},
  {"code": "30–39", "name": "Schossen",
   "beschreibung": bb("30", "Halme strecken sich (BBCH 30), Knoten werden sichtbar (BBCH 31–33). Mit BBCH 37 erscheint das Fahnenblatt, bei BBCH 39 ist es voll entwickelt.", 19),
   "zeitraum": kz("30"),
   "massnahmen": [m("30.mehltau", "Mehltau", "Bei Triticale ist in der Schossphase eine gefährliche Ausbreitung möglich. Kontrollschwelle in Anlehnung an das Weizenmodell Bayern: 60 % Befallshäufigkeit auf den Indikationsblättern.", RK, "Steckbrief Mehltau"),
                  m("30.schwefel", "Schwefelversorgung prüfen", "Richtwert für Wintergetreide zu Schossbeginn: mehr als 0,30 % S in der Trockenmasse der ganzen Pflanze.", LFLD, "Tabelle 15 (S. 34)"),
                  m("30.halmbruch", "Halmbruch", "Nach lange feuchtkühler Frühjahrswitterung auf eng begrenzte Verbräunungen an den Blattscheiden über dem Boden achten; Warndienst beachten.", RK, "Steckbrief Halmbruchkrankheit")]},
  {"code": "41–49", "name": "Ährenschwellen",
   "beschreibung": bb("40", "Blattscheide des Fahnenblattes verlängert sich und schwillt an (BBCH 41–45), öffnet sich (BBCH 47); bei BBCH 49 werden die ersten Grannen sichtbar.", 20),
   "zeitraum": kz("40"),
   "massnahmen": []},
  {"code": "51–59", "name": "Ährenschieben",
   "beschreibung": bb("50", "Ährenspitze tritt aus der Blattscheide (BBCH 51); bei BBCH 59 ist die Ähre vollständig sichtbar.", 20),
   "zeitraum": kz("50"),
   "massnahmen": [m("50.raine", "Feldraine", "Feldraine vor der Getreideblüte mähen, um Mutterkorn-Infektionen von Gräsern zu mindern.", RK, "Steckbrief Mutterkorn")]},
  {"code": "61–69", "name": "Blüte",
   "beschreibung": bb("60", "Erste Staubgefäße sichtbar (BBCH 61), Mitte der Blüte (BBCH 65), Ende der Blüte (BBCH 69).", 21),
   "zeitraum": kz("60"),
   "massnahmen": [m("60.fusarium", "Ährenfusarium", "Feucht-warme Witterung zur Blüte, besonders mit Maisstoppeln an der Oberfläche, erhöht das Risiko für Ährenfusarium und Pilzgifte; Warndienst beachten.", UB, UBF),
                  m("60.mutterkorn", "Mutterkorn", "Während der Blüte auf gelbliche Schleimtropfen an einzelnen Blüten achten.", RK, "Steckbrief Mutterkorn")]},
  {"code": "71–77", "name": "Fruchtentwicklung",
   "beschreibung": bb("70", "Körner wachsen von wässrigem Inhalt (BBCH 71) zur Milchreife; bei BBCH 75 haben alle Körner ihre endgültige Größe, Inhalt milchig.", 21),
   "zeitraum": kz("70"),
   "massnahmen": [m("70.gps", "GPS-Ernte vorbereiten", "Der richtige Silierzeitpunkt liegt je nach Witterung zwischen früher Milchreife und mittlerer Teigreife; in den Wochen davor regelmäßig den Trockensubstanzgehalt bestimmen.", GPS, GPSF)]},
  {"code": "83–89", "name": "Reife",
   "beschreibung": bb("80", "Teigreife (BBCH 85): Fingernageleindruck geht zurück. Gelbreife (BBCH 87): Eindruck bleibt. Vollreife (BBCH 89): Korn hart.", 22),
   "zeitraum": kz("80"),
   "massnahmen": [m("80.mutterkorn", "Mutterkorn trennen", "Stärker befallene Feldränder getrennt ernten und aufbereiten.", RK, "Steckbrief Mutterkorn")]},
  {"code": "92–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Totreife (BBCH 92): Korn lässt sich mit dem Daumennagel nicht mehr eindrücken. BBCH 99 bezeichnet das Erntegut.", 22),
   "zeitraum": kz("90"),
   "massnahmen": [m("90.stoppel", "Nach der Ernte", "Stoppeln sorgfältig einarbeiten, die Stoppelrotte beschleunigen und Ausfallgetreide beseitigen.", RK, "Steckbriefe Halmbruchkrankheit und Rhynchosporium")]},
]
bbch = {"einleitung": "Entwicklungsstadien nach BBCH-Skala mit den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen). Der DWD beobachtet Triticale nicht, daher fehlen die Zeiträume.",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
ks, eppo = K.ks, K.eppo
eintraege = [
  ks("mehltau", "Echter Mehltau", "Krankheit", eppo("ERYSGR", "Blumeria graminis", "mehltau"), RK, "Steckbrief Mehltau",
     "Watteartige weiße Pusteln auf Blattspreiten und -scheiden, später schmutzig bräunliche, abwischbare Beläge mit kleinen schwarzen Fruchtkörpern; befallene Flächen vergilben, stark befallene Blätter sterben ab.",
     "Bei Triticale gefährliche Ausbreitung vor allem in der Schossphase. Frühe Saat, mastige Bestände mit viel Stickstoff, windgeschützte feuchte Lagen und 15–22 °C ohne Starkregen fördern den Pilz.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten.", "Weniger anfällige Sorten wählen.", "Triticale nicht zu früh säen.", "Stickstoff bedarfsgerecht in mehreren Gaben düngen."]),
  ks("gelbrost", "Gelbrost", "Krankheit", eppo("PUCCST", "Puccinia striiformis", "gelbrost"), GK, "Steckbrief Gelbrost",
     "Gelb-orange Rostlager ohne deutlichen Hof, streifenförmig zwischen den Blattnerven, später auch auf Blattscheiden, Halmen, Spelzen und Grannen; befallene Teile vergilben erst in Streifen, dann großflächig. Bei Weizen und Triticale häufiger als bei Gerste.",
     "Befall im Vorjahr, Übersommerung auf Ausfallgetreide und ein milder Herbst und Winter begünstigen den Start. Feuchtes Frühjahr und feuchter Frühsommer mit 10–15 °C fördern ihn; über 20 °C wird der Pilz gehemmt.",
     ["Ausfallgetreide sorgfältig beseitigen.", "Stickstoff bedarfsgerecht düngen."]),
  ks("rhynchosporium", "Rhynchosporium-Blattflecken", "Krankheit", eppo("RHYNSE", "Rhynchosporium secalis", "rhynchosporium"), RK, "Steckbrief Rhynchosporium-Blattfleckenkrankheit",
     "Schon im Herbst, verstärkt im Frühjahr anfangs wässrig graugrüne, dann fahlgraue, große Flecken ohne dunklen Rand, die zu unregelmäßigen abgestorbenen Flächen zusammenwachsen.",
     "Bei Roggen und Triticale vor allem nach längeren feuchtkühlen Abschnitten; 10–20 °C und häufiger Regen. Frühe Saat, flache Stoppelbearbeitung und hohe Intensität fördern den Befall. Spürbare Schäden nur bei Befall der oberen Blätter.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten, für schnelle Stoppelrotte sorgen.", "Weniger anfällige Sorten wählen."]),
  ks("halmbruch", "Halmbruchkrankheit", "Krankheit", eppo("PSDCHE", "Oculimacula yallundae", "halmbruch"), RK, "Steckbrief Halmbruchkrankheit",
     "Im zeitigen Frühjahr eng begrenzte Verbräunungen an den Blattscheiden über dem Boden; zur Milchreife unscharf begrenzte Verbräunungen und Vermorschung an der Halmbasis, Notreife (Weißährigkeit) und umbrechende Halme.",
     "Enge Wintergetreidefolgen, feuchte mittlere bis schwere Böden, frühe Saat, dichte üppige Bestände und lange feuchtkühle Abschnitte (4–15 °C) fördern den Befall; über 20 °C im Bestand wird der Pilz gehemmt.",
     ["Stoppeln sorgfältig einarbeiten, Stoppelrotte beschleunigen.", "Nicht zu früh, zu dicht und zu tief säen.", "Ungräser in allen Fruchtfolgegliedern bekämpfen."]),
  ks("schneeschimmel", "Schneeschimmel", "Krankheit", eppo("MONGNI", "Microdochium nivale", "schneeschimmel"), RK, "Steckbrief Schneeschimmel",
     "Nach der Schneeschmelze liegen Pflanzen reihen- oder nesterweise am Boden, zuerst weißlich-rötlich überzogen, nach dem Abtrocknen schmutzig weiß. Der Erreger verursacht auch Keimlings-, Halmbasis-, Blatt- und Ährenerkrankungen.",
     "Auswinterungsschäden bei allen Wintergetreidearten, je nach Standort und Winter. Üppige Herbstentwicklung, Stress im Winter (verharschte Schneedecke, Kahlfrost) und lange Schneedecke auf ungefrorenem Boden fördern ihn.",
     ["Alle Getreideernterückstände sorgfältig einarbeiten.", "In Befallslagen Sommer- statt Wintergetreide.", "Saatgut aus gesund abgereiften, nicht lagernden Beständen, möglichst zertifiziert.", "Keine zu üppige Herbstentwicklung.", "Quecken und Ungräser bekämpfen."]),
  ks("fusarium", "Ährenfusarium", "Krankheit", eppo("GIBBZE", "Fusarium graminearum (und weitere Fusarium-Arten)", "fusarium"), RK, "Steckbrief Ähren- und Rispenfusariosen",
     "Einzelne Ährchen taub, mit Schmachtkorn oder unsichtbar befallen; bei Feuchte rosa Sporenschleim, später Schwärzepilze. Taube Ährenteile haben auch andere Ursachen.",
     "Ab dem Ährenschieben bei warmer, zeitweise feuchter Witterung; es entstehen Pilzgifte wie DON. Enge Getreide- und Maisfolgen, Stress, kurzstrohige Sorten und starke Halmverkürzung fördern den Befall.",
     ["Keine zu engen Getreide- und Maisfolgen.", "Weniger anfällige Sorten wählen.", "Ernterückstände sorgfältig einarbeiten.", "Keine zu starke Halmverkürzung, Bestände nicht schwächen.", "Rechtzeitig ernten und schnell trocknen."]),
  ks("mutterkorn", "Mutterkorn", "Krankheit", eppo("CLAVPU", "Claviceps purpurea", "mutterkorn"), RK, "Steckbrief Mutterkorn",
     "Während der Blüte gelbliche Schleimtropfen an einzelnen Blüten, später statt Körnern dunkelviolette, hornartige Mutterkörner mit hartem, weißem Inneren.",
     "Sporen von keimenden Mutterkörnern infizieren nur offene Blüten. Lange Blühdauer in lückigen, ungleichen Beständen, frühblühende Gräser und Feldränder fördern den Befall. Kommt außer auf Roggen auch auf Triticale vor.",
     ["Ausgefallene Mutterkörner tief einpflügen.", "Kurze, einheitliche Blüte durch Sortenwahl, Saat und Düngung anstreben.", "Ungräser bekämpfen und Feldraine vor der Blüte mähen.", "Befallene Ränder getrennt ernten; mutterkornfreies Saatgut verwenden."]),
  ks("verzwergung", "Verzwergungsviren (Zwergzikade)", "Schädling", eppo("PSAMAL", "Psammotettix alienus (Wandersandzirpe), überträgt das Weizenverzwergungsvirus", "verzwergung"), WDV, WDVF,
     "Verzwergte Pflanzen einzeln, in Nestern, Reihen oder großflächig; Vergilbung, grüne bis gelbe Flecken, verstärkte Bestockung, Ähren bilden sich teils nicht aus, Pflanzen sterben ab.",
     "Zikaden infizieren die junge Saat im Herbst oder Frühjahr; ein warmer Herbst fördert ihre Aktivität. Frühe Herbstsaat scheint das Risiko zu erhöhen. Befallen werden vor allem Wintergerste, Winterweizen, Triticale und Hafer. Herbstinfektionen können zum Absterben über Winter führen.",
     ["Aufgelaufenes Ausfallgetreide vernichten.", "Benachbarte Grasraine im Herbst mähen."]),
  {"id": "blattlaeuse", "name": "Blattläuse (Gelbverzwergungsvirus)", "art": "Schädling",
   "erreger": eppo("BYDV00", "Barley yellow dwarf virus (übertragen von Blattläusen)", "blattlaeuse"),
   "erkennung": fw("ks.blattlaeuse.erkennung", "Erkennungsmerkmale", T("Nach Herbstinfektion leuchtend gelbe ältere Blätter von der Spitze her, gestauchte, grasartig stark bestockte Pflanzen, nesterweise und vermehrt am Feldrand. Gelbfärbung kann auch andere Ursachen haben."),
                   GK, "Steckbrief Gelb- und Weizenverzwergungsviren", region="BY"),
   "zeitraum": fw("ks.blattlaeuse.zeitraum", "Zeitraum und Befallsbedingungen", T("Die Pflanzenschutzdienste kontrollieren im Herbst. Richtwert für Wintertriticale: 10 % befallene Pflanzen bei Saat bis 15. Oktober, 20 % bei späterer Saat; die Pflanzen sollten dann möglichst zwei bis drei Blätter haben."),
                  "isip-blattlaus", "Bekämpfungsrichtwerte Winterweizen und Wintertriticale"),
   "vorbeugung": [fw("ks.blattlaeuse.vorbeugung.1", "Vorbeugung", T("Ausfallgetreide beseitigen und Wegraine während des Blattlausflugs kurz halten."), GK, "Steckbrief Gelb- und Weizenverzwergungsviren", region="BY")]},
  ks("fritfliege", "Fritfliege", "Schädling", eppo("OSCIFR", "Oscinella frit", "fritfliege"), LS, "Steckbrief Fritfliege",
     "Im Herbst und Frühjahr vergilbende Herztriebe bei noch grünen Hüllblättern; an der Triebbasis eine glasig-weiße, beinlose Larve bis 5 mm.",
     "Drei Generationen im Jahr; Eiablage im Herbst vom Keim- bis Dreiblattstadium. Ausfälle in Einzeljahren bei allen Getreidearten; frühe Herbstsaaten sind besonders gefährdet, Massenauftreten nach trocken-warmer Witterung.",
     ["Wintergetreide nicht zu früh säen.", "Das Pflanzenwachstum fördern."]),
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Triticale wird als Futtergetreide geerntet oder früher als Ganzpflanzensilage. Bei Körnern zählen vor allem geringe Belastung mit Pilzgiften und Mutterkorn.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt",
        fw("ernte.zeitpunkt.korn", "Körnerernte", KA("Der DWD beobachtet Triticale nicht; keine andere Quelle für den Erntezeitraum gefunden."), "dwd-phaenologie", "Jahresmelder Kulturpflanzen"),
        fw("ernte.zeitpunkt.gps", "Ganzpflanzensilage", T("In den bayerischen GPS-Versuchen meist Mitte bis Ende Juni, in sehr trockenen Jahren schon Anfang Juni. Roggen ist etwa ein bis zwei Wochen vor Triticale erntereif."),
           GPS, GPSF, region="BY")),
    ang("ernte.gps", "Trockensubstanz bei GPS",
        fw("ernte.gps.ts", "Ziel-TS-Gehalt zur Ernte", S(28, 40), GPS, GPSF, einheit="% TS", region="BY",
           hinweis="Darunter viel Sickersaft und Fehlgärung, darüber schlechte Verdichtung und Nacherwärmung.")),
    ang("ernte.mutterkorn", "Mutterkorn",
        fw("ernte.mutterkorn.by", "Höchstwerte", T("0,5 g je kg Konsumgetreide und 1 g je kg Futtergetreide."), RK, "Steckbrief Mutterkorn", region="BY",
           hinweis="Wie in der Quelle angegeben; aktuelle Rechtslage bitte prüfen.")),
    ang("ernte.fusarium", "Pilzgifte",
        fw("ernte.fusarium.by", "DON", T("Fusariumtoxine wie DON verursachen vor allem in der Schweinefütterung Probleme; für Getreide zur Lebensmittelherstellung gelten EU-Grenzwerte."),
           UB, UBF, region="BY")),
    ang("ernte.protein", "Rohprotein",
        fw("ernte.protein.by", "Rohprotein im Korn", Z(12), LFLB, "Tabelle 1a", einheit="% der Trockenmasse", region="BY", hinweis="Durchschnittswert für die Nährstoffbilanz.")),
    ang("ernte.merkmale", "Qualitätsmerkmale der Sortenliste",
        fw("ernte.merkmale.de", "Beschriebene Merkmale", T("Die Sortenliste beschreibt für Triticale Hektolitergewicht und Rohproteingehalt."), BSL, "Tabelle Wintertriticale, S. 102")),
    ang("ernte.lagerung", "Lagerfeuchte",
        fw("ernte.lagerung.de", "Maximale Kornfeuchte für die Lagerung", KA("In den gelesenen Quellen keine Angabe für Triticale gefunden."), IPZ, "Seite Triticale", einheit="%", region="BY")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['wt.standort.fruchtfolge.halmbruch', 'wt.standort.fruchtfolge.fusarium', 'wt.standort.fruchtfolge.schneeschimmel']
standort["folgefrucht"] = ['wg.standort.fruchtfolge.halmbruch']

kultur = {"id": "wintertriticale", "name": "Wintertriticale", "lateinisch": "× Triticosecale", "reihenfolge": 10,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
