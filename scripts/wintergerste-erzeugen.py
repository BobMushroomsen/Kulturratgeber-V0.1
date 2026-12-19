"""Erzeugt data/wintergerste.json. Aufruf: python3 scripts/wintergerste-erzeugen.py data/quellen.json data/wintergerste.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "wg", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018", "dwd-handbuch": "2015", "dwd-phaeno-wg": "2024"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-getreide-2026"; GK = "lfl-gerstenkrankheiten"; LS = "lfl-getreideschaedlinge"
LKS = "lksh-wintergerste"; UB = "lfl-wg-ueberblick"; IPZ = "lfl-ipz-wintergerste"; DWDH = "dwd-handbuch"
DH = "Beschreibung der Pflanzen, Getreide (S. 92)"; DH1 = "Beschreibung der Pflanzen, Getreide (S. 91)"
DH3 = "Beschreibung der Pflanzen, Getreide (S. 94)"; DH5 = "Beschreibung der Pflanzen, Getreide (S. 95)"
LKSP = "Abschnitt Pflanzenschutz"

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Wintergerste ist die erste Wintergetreideart, die gesät und geerntet wird. Sie stellt geringere Bodenansprüche als Weizen, ist aber weniger winterhart als Weizen und Roggen. Fruchtfolge und Saattermin entscheiden über viele Krankheiten.",
  "angaben": [
    ang("standort.winterhaerte", "Winterhärte",
        fw("standort.winterhaerte.de", "Verträgliche Kahlfröste", Z(-15), DWDH, DH, einheit="°C",
           hinweis="Die Winterfestigkeit der Wintergerste liegt unter der von Weizen und Roggen. Vor der Vegetationsruhe geht sie in die Bestockung und erreicht dann ihre größte Winterhärte.")),
    ang("standort.boden", "Boden und Klima",
        fw("standort.boden.de", "Ansprüche", T("Geringere Bodenansprüche als Weizen; auch leichte Böden sind noch geeignet. Als überwiegender Selbstbefruchter ist Gerste während der Blüte wenig vom Wetter abhängig."),
           DWDH, DH)),
    ang("standort.typ", "Zwei- oder mehrzeilig",
        fw("standort.typ.by", "Anbauanteile und Gründe", T("In Süddeutschland überwiegen zweizeilige Sorten (in Bayern zuletzt 80–85 % der Fläche). Sie erreichen bei Hitze und schneller Abreife eher die vom Handel geforderten Hektolitergewichte und gelten als strohstabiler; mehrzeilige Sorten brachten im Zehnjahresmittel rund 4 % mehr Ertrag."),
           UB, "Abschnitt Vergleich Zweizeiler – Mehrzeiler", region="BY")),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.by", "Gerste nicht nach Gerste", T("Kein Anbau von Gerste nach Gerste und keine Sommergerste direkt neben Wintergerste: Beides fördert Netzflecken, Rhynchosporium, Mehltau und Zwergrost."),
           GK, "Steckbriefe Netzfleckenkrankheit, Rhynchosporium, Mehltau und Zwergrost", region="BY"),
        fw("standort.fruchtfolge.halmbruch", "Getreidevorfrüchte und Halmbruch", T("Weizen, Gerste, Triticale oder Roggen als Vor- oder Vorvorfrucht erhöhen das Halmbruchrisiko."),
           GK, "Steckbrief Halmbruchkrankheit", region="BY"),
        fw("standort.fruchtfolge.typhula", "Typhula-Fäule", T("Keine zu enge Folge von Wintergerste mit anderen früh gesäten Wintergetreidearten und Gräsern; die Dauerkörper überleben mehrere Jahre im Boden."),
           GK, "Steckbrief Typhula-Fäule", region="BY"),
        fw("standort.fruchtfolge.schneeschimmel", "Befallslagen für Schneeschimmel", T("Wo Schneeschimmel jedes Jahr auftritt: keine Getreide-, Mais- oder Gräservorfrucht, eventuell Sommer- statt Wintergerste."),
           GK, "Steckbrief Schneeschimmel", region="BY")),
    ang("standort.vorfruchtwert", "Gerste als Vorfrucht",
        fw("standort.vorfruchtwert.duev", "N-Abschlag bei der Folgekultur nach Getreide", Z(0), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Ernterückstände und Ausfallgetreide sauber einzuarbeiten ist bei der Gerste die wichtigste vorbeugende Maßnahme gegen Blattkrankheiten. Nach dem Pflügen braucht die Saat einen gut abgesetzten Boden.",
  "angaben": [
    ang("boden.stoppel", "Stoppelbearbeitung",
        fw("boden.stoppel.by", "Ernterückstände und Ausfallgetreide", T("Ernterückstände sorgfältig einarbeiten, die Stoppelrotte fördern und Ausfallgetreide früh beseitigen. Eine nur flache Stoppelbearbeitung begünstigt Rhynchosporium."),
           GK, "Steckbriefe Netzflecken, Rhynchosporium, Mehltau und Zwergrost", region="BY"),
        fw("boden.stoppel.halmbruch", "Halmbruch", T("Stoppeln sorgfältig einarbeiten und die Rotte beschleunigen, vor allem vor Nichtgetreide-Gliedern auch durch Gründüngung."),
           GK, "Steckbrief Halmbruchkrankheit", region="BY")),
    ang("boden.saatbett", "Saatbett",
        fw("boden.saatbett.by", "Beschaffenheit", T("Feinkrümelig und gut abgesetzt; nach der Pflugfurche nur in gut abgesetzten Boden säen."),
           GK, "Steckbriefe Schneeschimmel und Typhula-Fäule", region="BY")),
    ang("boden.verschleppung", "Gelbmosaikviren",
        fw("boden.verschleppung.by", "Keine Erde verschleppen", T("Bodenanhaftungen an Maschinen von verseuchten Flächen nicht auf andere Schläge tragen; die Viren überdauern über 20 Jahre in einem Bodenpilz."),
           GK, "Steckbrief Gelbmosaikviren", region="BY")),
    ang("boden.ungras", "Ungräser",
        fw("boden.ungras.by", "Ungräser in allen Fruchtfolgegliedern bekämpfen", T("Quecken und andere Ungräser sind Wirte für Schneeschimmel und Halmbruch."),
           GK, "Steckbriefe Schneeschimmel und Halmbruch", region="BY"),
        fw("boden.ungras.sh", "Wichtigste Ungräser", T("Windhalm und Ackerfuchsschwanz."), LKS, LKSP, region="SH")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
def sorte(name, kid, typ, seite, noten):
    m = [fw(f"bsp.{kid}.typ", "Sortentyp", T(typ), BSL, f"Tabelle Wintergerste, S. {seite}")]
    for key, bez, note, einheit in noten:
        m.append(fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, f"Tabelle Wintergerste, S. {seite}", einheit=einheit))
    return {"name": name, "merkmale": m}

N9 = "Note 1–9"; APS = "APS (1 = resistent, 9 = nicht resistent)"
N = lambda lager, mehltau, netz, rhy, ram, zwerg, v1, v2, bydv, ke1, ke2: [
    ("lager", "Neigung zu Lager", lager, N9), ("mehltau", "Anfälligkeit für Mehltau", mehltau, N9),
    ("netzflecken", "Anfälligkeit für Netzflecken", netz, N9), ("rhynchosporium", "Anfälligkeit für Rhynchosporium", rhy, N9),
    ("ramularia", "Anfälligkeit für Ramularia", ram, N9), ("zwergrost", "Anfälligkeit für Zwergrost", zwerg, N9),
    ("baymv1", "Resistenz Gelbmosaik BaYMV-1 und BaMMV", v1, APS), ("baymv2", "Resistenz Gelbmosaik BaYMV-2", v2, APS),
    ("bydv", "Resistenz Gerstengelbverzwergung", bydv, APS),
    ("ertrag1", "Kornertrag Stufe 1 (ohne Fungizid und Wachstumsregler)", ke1, N9), ("ertrag2", "Kornertrag Stufe 2 (praxisüblich)", ke2, N9)]

aussaat = {
  "einleitung": "Wintergerste wird als erstes Wintergetreide gesät. Eine extrem frühe Saat fördert viele Krankheiten und Virusüberträger, eine zu dichte oder zu tiefe Ablage Schneeschimmel, Typhula und Halmbruch.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.de", "Optimale Saatzeit", T("Ab Mitte bis Ende September; damit wird Wintergerste vor Roggen und Weizen gesät."), DWDH, DH3),
        fw("aussaat.saatzeit.dwd", "Beobachtete Bestellung (DWD-Meldungen 2015–2024)",
           T("Median 23. September; die mittlere Hälfte der Meldungen lag zwischen 19. und 28. September."),
           "dwd-phaeno-wg", "Jahresmelder Wintergerste, Phase Bestellung (BBCH 00)",
           hinweis="Beobachtete Termine, keine Empfehlung. Eigene Auswertung der DWD-Rohdaten."),
        fw("aussaat.saatzeit.by", "Keine extrem frühe Saat",
           T("Frühsaat begünstigt Gelbmosaik- und Verzwergungsviren, Mehltau, Netzflecken, Rhynchosporium, Zwergrost, Halmbruch und Flugbrand; eine extrem späte Saat fördert Schneeschimmel."),
           GK, "Steckbriefe Gerstenkrankheiten", region="BY")),
    ang("aussaat.saatstaerke", "Saatstärke",
        fw("aussaat.saatstaerke.de", "Keimfähige Körner je m²", KA("In den gelesenen Quellen (LfL, LKSH, DWD, Bundessortenamt) keine Zahl für Wintergerste gefunden."),
           IPZ, "Seite Wintergerste", einheit="Körner/m²", region="BY"),
        fw("aussaat.saatstaerke.by", "Nicht zu dicht", T("Keine zu dichte Kornablage; dichte, üppige Bestände fördern Schneeschimmel, Typhula und Halmbruch. Für die Verzwergungsviren ist dagegen ein dichter Bestand günstig."),
           GK, "Steckbriefe Schneeschimmel, Typhula, Halmbruch und Verzwergungsviren", region="BY")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.de", "Ablagetiefe", KA("In den gelesenen Quellen keine Zahl gefunden; die LfL sagt nur „nicht zu tief“."),
           GK, "Steckbriefe Schneeschimmel und Halmbruch", einheit="cm", region="BY")),
    ang("aussaat.saatgut", "Saatgut",
        fw("aussaat.saatgut.by", "Gesundes Saatgut", T("Saatgut aus gesund abgereiften Beständen, scharf gereinigt, möglichst zertifiziert; beim Nachbau nicht aus flugbrandbefallenen Beständen."),
           GK, "Steckbriefe Schneeschimmel und Gerstenflugbrand", region="BY"),
        fw("aussaat.saatgut.sh", "Ziel der Saatgutbehandlung", T("Über die Beizung lassen sich Streifenkrankheit, Gerstenflugbrand und Typhula-Fäule erfassen."),
           LKS, LKSP, region="SH")),
  ],
  "sortenkriterien": [
    ang("sorte.kriterien", "Wichtige Merkmale",
        fw("sorte.kriterien.by", "Leistung ohne Pflanzenschutz beachten", T("Nicht nur auf hohe Erträge in der Intensivstufe achten: Sorten, die auch ohne Fungizid gut abschneiden, haben meist eine ausgewogene Resistenz und keine größeren Mängel in der Strohstabilität. Mehrjährig geprüfte Sorten wählen und zur Risikostreuung mehrere Sorten anbauen."),
           UB, "Abschnitt Sortenwahl", region="BY")),
    ang("sorte.viren", "Virusresistenz",
        fw("sorte.viren.de", "Gelbmosaikviren", T("Fast alle Sorten sind gegen BaYMV-1 und BaMMV resistent. Sorten mit zusätzlicher Resistenz gegen BaYMV-2 sollten auf allen belasteten Flächen symptomfrei bleiben."),
           BSL, "Erläuterungen, Gelbmosaikviren (S. 24)"),
        fw("sorte.viren.bydv", "Gerstengelbverzwergung", T("Zunehmend gibt es Sorten mit dem Resistenzgen Ryd2 oder Ryd4 gegen das von Blattläusen übertragene Virus; deren Ertragswirkung wird noch untersucht."),
           BSL, "Erläuterungen, Gerstengelbverzwergungsvirus (S. 24)"),
        fw("sorte.viren.by", "Befallsgebiete", T("In Gelbmosaik-Befallsgebieten virusresistente Wintergerstensorten oder Sommergerste anbauen."),
           GK, "Steckbrief Gelbmosaikviren", region="BY")),
    ang("sorte.stufen", "Ertragsnoten lesen",
        fw("sorte.stufen.by", "Behandlungsstufen", T("Stufe 1 ist der Anbau ohne Fungizide und mit wenig oder keinem Wachstumsregler, Stufe 2 der intensive Anbau."),
           UB, "Abschnitt Landessortenversuche", region="BY")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 – keine Sortenempfehlung. Noten 1–9: bei Lager und Krankheitsanfälligkeit sind niedrige Noten günstig, beim Kornertrag hohe. Virusresistenz: 1 = resistent, 9 = nicht resistent.",
  "beispielsorten": [
    sorte("KWS Chilis", "kws-chilis", "mehrzeilig", 26, N(6, 5, 4, 4, 3, 8, 1, 1, 1, 6, 8)),
    sorte("KWS Delis", "kws-delis", "mehrzeilig", 26, N(4, 3, 5, 5, 7, 4, 1, 1, 1, 7, 7)),
    sorte("Almut", "almut", "zweizeilig", 36, N(3, 5, 4, 3, 5, 5, 1, 9, 9, 7, 7)),
    sorte("Bonnovi", "bonnovi", "zweizeilig", 36, N(4, 6, 5, 4, 5, 3, 1, 1, 1, 5, 5)),
  ],
}

# ---------------- 4 Nährstoffe ----------------
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
LFLB = "lfl-basisdaten"; LFLD = "lfl-leitfaden-duengung"
naehr = {
  "einleitung": "Der N-Bedarfswert der Düngeverordnung gilt für ein Ertragsniveau von 70 dt/ha. Wintergerste darf nach Getreidevorfrucht im Herbst begrenzt Stickstoff erhalten; diese Menge wird im Frühjahr angerechnet. Wintergerste hat einen erhöhten Schwefelbedarf.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        duev("n.bedarf.de", "Wintergerste bei 70 dt/ha", Z(180), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 70 dt/ha – keine Düngeempfehlung."),
        fw("n.bedarf.braugerste", "Winterbraugerste (zweizeilig) bei 70 dt/ha", Z(160), LFLB, "Tabelle 9a", einheit="kg N/ha", region="BY",
           hinweis="Eigene Zeile der LfL-Basisdaten; die DüV-Tabelle nennt keine Braugerste. Ausgangswert, keine Düngeempfehlung.")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Der Düngebedarf ergibt sich erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 10 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha brauchen die Zustimmung der zuständigen Behörde."),
            duev("n.ertrag.ab", "Mindestabschlag je 10 dt/ha Minderertrag", Z(15), "Anlage 4, Tabelle 3")),
        ang("n.nmin", "Verfügbarer Stickstoff im Boden (Nmin)",
            duev("n.nmin.de", "Abschlag", T("Der im Frühjahr gemessene oder nach Richtwerten angesetzte Nmin-Gehalt wird abgezogen."),
                 "§ 4 Absatz 1 Nr. 3 und Absatz 4", einheit=None),
            fw("n.nmin.by", "Probenahmetiefe", T("Mindestens 60 cm; der Nmin-Wert wird bis 90 cm berechnet."), LFLB,
               "Tabelle 9a", region="BY")),
        ang("n.herbst", "Herbstdüngung",
            duev("n.herbst.de", "Abzug der Herbstgabe", T("Stickstoff, der nach der Ernte der Vorfrucht bis zum 1. Oktober zur Wintergerste gegeben wurde, wird vom Frühjahrsbedarf abgezogen."),
                 "§ 4 Absatz 1 Nr. 7", einheit=None)),
        ang("n.humus", "Hoher Humusgehalt",
            duev("n.humus.de", "Mindestabschlag bei mehr als 4 % Humus", Z(20), "Anlage 4, Tabelle 6")),
        ang("n.organisch", "Organische Düngung im Vorjahr",
            duev("n.organisch.de", "Abschlag für Nachwirkung", Z(10), "§ 4 Absatz 1 Nr. 5", einheit="% des Gesamt-N",
                 hinweis="Bei Kompost geringere Sätze (4 % bzw. 3 %).")),
        ang("n.vorfrucht", "Vorfrucht und Zwischenfrucht (Mindestabschläge)",
            duev("n.vorfrucht.gruenland", "Grünland, Dauerbrache, Luzerne, Klee, Kleegras, Rotationsbrache mit Leguminosen", Z(20), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.raps", "Raps, Körnerleguminosen, Kohlgemüse, Feldgras, Zuckerrüben ohne Blattbergung, Rotationsbrache ohne Leguminosen", Z(10), "Anlage 4, Tabelle 7"),
            duev("n.vorfrucht.getreide", "Getreide, Silo- und Körnermais, Kartoffeln, Gemüse ohne Kohl", Z(0), "Anlage 4, Tabelle 7")),
    ],
  },
  "angaben": [
    ang("naehr.herbst", "Stickstoff im Herbst",
        duev("naehr.herbst.de", "Herbstdüngung nach Getreidevorfrucht",
             T("Nach Getreidevorfrucht und Aussaat bis 1. Oktober darf bis zum 1. Oktober Stickstoff bis zur Höhe des Düngebedarfs gegeben werden, höchstens 30 kg Ammonium-N oder 60 kg Gesamt-N je Hektar."),
             "§ 6 Absatz 9 Nr. 1", einheit=None),
        duev("naehr.herbst.rot", "Nitratbelastete Gebiete", T("Dort ist eine Herbstdüngung zur Wintergerste nicht erlaubt."),
             "§ 13a Absatz 2 Nr. 5", einheit=None),
        fw("naehr.herbst.by", "Verhaltene Herbstdüngung", T("Eine verhaltene, dem Bedarf angepasste N-Düngung im Herbst mindert Schneeschimmel und Typhula; geschädigte Bestände im Frühjahr früh mit Stickstoff versorgen."),
           GK, "Steckbriefe Schneeschimmel, Typhula und Gelbmosaikviren", region="BY")),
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
        fw("naehr.mg.stroh", "Stroh", Z(0.10), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY")),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.leicht", "Düngebedarf, leichte Böden", S(20, 40), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Wintergerste steht in der Gruppe mit Leguminosen zwischen mittlerem und hohem Bedarf; meist reicht der untere Bereich."),
        fw("naehr.s.mittel", "Düngebedarf, mittlere Böden", S(10, 30), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.schwer", "Düngebedarf, schwere Böden", S(5, 20), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.regel", "Schwefel in der Regel empfehlenswert", T("Zu Raps, Wintergerste und Leguminosen ist in der Regel eine Schwefeldüngung zu empfehlen, am besten im Frühjahr mit der ersten N-Gabe."),
           LFLD, "Abschnitt Schwefel (S. 33–34)", region="BY"),
        fw("naehr.s.pflanze", "Ausreichender Gehalt in der Pflanze", T("Wintergetreide: mehr als 0,30 % S in der Trockenmasse der ganzen oberirdischen Pflanze zu Schossbeginn bzw. im 1-Knoten-Stadium."),
           LFLD, "Tabelle 15 (S. 34)", region="BY")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"; DQ = "dwd-phaeno-wg"; KN = "Wintergerste"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Getreide, S. {seite}")
def m(id, bez, text, quelle, fund, region="BY"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
dwd = lambda *a: K.dwd(DQ, KN, *a)

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Korn über Quellung, Keimwurzel und Keimscheide bis zum Auflaufen (BBCH 09): die Keimscheide durchbricht die Bodenoberfläche.", 18),
   "zeitraum": dwd("00", "Bestellung", "00", "23.09.", "19.09.", "28.09."),
   "massnahmen": [m("00.saat", "Aussaat", "Ab Mitte bis Ende September säen; keine extrem frühe Saat.", DWDH, DH3, region="DE")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Erstes Blatt tritt aus der Keimscheide (BBCH 10); danach je ein entfaltetes Laubblatt pro Stufe bis 9 und mehr Blätter (BBCH 19).", 18),
   "zeitraum": dwd("10", "Auflaufen", "10", "04.10.", "29.09.", "10.10."),
   "massnahmen": [m("10.laeuse", "Blattläuse und Zikaden", "Nach dem Auflaufen auf zufliegende Blattläuse (Gelbverzwergungsvirus) und Zikaden (Weizenverzwergungsvirus) achten; Warndiensthinweise beachten. Ausfallgetreide beseitigen und Wegraine während des Blattlausflugs kurz halten.", GK, "Steckbrief Gelb- und Weizenverzwergungsviren"),
                  m("10.laeuse.sh", "Bedeutung der Blattläuse", "In der Wintergerste zählen Blattläuse vor allem als Überträger des Gelbverzwergungsvirus; Saugschäden spielen wegen der frühen Abreife keine Rolle.", LKS, LKSP, region="SH"),
                  m("10.fritfliege", "Fritfliege", "Wintergerste in Nachbarschaft zu Wiesen und Weiden ist besonders gefährdet; die Eiablage erfolgt bis zum 3-Blatt-Stadium.", LS, "Steckbrief Fritfliege")]},
  {"code": "20–29", "name": "Bestockung",
   "beschreibung": bb("20", "Vom ersten sichtbaren Bestockungstrieb (BBCH 21) bis zur maximalen Zahl der Bestockungstriebe (BBCH 29).", 19),
   "zeitraum": K.keinz(DQ, KN, "20", "Für die Bestockung gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("20.winter", "Winterhärte", "Vor der Vegetationsruhe geht Wintergerste in die Bestockung und erreicht dann ihre größte Winterhärte.", DWDH, DH, region="DE"),
                  m("20.fruehjahr", "Nach Winter kontrollieren", "Im zeitigen Frühjahr auf Vergilbungen achten: Typhula-Fäule, Schneeschimmel und Gelbmosaikviren treten nester- oder reihenweise auf. Geschädigte Bestände früh mit Stickstoff versorgen.", GK, "Steckbriefe Schneeschimmel, Typhula-Fäule und Gelbmosaikviren")]},
  {"code": "30–39", "name": "Schossen",
   "beschreibung": bb("30", "Halme strecken sich (BBCH 30), Knoten werden sichtbar (BBCH 31–33). Mit BBCH 37 erscheint das Fahnenblatt, bei BBCH 39 ist es voll entwickelt.", 19),
   "zeitraum": dwd("30", "Schossen", "31", "14.04.", "06.04.", "20.04."),
   "massnahmen": [m("30.schwellen", "Blattkrankheiten kontrollieren", "Schwellen im Gerstenmodell Bayern (Befallshäufigkeit auf den Indikationsblättern): Netzflecken 20 %, Mehltau und Rhynchosporium 50 %, Zwergrost 30 % der Haupttriebe.", GK, "Steckbriefe Netzflecken, Mehltau, Rhynchosporium und Zwergrost")]},
  {"code": "41–49", "name": "Ähren- und Rispenschwellen",
   "beschreibung": bb("40", "Blattscheide des Fahnenblattes verlängert sich und schwillt an (BBCH 41–45), öffnet sich (BBCH 47); bei BBCH 49 werden Grannenspitzen sichtbar.", 20),
   "zeitraum": K.keinz(DQ, KN, "40", "Für dieses Stadium gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("40.blattflecke", "Physiologische Blattflecke und Ramularia", "Vom Fahnenblattstadium an steigt das Risiko für physiologische Blattflecke bei starker Sonne; Ramularia-Flecken erscheinen meist nach dem Ährenschieben.", GK, "Steckbriefe Ramularia und Physiologische Blattflecke")]},
  {"code": "51–59", "name": "Ährenschieben",
   "beschreibung": bb("50", "Ährenspitze tritt aus der Blattscheide (BBCH 51); bei BBCH 59 ist die Ähre vollständig sichtbar.", 20),
   "zeitraum": dwd("50", "Ährenschieben", "51", "10.05.", "06.05.", "15.05."),
   "massnahmen": [m("50.wasser", "Wasserversorgung", "Zwischen Schossen und Blüte ist der Wasserbedarf des Getreides am höchsten.", DWDH, DH5, region="DE"),
                  m("50.flugbrand", "Flugbrand", "Nach dem Ährenschieben auf Ähren mit schwarzbraunen Sporenmassen achten; solche Bestände nicht für den Nachbau verwenden.", GK, "Steckbrief Gerstenflugbrand"),
                  m("50.haehnchen", "Getreidehähnchen", "Schwelle bei Gerste: 0,5–1,0 Eier oder Larven je Halm (alle Blätter zählen).", LS, "Steckbrief Getreidehähnchen")]},
  {"code": "61–69", "name": "Blüte",
   "beschreibung": bb("60", "Erste Staubgefäße sichtbar (BBCH 61), Mitte der Blüte (BBCH 65), Ende der Blüte (BBCH 69).", 21),
   "zeitraum": K.keinz(DQ, KN, "60", "Die Blüte meldet der DWD nur beim Winterroggen."),
   "massnahmen": [m("60.fritfliege", "Fritfliege", "Schwelle zur Wintergerstenblüte: mehr als 100 Fritfliegen je 50 Käscherschläge.", LS, "Steckbrief Fritfliege")]},
  {"code": "71–77", "name": "Fruchtentwicklung",
   "beschreibung": bb("70", "Körner wachsen von wässrigem Inhalt (BBCH 71) zur Milchreife; bei BBCH 75 haben alle Körner ihre endgültige Größe, Inhalt milchig.", 21),
   "zeitraum": K.keinz(DQ, KN, "70", "Bei der Wintergerste meldet der DWD keine Milchreife."),
   "massnahmen": [m("70.zwergrost", "Keine späte N-Gabe", "Eine reifeverzögernde Stickstoff-Spätdüngung fördert Zwergrost.", GK, "Steckbrief Zwergrost")]},
  {"code": "83–89", "name": "Reife",
   "beschreibung": bb("80", "Teigreife (BBCH 85): Fingernageleindruck geht zurück. Gelbreife (BBCH 87): Eindruck bleibt. Vollreife (BBCH 89): Korn hart.", 22),
   "zeitraum": dwd("80", "Gelbreife", "87", "20.06.", "15.06.", "27.06."),
   "massnahmen": [m("80.ernte", "Erntevorbereitung", "Wintergerste reift als erstes Getreide ab; die Ernte beginnt meist Anfang Juli.", DQ, "Jahresmelder Wintergerste, Phase Ernte", region="DE")]},
  {"code": "92–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Totreife (BBCH 92): Korn lässt sich mit dem Daumennagel nicht mehr eindrücken. BBCH 99 bezeichnet das Erntegut.", 22),
   "zeitraum": dwd("90", "Ernte", None, "08.07.", "03.07.", "15.07."),
   "massnahmen": [m("90.stoppel", "Nach der Ernte", "Ernterückstände einarbeiten, die Stoppelrotte fördern und Ausfallgetreide früh beseitigen.", GK, "Steckbriefe Netzflecken, Rhynchosporium und Zwergrost")]},
]
bbch = {"einleitung": "Entwicklungsstadien nach BBCH-Skala mit beobachtetem Zeitraum (DWD) und den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen).",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
ks, eppo = K.ks, K.eppo
eintraege = [
  ks("netzflecken", "Netzfleckenkrankheit", "Krankheit", eppo("PYRNTE", "Pyrenophora teres", "netzflecken"), GK, "Steckbrief Netzfleckenkrankheit",
     "Braune, netzartig gezeichnete oder fleckige Blattsymptome unregelmäßiger Form, meist mit gelbem Hof; die Bräunung bleibt auch in vergilbtem Gewebe sichtbar. Verwechslung mit Mehltau-Infektionsstellen, jungem Rhynchosporium oder Magnesiummangel möglich.",
     "Wechsel von ein- bis mehrtägigen Regenperioden und Sonnentagen über 20 °C; Taunächte reichen für Infektionen. Quellen sind befallene Ernterückstände, Ausfallgetreide und Saatgut. Schwelle im Gerstenmodell Bayern: 20 % Befallshäufigkeit ab Schossbeginn.",
     ["Ernterückstände sorgfältig einarbeiten, Stoppelrotte fördern.", "Ausfallgetreide früh beseitigen.", "Keine Gerste nach Gerste und keine Sommergerste neben Wintergerste.", "Weniger anfällige Sorten wählen."]),
  ks("rhynchosporium", "Rhynchosporium-Blattflecken", "Krankheit", eppo("RHYNSE", "Rhynchosporium secalis", "rhynchosporium"), GK, "Steckbrief Rhynchosporium-Blattfleckenkrankheit",
     "Anfangs ovale, wässrig graugrüne Flecken (1–2 cm) auf Blattspreiten und in den Blattachseln, später mit fahlgrauem Zentrum und dunkelbraunem Rand; schließlich großflächig abgestorbene Blätter. Tritt zuerst nesterweise auf.",
     "Häufige Blattnässe bei 10–20 °C, etwa nach warmem März und häufigem Regen in den Folgemonaten. Gefördert durch Frühsaat, enge Gerstenfolgen, flache Stoppelbearbeitung und feuchte Standorte. Schwelle im Gerstenmodell Bayern: 50 %.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten.", "Keine Gerste nach Gerste und keine Sommergerste neben Wintergerste.", "Weniger anfällige Sorten wählen."]),
  ks("zwergrost", "Zwergrost", "Krankheit", eppo("PUCCHD", "Puccinia hordei", "zwergrost"), GK, "Steckbrief Zwergrost",
     "Kleine, punktförmige, orangebraune Rostpusteln auf den Blattspreiten, meist mit hellem Hof und verstreut; später auch auf Blattscheiden und Ähren. Bei dichtem Befall vergilben und sterben Blattteile ab.",
     "Warmer Frühsommer (18–25 °C) mit Taunächten nach warmem Frühjahr, warme Anbaulagen. Quelle ist Ausfallgetreide. Schwelle im Gerstenmodell Bayern: 30 % befallene Haupttriebe.",
     ["Ausfallgetreide sorgfältig beseitigen.", "Keine extrem frühe Saat der Wintergerste.", "Sommergerste nicht direkt neben Wintergerste.", "Weniger anfällige, zumindest frühreife Sorten wählen.", "Ausgewogen und ohne reifeverzögernde Spätgabe mit Stickstoff düngen."]),
  ks("mehltau", "Echter Mehltau", "Krankheit", eppo("ERYSGH", "Blumeria graminis f. sp. hordei", "mehltau"), GK, "Steckbrief Mehltau",
     "Zuerst spinnwebartig zarte weiße Pusteln auf Blattspreiten und -scheiden, später filzige Beläge; die Flächen vergilben und werden braun. Nach Herbstbefall ist die Gerste weniger frostfest und anfälliger für Typhula.",
     "Sonniger Herbst, frühe Erwärmung im Frühjahr, hohe Luftfeuchte ohne starken Regen; leichte, warme Böden und windgeschützte Lagen. Nach dem Schossen tritt eine gewisse Altersresistenz ein. Schwelle im Gerstenmodell Bayern: 50 %.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten.", "Keine extrem frühe Saat der Wintergerste.", "Möglichst keine Sommergerste neben Wintergerste.", "Weniger anfällige Sorten wählen und Stickstoff bedarfsgerecht düngen."]),
  ks("ramularia", "Ramularia-Sprenkelkrankheit", "Krankheit", eppo("RAMUCC", "Ramularia collo-cygni", "ramularia"), GK, "Steckbrief Ramularia-Sprenkelkrankheit",
     "Nach dem Ährenschieben schokoladenbraune, 1–2 mm² große, von den Blattadern begrenzte Flecken mit meist gelbem Hof; später wirken Blätter, Halme, Spelzen und Grannen gesprenkelt. Mit der Lupe weiße Sporenträger auf der Blattunterseite.",
     "Symptome nach dem Ährenschieben. Der Pilz ist ein Schwächeparasit: Er breitet sich in Gewebe aus, das durch Stress, etwa starke Sonne, vorgeschädigt ist.",
     ["Physiologischem Stress vorbeugen: ausgewogene Düngung, passende Bestandesdichte, Lager vermeiden.",
      fw("ks.ramularia.vorbeugung.lage", "Lage in Bayern", T("In den letzten beiden Jahren war der Ramularia-Blattfleckenkomplex die häufigste Krankheit der Wintergerste in Bayern."), UB, "Einleitung", region="BY"),
      fw("ks.ramularia.vorbeugung.2", "Lage in Schleswig-Holstein", T("In den letzten Jahren vereinzelt Befall mit Ramularia-Blattflecken."), LKS, LKSP, region="SH")]),
  ks("gelbmosaik", "Gelbmosaikviren", "Krankheit", eppo("BAYMV0", "Barley yellow mosaic virus (Bymovirus hordeiluteum)", "gelbmosaik"), GK, "Steckbrief Gelbmosaikviren",
     "Im zeitigen Frühjahr nesterartige bis großflächige Vergilbungen; auf den jüngsten Blättern punkt- oder strichförmige Aufhellungen, die zu gelben Flecken werden. Kranke Pflanzen bleiben kürzer, bestocken schwächer und sind weniger winterhart. Bei warmem Wetter ergrünen sie wieder.",
     "Übertragung im Herbst bei feuchtem Boden über einen Bodenpilz, der über 20 Jahre lebensfähig ist. Bevorzugt schwere Böden, frühe Saat und lange feucht-milde Herbste; Symptome nach dem Winter bei etwa 5–15 °C.",
     ["Keine Erde von verseuchten Flächen mit Maschinen verschleppen.", "Keine extrem frühe Wintergerstensaat.", "In Befallsgebieten resistente Sorten oder Sommergerste anbauen."]),
  ks("typhula", "Typhula-Fäule", "Krankheit", eppo("TYPHIN", "Typhula incarnata", "typhula"), GK, "Steckbrief Typhula-Fäule",
     "Gegen Winterende vergilben Pflanzen einzeln, reihen- oder nesterweise; erst sterben die äußeren Blätter, dann ganze Pflanzen ab. Bei hoher Feuchte weißliches Pilzgeflecht, auf abgestorbenen Teilen dunkelbraune, stecknadelkopfgroße Dauerkörper.",
     "Kühler, feuchter Spätherbst, Schnee auf ungefrorenem Boden oder milde, nasse Winter. Gefördert durch enge Wintergetreide- und Gräserfolgen, leichte lockere Böden, üppige Herbstentwicklung und geschwächte Bestände.",
     ["Keine zu enge Folge von Wintergerste, anderem frühen Wintergetreide und Gräsern.", "Wenig anfällige Sorten wählen.", "Nicht zu früh, zu dicht und zu tief säen; nach dem Pflügen nur in abgesetzten Boden.", "Im Herbst bedarfsgerecht mit Stickstoff düngen."]),
  ks("halmbruch", "Halmbruchkrankheit", "Krankheit", eppo("PSDCHE", "Oculimacula yallundae", "halmbruch"), GK, "Steckbrief Halmbruchkrankheit",
     "Gegen Ende der Bestockung eng begrenzte, glasig-braune Flecken auf den Blattscheiden; gegen Vegetationsende Verbräunung und Vermorschen der Halmbasis bis zum Halmbruch. Sommergerste ist in der Regel nicht gefährdet.",
     "Lange feuchtkühle Abschnitte (0–9 °C) im Herbst und Frühjahr, früher Vegetationsbeginn, dichte Bestände, feuchte, mittlere bis schwere Böden. Getreide als Vor- oder Vorvorfrucht und Quecken erhöhen das Risiko.",
     ["Stoppeln sorgfältig einarbeiten und die Rotte beschleunigen.", "Wintergerste nicht zu früh, zu dicht und zu tief säen.", "Ungräser bekämpfen und Stickstoff bedarfsgerecht düngen."]),
  ks("flugbrand", "Gerstenflugbrand", "Krankheit", eppo("USTINH", "Ustilago nuda", "flugbrand"), GK, "Steckbrief Gerstenflugbrand",
     "Nach dem Ährenschieben Ähren voller schwarzbrauner Brandsporen, anfangs von einem silbrigen Häutchen bedeckt; nach dem Verwehen bleiben leere Ährenspindeln.",
     "Übertragung über unsichtbar infiziertes Saatgut. Kühles Wetter während einer langen, offenen Blüte und warme Keimbedingungen begünstigen den Befall; anfällige Sorten und Frühsaat ebenso.",
     ["Zertifiziertes Saatgut verwenden; beim Nachbau nicht aus befallenen Beständen.", "Keine extrem frühe Saat der Wintergerste."]),
  ks("blattlaeuse", "Blattläuse (Gelbverzwergungsvirus)", "Schädling",
     eppo("BYDV00", "Barley yellow dwarf virus (übertragen von Blattläusen)", "blattlaeuse"), GK, "Steckbrief Gelb- und Weizenverzwergungsviren",
     "Nach Herbstinfektion leuchtend gelbe Blätter von der Spitze her, gestauchte, grasartig stark bestockte Pflanzen, die kümmern oder absterben; meist nesterweise und am Feldrand. Nach Frühjahrsinfektion gelbes Fahnenblatt und Notreife.",
     "Infektion im Herbst und Frühjahr beim Flug der Blattläuse von Gräsern, Ausfallgetreide oder Mais. Gefördert durch Frühsaat und sonnige Herbst- und warme Frühjahrswitterung.",
     ["Keine extrem frühe Saat der Wintergerste.", "Ausfallgetreide beseitigen, Wegraine während des Blattlausflugs kurz halten.", "Frühreife Sorten und dichte Bestände wählen.",
      fw("ks.blattlaeuse.vorbeugung.4", "Resistente Sorten", T("Sorten mit den Resistenzgenen Ryd2 oder Ryd4 gegen das Gerstengelbverzwergungsvirus."), BSL, "Erläuterungen, Gerstengelbverzwergungsvirus (S. 24)")]),
  ks("fritfliege", "Fritfliege", "Schädling", eppo("OSCIFR", "Oscinella frit", "fritfliege"), LS, "Steckbrief Fritfliege",
     "Im Herbst und Frühjahr vergilben die Herztriebe, die Hüllblätter bleiben zunächst grün; dann stirbt der Trieb ab. An der Triebbasis eine glasig-weiße, bis 5 mm große, beinlose Larve. Im Frühsommer zerstörte Kornanlagen („Fritkörner“).",
     "Drei Generationen im Jahr; im Herbst Eiablage bis zum 3-Blatt-Stadium. Besonders gefährdet ist Wintergerste neben Wiesen und Weiden; Massenauftreten nach trocken-warmer Witterung. Schwelle zur Wintergerstenblüte: mehr als 100 Fliegen je 50 Käscherschläge.",
     ["Wintergetreide nicht zu früh säen.", "Das Pflanzenwachstum fördern."]),
  ks("haehnchen", "Getreidehähnchen", "Schädling", eppo("LEMAME", "Oulema melanopus (Rothalsiges Getreidehähnchen)", "haehnchen"), LS, "Steckbrief Getreidehähnchen",
     "Ab Anfang Mai Streifenfraß der 4–6 mm großen, blauen Käfer; danach Fensterfraß der Larven, bei dem nur die untere Blatthaut bleibt. Die gelblichen Larven tragen meist eine schleimige Kothülle.",
     "Zuflug der Käfer ab etwa 12 °C; Larvenfraß zwei bis drei Wochen. Warmes, trockenes Wetter fördert die Vermehrung. Schwelle bei Gerste: 0,5–1,0 Eier oder Larven je Halm.",
     [fw("ks.haehnchen.vorbeugung.1", "Vorbeugung", KA("Die Quelle nennt keine vorbeugenden ackerbaulichen Maßnahmen, nur Kontrolle und Schadschwelle."), LS, "Steckbrief Getreidehähnchen", region="BY")]),
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Wintergerste wird fast nur als Futtergetreide genutzt, vor allem in der Schweinemast. Für den Handel zählen Hektolitergewicht, Tausendkornmasse und Sortierung.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt (beobachtet)",
        fw("ernte.zeitpunkt.de", "Beobachteter Erntetermin (DWD 2015–2024)",
           T("Median 8. Juli; die mittlere Hälfte der Meldungen lag zwischen 3. und 15. Juli."), DQ, "Jahresmelder Wintergerste, Phase Ernte",
           hinweis="Beobachtete Termine, eigene Auswertung.")),
    ang("ernte.nutzung", "Verwendung",
        fw("ernte.nutzung.de", "Futter und Braugerste", T("Fast ausschließlich Futtergetreide, vor allem für die Schweinemast; als Braugerste nehmen Brauereien Wintergerste nur selten an."),
           DWDH, DH)),
    ang("ernte.hlg", "Hektolitergewicht",
        fw("ernte.hlg.by", "Langjähriges Mittel in Bayern", Z(68), UB, "Abschnitt Ertrag und Qualität", einheit="kg/hl", region="BY",
           hinweis="„Knapp 68 kg“ – beobachtetes Praxismittel, kein Mindestwert des Handels. Eine Notenstufe der Sortenbeschreibung entspricht knapp 2 kg/hl."),
        fw("ernte.hlg.min", "Mindestwert des Handels", KA("Die LfL erwähnt geforderte Mindestwerte, nennt aber keine Zahl."),
           UB, "Abschnitt Vergleich Zweizeiler – Mehrzeiler", einheit="kg/hl", region="BY")),
    ang("ernte.tkm", "Tausendkornmasse und Sortierung",
        fw("ernte.tkm.by", "Tausendkornmasse, langjähriges Mittel", Z(49), UB, "Abschnitt Ertrag und Qualität", einheit="g", region="BY"),
        fw("ernte.sortierung.by", "Anteil über 2,5-mm-Sieb, langjähriges Mittel", Z(88), UB, "Abschnitt Ertrag und Qualität", einheit="%", region="BY")),
    ang("ernte.protein", "Rohprotein",
        fw("ernte.protein.by", "Rohprotein im Korn", Z(12), LFLB, "Tabelle 1a", einheit="% der Trockenmasse", region="BY")),
    ang("ernte.lagerung", "Lagerfeuchte",
        fw("ernte.lagerung.de", "Maximale Kornfeuchte für die Lagerung", KA("In den gelesenen Quellen keine Angabe für Gerste gefunden."),
           IPZ, "Seite Wintergerste", einheit="%", region="BY")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['wg.standort.fruchtfolge.by', 'wg.standort.fruchtfolge.halmbruch', 'wg.standort.fruchtfolge.schneeschimmel']
standort["folgefrucht"] = ['wro.standort.fruchtfolge.sh', 'wg.standort.vorfruchtwert.duev']

kultur = {"id": "wintergerste", "name": "Wintergerste", "lateinisch": "Hordeum vulgare", "reihenfolge": 7,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
