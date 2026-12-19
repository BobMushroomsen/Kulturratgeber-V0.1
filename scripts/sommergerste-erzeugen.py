"""Erzeugt data/sommergerste.json. Aufruf: python3 scripts/sommergerste-erzeugen.py data/quellen.json data/sommergerste.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "sg", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018", "dwd-handbuch": "2015", "dwd-phaeno-sg": "2024",
    "lksh-anbautechnik-sg": "2022-03"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-getreide-2026"; GK = "lfl-gerstenkrankheiten"; LS = "lfl-getreideschaedlinge"
AT = "lksh-anbautechnik-sg"; ATF = "Tabelle Anbautechnik"; LKS = "lksh-sommergerste"; IPZ = "lfl-ipz-sommergerste"
DWDH = "dwd-handbuch"; DH1 = "Beschreibung der Pflanzen, Getreide (S. 91)"; DH2 = "Beschreibung der Pflanzen, Getreide (S. 92)"
DH3 = "Beschreibung der Pflanzen, Getreide (S. 94)"; DH5 = "Beschreibung der Pflanzen, Getreide (S. 95)"
LKSP = "Abschnitt Pflanzenschutz"

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Sommergerste wird vor allem als Braugerste angebaut. Für Braugerste zählt ein niedriger Eiweißgehalt; der gelingt nur auf passenden Böden mit geringer Stickstoff-Nachlieferung und sich früh erwärmendem Boden.",
  "angaben": [
    ang("standort.boden", "Boden und Klima",
        fw("standort.boden.de", "Braugerste", T("Geeignet sind gut mit Nährstoffen versorgte, leichte Böden mit geringer Stickstoff-Nachlieferung. Der Boden sollte sich im zeitigen Frühjahr schnell erwärmen, damit die Gerste zügig und gleichmäßig aufläuft."),
           DWDH, DH2),
        fw("standort.boden.sh.brau", "Braugerste in Schleswig-Holstein", T("Auf besseren Geestböden ohne hohe Stickstoff-Nachlieferung empfohlen."), AT, ATF, region="SH"),
        fw("standort.boden.sh.futter", "Futtergerste", T("Gute Erträge in der Regel ab mehr als 30 Bodenpunkten."), AT, ATF, region="SH")),
    ang("standort.ph", "pH-Wert",
        fw("standort.ph.sh", "Standortoptimaler pH-Wert", S(5.5, 7.0), AT, ATF, einheit="pH", region="SH",
           hinweis="Bei sehr niedrigen pH-Werten ist eine Kalkung in der Fruchtfolge vor der Sommergerste sinnvoll.")),
    ang("standort.nutzung", "Sommer- oder Wintergerste",
        fw("standort.nutzung.de", "Sommergerste als Futter", T("Weil Wintergerste deutlich mehr Ertrag bringt, wird Sommergerste nur in Ausnahmefällen als Futter angebaut, etwa nach Auswinterung der Wintergerste oder wenn die Braugerstenqualität nicht erreicht wird."),
           DWDH, DH2)),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.sh.hafer", "Nicht nach Hafer", T("Nach Hafer drohen Ertragseinbußen durch Nematoden."), AT, ATF, region="SH"),
        fw("standort.fruchtfolge.sh.brau", "Braugerste", T("Nicht nach Vorfrüchten, die viel Stickstoff nachliefern."), AT, ATF, region="SH"),
        fw("standort.fruchtfolge.by.nematoden", "Getreidezystenälchen", T("Sommergetreide nur alle fünf bis sechs Jahre anbauen; Hackfrüchte, Ölfrüchte und Hülsenfrüchte senken die Zahl der Nematoden im Boden."),
           LS, "Steckbrief Getreide-, Haferzystenälchen", region="BY"),
        fw("standort.fruchtfolge.by.nachbar", "Abstand zur Wintergerste", T("Keine Gerste nach Gerste und Sommergerste möglichst nicht neben Wintergerste anbauen; das fördert Netzflecken, Rhynchosporium, Mehltau, Zwerg- und Gelbrost."),
           GK, "Steckbriefe Netzflecken, Rhynchosporium, Mehltau, Zwergrost und Gelbrost", region="BY")),
    ang("standort.vorfruchtwert", "Gerste als Vorfrucht",
        fw("standort.vorfruchtwert.duev", "N-Abschlag bei der Folgekultur nach Getreide", Z(0), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Ernterückstände und Ausfallgetreide gut einzuarbeiten mindert Blattkrankheiten und Schädlinge. Die Frühjahrssaat braucht einen abgetrockneten, erwärmten Boden.",
  "angaben": [
    ang("boden.stoppel", "Stoppelbearbeitung",
        fw("boden.stoppel.by", "Ernterückstände und Ausfallgetreide", T("Ernterückstände sorgfältig einarbeiten, die Stoppelrotte fördern und Ausfallgetreide früh beseitigen."),
           GK, "Steckbriefe Netzflecken, Rhynchosporium, Mehltau und Zwergrost", region="BY"),
        fw("boden.stoppel.minierfliege", "Minierfliegen", T("Tiefgründige Bodenbearbeitung und Unterpflügen befallener Strohreste."), LS, "Steckbrief Minierfliegen", region="BY"),
        fw("boden.stoppel.sattelmuecke", "Sattelmücke", T("Tiefe Pflugfurche im Herbst und Queckenbekämpfung."), LS, "Steckbrief Sattelmücke", region="BY")),
    ang("boden.saat", "Bodenzustand zur Saat",
        fw("boden.saat.de", "Mindesttemperatur", T("Sommergetreide braucht zur Keimung Bodentemperaturen von mindestens 2–4 °C. Nässe verhindert manchmal die Saat zum besten Zeitpunkt."),
           DWDH, DH1 + " und S. 94")),
    ang("boden.ungras", "Unkraut und Ungras",
        fw("boden.ungras.sh", "Zeitpunkt", T("Die Unkraut- und Ungrasbekämpfung sollte vom Dreiblattstadium bis zum Ende der Bestockung erfolgen."), LKS, LKSP, region="SH")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
def sorte(name, kid, noten, qual):
    m = []
    for key, bez, note in noten:
        m.append(fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, "Tabelle Sommergerste, S. 46", einheit="Note 1–9"))
    for key, bez, note in qual:
        m.append(fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, "Tabelle Sommergerste, Qualität, S. 47", einheit="Note 1–9"))
    return {"name": name, "merkmale": m}

N = lambda lager, mehltau, netz, rhy, ram, zwerg, ke1, ke2: [
    ("lager", "Neigung zu Lager", lager), ("mehltau", "Anfälligkeit für Mehltau", mehltau),
    ("netzflecken", "Anfälligkeit für Netzflecken", netz), ("rhynchosporium", "Anfälligkeit für Rhynchosporium", rhy),
    ("ramularia", "Anfälligkeit für Ramularia", ram), ("zwergrost", "Anfälligkeit für Zwergrost", zwerg),
    ("ertrag1", "Kornertrag Stufe 1 (ohne Fungizid und Wachstumsregler)", ke1), ("ertrag2", "Kornertrag Stufe 2 (praxisüblich)", ke2)]
Q = lambda voll, eiweiss: [("vollgerste", "Vollgersteanteil", voll), ("eiweiss", "Eiweißgehalt", eiweiss)]

aussaat = {
  "einleitung": "Sommergerste wird so früh gesät, wie der Boden es zulässt. Je später die Saat, desto mehr Körner je Quadratmeter. Eine späte Saat fördert Virusübertragung, Mehltau, Zwergrost und Flugbrand.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.de", "Saatzeit", T("Im phänologischen Erstfrühling, etwa zur Forsythienblüte."), DWDH, DH3),
        fw("aussaat.saatzeit.sh", "Optimaler Saattermin", T("Zu Vegetationsbeginn; als spätere Saat gilt Ende März bis Mitte April."), AT, ATF, region="SH"),
        fw("aussaat.saatzeit.dwd", "Beobachtete Bestellung (DWD-Meldungen 2015–2024)",
           T("Median 26. März; die mittlere Hälfte der Meldungen lag zwischen 19. März und 5. April."),
           "dwd-phaeno-sg", "Jahresmelder Sommergerste, Phase Bestellung (BBCH 00)",
           hinweis="Beobachtete Termine, keine Empfehlung. Eigene Auswertung der DWD-Rohdaten."),
        fw("aussaat.saatzeit.by", "Früh säen", T("Eine frühe Sommergerstensaat beugt Verzwergungsviren, Mehltau, Zwergrost und Flugbrand vor; eine verspätete Saat fördert sie."),
           GK, "Steckbriefe Gerstenkrankheiten", region="BY")),
    ang("aussaat.saatstaerke", "Saatstärke",
        fw("aussaat.saatstaerke.optimal", "Saat zu Vegetationsbeginn", S(280, 320), AT, ATF, einheit="keimfähige Körner/m²", region="SH"),
        fw("aussaat.saatstaerke.spaet", "Spätere Saat (Ende März bis Mitte April)", S(350, 450), AT, ATF, einheit="keimfähige Körner/m²", region="SH"),
        fw("aussaat.saatmenge", "Saatmenge berechnen",
           T("Saatmenge (kg/ha) = keimfähige Körner je m² × Tausendkornmasse × 100 ÷ (Keimfähigkeit in % × Feldaufgang in %)."),
           AT, ATF, region="SH")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.sh", "Ablagetiefe", S(2, 3), AT, ATF, einheit="cm", region="SH")),
    ang("aussaat.saatgut", "Saatgut",
        fw("aussaat.saatgut.sh", "Ziel der Beizung", T("Gegen Flugbrand und Streifenkrankheit."), AT, ATF, region="SH"),
        fw("aussaat.saatgut.by", "Gesundes Saatgut", T("Zertifiziertes Saatgut verwenden; beim Nachbau nicht aus flugbrandbefallenen Beständen."),
           GK, "Steckbrief Gerstenflugbrand", region="BY")),
  ],
  "sortenkriterien": [
    ang("sorte.handel", "Braugerste",
        fw("sorte.handel.sh", "Mit dem Handel abstimmen", T("Die Sorte für Braugerste mit dem aufnehmenden Handel abstimmen, damit die Ware vermarktet werden kann."), AT, ATF, region="SH")),
    ang("sorte.kriterien", "Wichtige Merkmale",
        fw("sorte.kriterien.by", "Kriterien der Sortenempfehlung", T("Neben dem Ertrag zählen Lagerneigung, Krankheitsresistenzen, Qualität und die Anforderungen der aufnehmenden Hand. Empfohlen wird eine Sorte erst nach mindestens zwei Jahren im Landessortenversuch."),
           IPZ, "Abschnitt Landessortenversuche und Sortenberatung", region="BY"),
        fw("sorte.kriterien.zwergrost", "Frühreife bei Sommergerste", T("Besonders bei Sommergerste wenig anfällige, zumindest frühreife Sorten wählen (Zwergrost)."),
           GK, "Steckbrief Zwergrost", region="BY")),
    ang("sorte.stufen", "Ertragsnoten lesen",
        fw("sorte.stufen.de", "Behandlungsstufen", T("Stufe 1 ist der Anbau ohne Fungizid und Wachstumsregler, Stufe 2 der praxisübliche Anbau."),
           BSL, "Erläuterungen, Prüfmethodik (S. 20)")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 – keine Sortenempfehlung. Noten 1–9: bei Lager und Krankheitsanfälligkeit sind niedrige Noten günstig, beim Kornertrag und Vollgersteanteil hohe; beim Eiweißgehalt bedeutet eine niedrige Note wenig Eiweiß.",
  "beispielsorten": [
    sorte("Applaus", "applaus", N(5, 2, 4, 7, 6, 5, 5, 6), Q(6, 1)),
    sorte("Belladonna", "belladonna", N(4, 5, 4, 3, 4, 3, 7, 7), Q(6, 1)),
    sorte("Bounty", "bounty", N(5, 2, 4, 4, 5, 5, 7, 7), Q(7, 1)),
  ],
}

# ---------------- 4 Nährstoffe ----------------
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
LFLB = "lfl-basisdaten"; LFLD = "lfl-leitfaden-duengung"
naehr = {
  "einleitung": "Der N-Bedarfswert der Düngeverordnung gilt für 50 dt/ha. Für Braugerste wird Stickstoff bewusst knapp bemessen, damit der Eiweißgehalt niedrig bleibt. Sommergetreide hat einen geringen Schwefelbedarf.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        duev("n.bedarf.de", "Sommergerste bei 50 dt/ha", Z(140), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 50 dt/ha – keine Düngeempfehlung."),
        fw("n.bedarf.brau.by", "Sommerbraugerste bei 50 dt/ha", Z(120), LFLB, "Tabelle 9a", einheit="kg N/ha", region="BY",
           hinweis="Eigene Zeile der LfL-Basisdaten für Braugerste; Sommerfuttergerste dort 140 kg N/ha. Ausgangswert, keine Düngeempfehlung."),
        fw("n.bedarf.brau.sh", "Sommerbraugerste in Schleswig-Holstein", S(80, 100), AT, ATF, einheit="kg N/ha", region="SH",
           hinweis="Die Kammer rät, die N-Menge für Braugerste je nach Standort und Nachlieferung in diesem Rahmen zu begrenzen. Das ist eine Obergrenze für die Düngung, kein Bedarfswert.")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Der Düngebedarf ergibt sich erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 10 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha brauchen die Zustimmung der zuständigen Behörde."),
            duev("n.ertrag.ab", "Mindestabschlag je 10 dt/ha Minderertrag", Z(15), "Anlage 4, Tabelle 3")),
        ang("n.nmin", "Verfügbarer Stickstoff im Boden (Nmin)",
            duev("n.nmin.de", "Abschlag", T("Der im Frühjahr gemessene oder nach Richtwerten angesetzte Nmin-Gehalt wird abgezogen."),
                 "§ 4 Absatz 1 Nr. 3 und Absatz 4", einheit=None),
            fw("n.nmin.by", "Probenahmetiefe", T("Mindestens 60 cm; anders als beim Wintergetreide wird der Nmin-Wert nicht bis 90 cm hochgerechnet."), LFLB,
               "Tabelle 9a", region="BY")),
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
    ang("naehr.verteilung", "Aufteilung der N-Gaben",
        fw("naehr.verteilung.sh", "Gabenteilung", T("1. Gabe zur Saat bzw. zu Vegetationsbeginn 60–70 %, 2. Gabe zum Schossen (BBCH 30–32) 30–40 % der Gesamtmenge."),
           AT, ATF, region="SH", hinweis="Den aktuellen Vegetationsverlauf beachten.")),
    ang("naehr.n", "Stickstoff im Erntegut",
        fw("naehr.n.futter", "Korn, Sommerfuttergerste", Z(1.65), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="Korn mit 86 % Trockenmasse, 12 % Rohprotein."),
        fw("naehr.n.brau", "Korn, Sommerbraugerste", Z(1.38), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="10 % Rohprotein."),
        fw("naehr.n.stroh", "Stroh", Z(0.50), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY")),
    ang("naehr.p", "Phosphat (P₂O₅)",
        fw("naehr.p.korn", "Korn", Z(0.80), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.stroh", "Stroh", Z(0.30), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.sh", "Beispiel Schleswig-Holstein", Z(40), AT, ATF, einheit="kg P₂O₅/ha", region="SH",
           hinweis="Beispiel für Bodengruppe 2 (Sl2), Gehaltsklasse C, 60 dt/ha. Der eigene Bedarf richtet sich nach DüV, Bodenanalyse und Ertrag; bei mehr als 25 mg P₂O₅/100 g Boden nur in Höhe der Abfuhr.")),
    ang("naehr.k", "Kalium (K₂O)",
        fw("naehr.k.korn", "Korn", Z(0.60), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.stroh", "Stroh", Z(1.70), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.sh", "Beispiel Schleswig-Holstein", Z(110), AT, ATF, einheit="kg K₂O/ha", region="SH", hinweis="Gleiches Beispiel wie beim Phosphat.")),
    ang("naehr.mg", "Magnesium (MgO)",
        fw("naehr.mg.korn", "Korn", Z(0.20), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.stroh", "Stroh", Z(0.10), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.sh", "Beispiel Schleswig-Holstein", Z(30), AT, ATF, einheit="kg MgO/ha", region="SH", hinweis="Gleiches Beispiel wie beim Phosphat.")),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.leicht", "Düngebedarf, leichte Böden", S(10, 20), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Sommergetreide gehört zu den Kulturen mit geringem Schwefelbedarf."),
        fw("naehr.s.mittel", "Düngebedarf, mittlere Böden", S(0, 10), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.schwer", "Düngebedarf, schwere Böden", Z(0), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.sh", "Beispiel Schleswig-Holstein", S(10, 20), AT, ATF, einheit="kg SO₄/ha", region="SH",
           hinweis="In der Quelle als „SO4“ angegeben; die Einheit weicht von der LfL-Angabe in kg S ab.")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"; DQ = "dwd-phaeno-sg"; KN = "Sommergerste"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Getreide, S. {seite}")
def m(id, bez, text, quelle, fund, region="BY"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
dwd = lambda *a: K.dwd(DQ, KN, *a)

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Korn über Quellung, Keimwurzel und Keimscheide bis zum Auflaufen (BBCH 09): die Keimscheide durchbricht die Bodenoberfläche.", 18),
   "zeitraum": dwd("00", "Bestellung", "00", "26.03.", "19.03.", "05.04."),
   "massnahmen": [m("00.saat", "Aussaat", "Zu Vegetationsbeginn mit 280–320 keimfähigen Körnern/m² in 2–3 cm Tiefe; spätere Saat mit 350–450 Körnern/m².", AT, ATF, region="SH"),
                  m("00.n1", "1. N-Gabe", "Zur Saat bzw. zu Vegetationsbeginn 60–70 % der geplanten N-Menge.", AT, ATF, region="SH")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Erstes Blatt tritt aus der Keimscheide (BBCH 10); danach je ein entfaltetes Laubblatt pro Stufe bis 9 und mehr Blätter (BBCH 19).", 18),
   "zeitraum": dwd("10", "Auflaufen", "10", "11.04.", "04.04.", "18.04."),
   "massnahmen": [m("10.unkraut", "Unkraut und Ungras", "Bekämpfung ab dem Dreiblattstadium bis zum Ende der Bestockung.", LKS, LKSP, region="SH"),
                  m("10.nematoden", "Zystenälchen", "Die Larven schlüpfen von März bis Mai; auf leichten, lockeren Böden und bei kühlfeuchtem Wetter ist das Risiko am größten.", LS, "Steckbrief Getreide-, Haferzystenälchen")]},
  {"code": "20–29", "name": "Bestockung",
   "beschreibung": bb("20", "Vom ersten sichtbaren Bestockungstrieb (BBCH 21) bis zur maximalen Zahl der Bestockungstriebe (BBCH 29).", 19),
   "zeitraum": K.keinz(DQ, KN, "20", "Für die Bestockung gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("20.laeuse", "Blattläuse beobachten", "Blattläuse übertragen das Gelbverzwergungsvirus; spät gesäte Sommergerste ist besonders gefährdet. Warndiensthinweise beachten.", GK, "Steckbrief Gelb- und Weizenverzwergungsviren")]},
  {"code": "30–39", "name": "Schossen",
   "beschreibung": bb("30", "Halme strecken sich (BBCH 30), Knoten werden sichtbar (BBCH 31–33). Mit BBCH 37 erscheint das Fahnenblatt, bei BBCH 39 ist es voll entwickelt.", 19),
   "zeitraum": dwd("30", "Schossen", "31", "15.05.", "07.05.", "22.05."),
   "massnahmen": [m("30.n2", "2. N-Gabe", "Zum Schossen (BBCH 30–32) 30–40 % der geplanten N-Menge.", AT, ATF, region="SH"),
                  m("30.schwellen", "Blattkrankheiten kontrollieren", "Schwellen im Gerstenmodell Bayern (Befallshäufigkeit auf den Indikationsblättern): Netzflecken 20 %, Mehltau und Rhynchosporium 50 %, Zwergrost 30 % der Haupttriebe.", GK, "Steckbriefe Netzflecken, Mehltau, Rhynchosporium und Zwergrost"),
                  m("30.sattelmuecke", "Sattelmücke", "Ab Mitte Mai schlüpfen die Mücken; Eiablage auf den obersten beiden Blattetagen mit der Lupe kontrollieren. Schwelle: Eigelege auf 20–30 % der Pflanzen bei ausreichend hoher Luftfeuchte.", LS, "Steckbrief Sattelmücke")]},
  {"code": "41–49", "name": "Ähren- und Rispenschwellen",
   "beschreibung": bb("40", "Blattscheide des Fahnenblattes verlängert sich und schwillt an (BBCH 41–45), öffnet sich (BBCH 47); bei BBCH 49 werden Grannenspitzen sichtbar.", 20),
   "zeitraum": K.keinz(DQ, KN, "40", "Für dieses Stadium gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("40.minierfliege", "Minierfliegen", "Ab der zweiten Maihälfte auf Eigrübchen und Gangminen achten. Schwelle an Sommergerste: etwa zehn Eier oder Junglarven je Halm.", LS, "Steckbrief Minierfliegen")]},
  {"code": "51–59", "name": "Ährenschieben",
   "beschreibung": bb("50", "Ährenspitze tritt aus der Blattscheide (BBCH 51); bei BBCH 59 ist die Ähre vollständig sichtbar.", 20),
   "zeitraum": dwd("50", "Ährenschieben", "51", "06.06.", "31.05.", "12.06."),
   "massnahmen": [m("50.wasser", "Wasserversorgung", "Zwischen Schossen und Blüte ist der Wasserbedarf des Getreides am höchsten.", DWDH, DH5, region="DE"),
                  m("50.haehnchen", "Getreidehähnchen", "Schwelle bei Gerste: 0,5–1,0 Eier oder Larven je Halm (alle Blätter zählen).", LS, "Steckbrief Getreidehähnchen"),
                  m("50.flugbrand", "Flugbrand", "Nach dem Ährenschieben auf Ähren mit schwarzbraunen Sporenmassen achten; solche Bestände nicht für den Nachbau verwenden.", GK, "Steckbrief Gerstenflugbrand")]},
  {"code": "61–69", "name": "Blüte",
   "beschreibung": bb("60", "Erste Staubgefäße sichtbar (BBCH 61), Mitte der Blüte (BBCH 65), Ende der Blüte (BBCH 69).", 21),
   "zeitraum": K.keinz(DQ, KN, "60", "Die Blüte meldet der DWD nur beim Winterroggen."),
   "massnahmen": [m("60.ramularia", "Ramularia", "Ramularia-Flecken erscheinen nach dem Ährenschieben; Stress durch starke Sonne fördert sie.", GK, "Steckbrief Ramularia-Sprenkelkrankheit")]},
  {"code": "71–77", "name": "Fruchtentwicklung",
   "beschreibung": bb("70", "Körner wachsen von wässrigem Inhalt (BBCH 71) zur Milchreife; bei BBCH 75 haben alle Körner ihre endgültige Größe, Inhalt milchig.", 21),
   "zeitraum": K.keinz(DQ, KN, "70", "Bei der Sommergerste meldet der DWD keine Milchreife."),
   "massnahmen": [m("70.zystenaelchen", "Zystenälchen kontrollieren", "Im Juni und Juli an kümmernden Pflanzen die Wurzeln auf weiße bis braune, zitronenförmige Zysten prüfen.", LS, "Steckbrief Getreide-, Haferzystenälchen")]},
  {"code": "83–89", "name": "Reife",
   "beschreibung": bb("80", "Teigreife (BBCH 85): Fingernageleindruck geht zurück. Gelbreife (BBCH 87): Eindruck bleibt. Vollreife (BBCH 89): Korn hart.", 22),
   "zeitraum": dwd("80", "Gelbreife", "87", "12.07.", "03.07.", "19.07."),
   "massnahmen": []},
  {"code": "92–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Totreife (BBCH 92): Korn lässt sich mit dem Daumennagel nicht mehr eindrücken. BBCH 99 bezeichnet das Erntegut.", 22),
   "zeitraum": dwd("90", "Ernte", None, "31.07.", "22.07.", "08.08."),
   "massnahmen": [m("90.stoppel", "Nach der Ernte", "Ernterückstände einarbeiten, die Stoppelrotte fördern und Ausfallgetreide früh beseitigen.", GK, "Steckbriefe Netzflecken, Rhynchosporium und Zwergrost")]},
]
bbch = {"einleitung": "Entwicklungsstadien nach BBCH-Skala mit beobachtetem Zeitraum (DWD) und den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen).",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
ks, eppo = K.ks, K.eppo
eintraege = [
  ks("mehltau", "Echter Mehltau", "Krankheit", eppo("ERYSGH", "Blumeria graminis f. sp. hordei", "mehltau"), GK, "Steckbrief Mehltau",
     "Zuerst spinnwebartig zarte weiße Pusteln auf Blattspreiten und -scheiden, später filzige Beläge; die Flächen vergilben und werden braun.",
     "Frühe Erwärmung im Frühjahr, hohe Luftfeuchte ohne starken Regen, leichte warme Böden und windgeschützte Lagen. Gefördert durch Sommergerste neben Wintergerste und späte Saat. Nach dem Schossen gewisse Altersresistenz. Schwelle im Gerstenmodell Bayern: 50 %.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten.", "Sommergerste früh säen und wenig anfällige Sorten wählen.", "Möglichst keine Sommergerste neben Wintergerste.", "Stickstoff bedarfsgerecht düngen."]),
  ks("netzflecken", "Netzfleckenkrankheit", "Krankheit", eppo("PYRNTE", "Pyrenophora teres", "netzflecken"), GK, "Steckbrief Netzfleckenkrankheit",
     "Braune, netzartig gezeichnete oder fleckige Blattsymptome unregelmäßiger Form, meist mit gelbem Hof; die Bräunung bleibt auch in vergilbtem Gewebe sichtbar.",
     "Wechsel von Regenperioden und Sonnentagen über 20 °C; Taunächte reichen für Infektionen. Quellen sind Ernterückstände, Ausfallgetreide und Saatgut. Schwelle im Gerstenmodell Bayern: 20 % ab Schossbeginn.",
     ["Ernterückstände sorgfältig einarbeiten, Ausfallgetreide früh beseitigen.", "Keine Gerste nach Gerste und keine Sommergerste neben Wintergerste.", "Weniger anfällige Sorten wählen."]),
  ks("rhynchosporium", "Rhynchosporium-Blattflecken", "Krankheit", eppo("RHYNSE", "Rhynchosporium secalis", "rhynchosporium"), GK, "Steckbrief Rhynchosporium-Blattfleckenkrankheit",
     "Anfangs ovale, wässrig graugrüne Flecken (1–2 cm) auf Blattspreiten und in den Blattachseln, später mit fahlgrauem Zentrum und dunkelbraunem Rand; zuerst nesterweise.",
     "Häufige Blattnässe bei 10–20 °C; enge Gerstenfolgen, flache Stoppelbearbeitung und feuchte Standorte fördern den Befall. Schwelle im Gerstenmodell Bayern: 50 %.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten.", "Keine Gerste nach Gerste und keine Sommergerste neben Wintergerste.", "Weniger anfällige Sorten wählen."]),
  ks("zwergrost", "Zwergrost", "Krankheit", eppo("PUCCHD", "Puccinia hordei", "zwergrost"), GK, "Steckbrief Zwergrost",
     "Kleine, punktförmige, orangebraune Rostpusteln mit hellem Hof, verstreut auf den Blattspreiten; später auch auf Blattscheiden und Ähren.",
     "Warmer Frühsommer (18–25 °C) mit Taunächten; gefördert durch verspätete Saat der Sommergerste und Wintergerste in der Nachbarschaft. Schwelle im Gerstenmodell Bayern: 30 % befallene Haupttriebe.",
     ["Ausfallgetreide beseitigen.", "Sommergerste früh säen, nicht direkt neben Wintergerste.", "Wenig anfällige, zumindest frühreife Sorten wählen.", "Keine reifeverzögernde Stickstoff-Spätdüngung."]),
  ks("gelbrost", "Gelbrost", "Krankheit", eppo("PUCCST", "Puccinia striiformis", "gelbrost"), GK, "Steckbrief Gelbrost",
     "Gelb-orange Rostlager ohne deutlichen Hof, streifenförmig zwischen den Blattnerven; befallene Teile vergilben erst in Streifen, dann großflächig. Bei Weizen und Triticale häufiger als bei Gerste.",
     "Feuchtes Frühjahr und feuchter Frühsommer mit 10–15 °C; über 20 °C wird der Pilz gehemmt. Gefördert durch Befall im Vorjahr und die Nachbarschaft von Sommer- und Wintergerste.",
     ["Ausfallgetreide sorgfältig beseitigen.", "Sommerung räumlich von der Winterung trennen, möglichst nicht in Hauptwindrichtung von Wintergerste.", "Stickstoff bedarfsgerecht düngen."]),
  ks("ramularia", "Ramularia-Sprenkelkrankheit", "Krankheit", eppo("RAMUCC", "Ramularia collo-cygni", "ramularia"), GK, "Steckbrief Ramularia-Sprenkelkrankheit",
     "Nach dem Ährenschieben schokoladenbraune, 1–2 mm² große, von den Blattadern begrenzte Flecken mit meist gelbem Hof; später wirken Blätter, Halme und Grannen gesprenkelt.",
     "Symptome nach dem Ährenschieben. Der Pilz breitet sich als Schwächeparasit in Gewebe aus, das durch Stress, etwa starke Sonne, vorgeschädigt ist.",
     ["Physiologischem Stress vorbeugen: ausgewogene Düngung, passende Bestandesdichte, Lager vermeiden."]),
  ks("flugbrand", "Gerstenflugbrand", "Krankheit", eppo("USTINH", "Ustilago nuda", "flugbrand"), GK, "Steckbrief Gerstenflugbrand",
     "Nach dem Ährenschieben Ähren voller schwarzbrauner Brandsporen, anfangs von einem silbrigen Häutchen bedeckt; nach dem Verwehen bleiben leere Ährenspindeln.",
     "Übertragung über unsichtbar infiziertes Saatgut. Kühles Wetter während einer langen, offenen Blüte und verspätete Saat der Sommergerste begünstigen den Befall.",
     ["Zertifiziertes Saatgut verwenden; beim Nachbau nicht aus befallenen Beständen.", "Sommergerste früh säen."]),
  ks("blattlaeuse", "Blattläuse (Gelbverzwergungsvirus)", "Schädling",
     eppo("BYDV00", "Barley yellow dwarf virus (übertragen von Blattläusen)", "blattlaeuse"), GK, "Steckbrief Gelb- und Weizenverzwergungsviren",
     "Nach Frühjahrsinfektion gelbes Fahnenblatt, vorzeitige Reife mit schlechter Kornausbildung und früher Befall mit Schwärzepilzen. Verwechslung mit Pilzbefall, Nährstoffmangel, Kälte oder Nässe möglich.",
     "Infektion im Frühjahr beim Flug der Blattläuse, auch von befallenem Wintergetreide aus. Verspätete Saat der Sommergerste und warmes Frühjahr fördern die Übertragung.",
     ["Sommergerste früh säen.", "Ausfallgetreide beseitigen, Wegraine während des Blattlausflugs kurz halten.", "Frühreife Sorten und dichte Bestände wählen."]),
  ks("haehnchen", "Getreidehähnchen", "Schädling", eppo("LEMAME", "Oulema melanopus (Rothalsiges Getreidehähnchen)", "haehnchen"), LS, "Steckbrief Getreidehähnchen",
     "Ab Anfang Mai Streifenfraß der 4–6 mm großen, blauen Käfer; danach Fensterfraß der Larven, bei dem nur die untere Blatthaut bleibt. Die gelblichen Larven tragen meist eine schleimige Kothülle.",
     "Zuflug der Käfer ab etwa 12 °C; Larvenfraß zwei bis drei Wochen. Warmes, trockenes Wetter fördert die Vermehrung. Schwelle bei Gerste: 0,5–1,0 Eier oder Larven je Halm.",
     [fw("ks.haehnchen.vorbeugung.1", "Vorbeugung", KA("Die Quelle nennt keine vorbeugenden ackerbaulichen Maßnahmen, nur Kontrolle und Schadschwelle."), LS, "Steckbrief Getreidehähnchen", region="BY")]),
  ks("minierfliegen", "Minierfliegen", "Schädling", eppo("HYDRGR", "Hydrellia griseola (dazu Agromyza-Arten)", "minierfliegen"), LS, "Steckbrief Minierfliegen",
     "Im Frühsommer feine, parallel zu den Blattadern laufende Fraßrinnen, dann längliche bis birnenförmige, silbrig durchscheinende Blattminen mit weißlichen, beinlosen Larven bis 5 mm. Später vertrocknen die Minen.",
     "Ab der zweiten Maihälfte; hohe Luftfeuchte fördert den Befall. Schäden nur bei Massenbefall an Sommergerste. Schwelle: etwa zehn Eier oder Junglarven je Halm.",
     ["Tiefgründige Bodenbearbeitung, befallene Strohreste unterpflügen."]),
  ks("zystenaelchen", "Getreidezystenälchen", "Schädling",
     fw("ks.zystenaelchen.erreger", "Erreger", T("Heterodera avenae"), LS, "Steckbrief Getreide-, Haferzystenälchen", region="BY"),
     LS, "Steckbrief Getreide-, Haferzystenälchen",
     "Anfangs nesterweise, später großflächig schlecht bestocktes, kümmerndes, verfärbtes Getreide; kurzes, dicht verzweigtes Wurzelwerk. Ab Mitte Juni weiße, später dunkelbraune, zitronenförmige Zysten von etwa 1 mm an den Wurzeln.",
     "Larven schlüpfen von März bis Mai, besonders auf leichten, lockeren Böden bei kühlfeuchtem Wetter; folgt Trockenheit, steigt der Schaden. Sommergerste gehört zu den besonders geschädigten Arten.",
     ["Weniger anfällige Sorten anbauen.", "Sommergetreide nur alle fünf bis sechs Jahre.", "Hack-, Öl- und Hülsenfrüchte in die Fruchtfolge nehmen."]),
  ks("sattelmuecke", "Sattelmücke", "Schädling",
     fw("ks.sattelmuecke.erreger", "Erreger", T("Haplodiplosis marginata"), LS, "Steckbrief Sattelmücke", region="BY"),
     LS, "Steckbrief Sattelmücke",
     "Wuchshemmung, angeschwollene Blattscheiden und steckenbleibende Ähren; in sattelförmigen Vertiefungen am Halm erst glasig-weiße, später ziegelrote Larven bis 5 mm. Halme knicken unter Last um.",
     "Mückenschlupf und Eiablage ab Mitte Mai, bei kühlem oder trockenem Wetter bis Anfang Juli; vor allem auf schweren, wasserhaltigen Böden und bei engen Getreidefolgen. Gefährdet sind vor allem Sommergerste und Weizen.",
     ["Weite Fruchtfolge.", "Quecken bekämpfen.", "Tiefe Pflugfurche im Herbst."]),
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Bei Braugerste entscheidet ein niedriger Eiweißgehalt über die Qualität; dazu kommen Vollgersteanteil und die Mälzungseigenschaften der Sorte. Futtergerste wird vor allem nach Ertrag bewertet.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt (beobachtet)",
        fw("ernte.zeitpunkt.de", "Beobachteter Erntetermin (DWD 2015–2024)",
           T("Median 31. Juli; die mittlere Hälfte der Meldungen lag zwischen 22. Juli und 8. August."), DQ, "Jahresmelder Sommergerste, Phase Ernte",
           hinweis="Beobachtete Termine, eigene Auswertung.")),
    ang("ernte.brau", "Braugerste",
        fw("ernte.brau.de", "Qualitätsbestimmend", T("Die Anforderungen an Braugerste sind hoch; entscheidend ist ein niedriger Rohproteingehalt."), DWDH, DH2),
        fw("ernte.brau.protein", "Rohprotein im Korn, Sommerbraugerste", Z(10), LFLB, "Tabelle 1a", einheit="% der Trockenmasse", region="BY",
           hinweis="Durchschnittswert für die Nährstoffbilanz, kein Grenzwert des Handels."),
        fw("ernte.brau.grenze", "Höchstwert für Eiweiß im Handel", KA("In den gelesenen Quellen keine Zahl gefunden; die Kammer verweist auf die Abstimmung mit dem aufnehmenden Handel."),
           AT, ATF, einheit="%", region="SH")),
    ang("ernte.futter", "Futtergerste",
        fw("ernte.futter.protein", "Rohprotein im Korn, Sommerfuttergerste", Z(12), LFLB, "Tabelle 1a", einheit="% der Trockenmasse", region="BY")),
    ang("ernte.merkmale", "Qualitätsmerkmale der Sortenliste",
        fw("ernte.merkmale.de", "Beschriebene Merkmale", T("Die Sortenliste beschreibt Marktwareanteil, Vollgersteanteil, Hektolitergewicht und Eiweißgehalt sowie Mälzungseigenschaften wie Extraktgehalt, Endvergärungsgrad, Friabilimeterwert, Viskosität und Beta-Glucan-Gehalt."),
           BSL, "Tabelle Sommergerste, Qualität, S. 47")),
    ang("ernte.lagerung", "Lagerfeuchte",
        fw("ernte.lagerung.de", "Maximale Kornfeuchte für die Lagerung", KA("In den gelesenen Quellen keine Angabe für Gerste gefunden."),
           IPZ, "Seite Sommergerste", einheit="%", region="BY")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['sg.standort.fruchtfolge.sh.hafer', 'sg.standort.fruchtfolge.sh.brau', 'sg.standort.fruchtfolge.by.nachbar']
standort["folgefrucht"] = ['ww.standort.vorfrucht.sh', 'wro.standort.fruchtfolge.sh', 'sg.standort.vorfruchtwert.duev']

kultur = {"id": "sommergerste", "name": "Sommergerste", "lateinisch": "Hordeum vulgare", "reihenfolge": 8,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
