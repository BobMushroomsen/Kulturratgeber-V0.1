"""Erzeugt data/hafer.json. Aufruf: python3 scripts/hafer-erzeugen.py data/quellen.json data/hafer.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "ha", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018", "dwd-handbuch": "2015", "dwd-phaeno-ha": "2024",
    "lksh-anbautechnik-ha": "2022-03", "lfl-hafer-ueberblick": "2026"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-getreide-2026"; RK = "lfl-roggenkrankheiten"; LS = "lfl-getreideschaedlinge"
AT = "lksh-anbautechnik-ha"; ATF = "Tabelle Anbautechnik"; LKS = "lksh-sommerhafer"; LKSP = "Abschnitt Pflanzenschutz"
UB = "lfl-hafer-ueberblick"; UBF = "Überblick aus der Praxis"; IPZ = "lfl-ipz-hafer"
DWDH = "dwd-handbuch"; DH1 = "Beschreibung der Pflanzen, Getreide (S. 91)"; DH4 = "Phasenbeschreibung Getreide (S. 94)"
DH6 = "Phasenbeschreibung Getreide (S. 96)"

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Hafer ist anspruchslos an den Boden, braucht aber Wasser. Er wird fast nur im Frühjahr gesät und gilt in Getreidefruchtfolgen als Gesundungsfrucht.",
  "angaben": [
    ang("standort.boden", "Boden und Wasser",
        fw("standort.boden.de", "Ansprüche", T("Geringe Ansprüche an den Boden, für trockene Standorte aber wenig geeignet."), DWDH, DH1),
        fw("standort.boden.sh", "Ertragssichere Standorte", T("Gute Erträge in der Regel ab mehr als 30 Bodenpunkten bei ausreichender Wasserversorgung."), AT, ATF, region="SH"),
        fw("standort.boden.by", "Schälhafer", T("Die Qualität für Schälmühlen gelingt am ehesten auf Standorten mit gesicherter Wasserversorgung, ohne große Hitze während der Kornfüllung und bei trockener Abreife."),
           UB, UBF, region="BY")),
    ang("standort.ph", "pH-Wert",
        fw("standort.ph.sh", "Standortoptimaler pH-Wert", S(6.0, 7.0), AT, ATF, einheit="pH", region="SH")),
    ang("standort.winter", "Sommer- oder Winterhafer",
        fw("standort.winter.de", "Kälteempfindlich", T("Wegen seiner geringen Kältetoleranz wird Hafer überwiegend als Sommergetreide angebaut; Winterhafer kommt nur vereinzelt vor."), DWDH, DH1),
        fw("standort.winter.by", "Winterhafer", T("Wird wie Winterweizen im Herbst gesät; die längere Vegetationszeit bringt mehr Ertragspotenzial, der Anbau bleibt wegen nicht immer ausreichender Winterhärte aber riskant."),
           UB, UBF, region="BY")),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.sh", "Gesundungsfrucht mit Anbaupause", T("Hafer unterbricht in Getreidefruchtfolgen die Fußkrankheiten; er selbst braucht aber eine Anbaupause von mehr als vier Jahren."), AT, ATF, region="SH"),
        fw("standort.fruchtfolge.by.vorfrucht", "Vorfruchtwirkung", T("Hafer braucht vergleichsweise wenig Dünger und Pflanzenschutz und hat eine gute Vorfruchtwirkung."), UB, UBF, region="BY"),
        fw("standort.fruchtfolge.by.nematoden", "Getreidezystenälchen", T("Sommergetreide nur alle fünf bis sechs Jahre anbauen; Hackfrüchte, Ölfrüchte und Hülsenfrüchte senken die Zahl der Nematoden im Boden. Hafer gehört zu den besonders geschädigten Arten."),
           LS, "Steckbrief Getreide-, Haferzystenälchen", region="BY"),
        fw("standort.fruchtfolge.by.fusarium", "Fusarium-Befallslagen", T("Keine engen Getreide- und Maisfolgen; in Lagen mit alljährlichem Rispenfusarium auf Hafer verzichten."),
           RK, "Steckbrief Ähren- und Rispenfusariosen", region="BY")),
    ang("standort.vorfruchtwert", "N-Abschlag bei der Folgekultur",
        fw("standort.vorfruchtwert.duev", "Nach Getreide", Z(0), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Ernterückstände einarbeiten mindert Blattkrankheiten und Rost. Hafer braucht zur Keimung viel Wasser und ein Saatbett, das zügiges Auflaufen erlaubt.",
  "angaben": [
    ang("boden.stoppel", "Stoppelbearbeitung",
        fw("boden.stoppel.by", "Ernterückstände und Ausfallgetreide", T("Haferstroh und Ausfallgetreide sorgfältig einarbeiten; das mindert Septoria-Blattflecken, Kronenrost und Rispenfusarium."),
           RK, "Steckbriefe Septoria-Blattflecken, Haferkronenrost und Rispenfusariosen", region="BY")),
    ang("boden.saat", "Saatbett",
        fw("boden.saat.de", "Mindesttemperatur", T("Sommergetreide braucht zur Keimung Bodentemperaturen von mindestens 2–4 °C."), DWDH, DH1),
        fw("boden.saat.by", "Zügiges Auflaufen", T("Das Saatbett so vorbereiten, dass die Saat schnell aufläuft; das beugt der Streifenkrankheit vor."),
           RK, "Steckbrief Streifenkrankheit des Hafers", region="BY")),
    ang("boden.ungras", "Unkraut und Flughafer",
        fw("boden.ungras.sh", "Zeitpunkt", T("Unkraut und Ungras vom Dreiblattstadium bis zum Ende der Bestockung bekämpfen."), LKS, LKSP, region="SH"),
        fw("boden.ungras.by", "Flughafer", T("Flughafer in allen Gliedern der Fruchtfolge bekämpfen; er ist Nebenwirt für Septoria, Streifenkrankheit und Kronenrost."),
           RK, "Steckbriefe Streifenkrankheit, Septoria-Blattflecken und Haferkronenrost", region="BY")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
def sorte(name, kid, noten):
    return {"name": name, "merkmale": [fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, "Tabelle Sommerhafer, S. 68", einheit="Note 1–9")
                                       for key, bez, note in noten]}

N = lambda reife, lager, halm, mehltau, ke1, ke2, hl, spelz: [
    ("reife", "Reife (früh bis spät)", reife), ("lager", "Neigung zu Lager", lager), ("halmknicken", "Neigung zu Halmknicken", halm),
    ("mehltau", "Anfälligkeit für Mehltau", mehltau),
    ("ertrag1", "Kornertrag Stufe 1 (ohne Fungizid und Wachstumsregler)", ke1), ("ertrag2", "Kornertrag Stufe 2 (praxisüblich)", ke2),
    ("hl", "Hektolitergewicht", hl), ("spelzen", "Spelzenanteil", spelz)]

aussaat = {
  "einleitung": "Hafer wird so früh gesät, wie der Boden es zulässt, und tiefer als Gerste, weil er zum Keimen viel Wasser braucht. Späte Saat fördert Mehltau, Kronenrost, Flugbrand und die Fritfliege.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.de", "Saatzeit", T("Sommergetreide wird im phänologischen Erstfrühling gedrillt."), DWDH, DH1),
        fw("aussaat.saatzeit.sh", "Optimaler Saattermin", T("Zu Vegetationsbeginn; als spätere Saat gilt Ende März bis Anfang April."), AT, ATF, region="SH"),
        fw("aussaat.saatzeit.dwd", "Beobachtete Bestellung (DWD-Meldungen 2015–2024)",
           T("Median 27. März; die mittlere Hälfte der Meldungen lag zwischen 19. März und 5. April."),
           "dwd-phaeno-ha", "Jahresmelder Hafer, Phase Bestellung (BBCH 00)",
           hinweis="Beobachtete Termine, keine Empfehlung. Eigene Auswertung der DWD-Rohdaten."),
        fw("aussaat.saatzeit.by", "Früh säen", T("Frühe Saat beugt Kronenrost, Flugbrand und Mehltau vor."),
           RK, "Steckbriefe Haferkronenrost, Haferflugbrand und Mehltau", region="BY"),
        fw("aussaat.saatzeit.by.streifen", "Aber nicht in kalten, trockenen Boden", T("Frühe Saat in kalten, trockenen Boden fördert den Keimlingsbefall mit der Streifenkrankheit."),
           RK, "Steckbrief Streifenkrankheit des Hafers", region="BY")),
    ang("aussaat.saatstaerke", "Saatstärke",
        fw("aussaat.saatstaerke.optimal", "Saat zu Vegetationsbeginn", S(280, 320), AT, ATF, einheit="keimfähige Körner/m²", region="SH"),
        fw("aussaat.saatstaerke.spaet", "Spätere Saat (Ende März bis Anfang April)", S(350, 380), AT, ATF, einheit="keimfähige Körner/m²", region="SH"),
        fw("aussaat.saatmenge", "Saatmenge berechnen",
           T("Saatmenge (kg/ha) = keimfähige Körner je m² × Tausendkornmasse × 100 ÷ (Keimfähigkeit in % × Feldaufgang in %)."),
           AT, ATF, region="SH")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.sh", "Ablagetiefe", S(3, 5), AT, ATF, einheit="cm", region="SH", hinweis="Begründet mit dem hohen Wasserbedarf zur Keimung."),
        fw("aussaat.saattiefe.by", "Streifenkrankheit", T("Flache Saat fördert zügiges Auflaufen und beugt der Streifenkrankheit vor."),
           RK, "Steckbrief Streifenkrankheit des Hafers", region="BY",
           hinweis="Steht neben der Tiefenangabe der Kammer; beide Ziele (Keimwasser, schneller Aufgang) gegeneinander abwägen.")),
    ang("aussaat.saatgut", "Saatgut",
        fw("aussaat.saatgut.sh", "Ziel der Beizung", T("Gegen Haferflugbrand."), AT, ATF, region="SH"),
        fw("aussaat.saatgut.by", "Gesundes Saatgut", T("Zertifiziertes Saatgut verwenden; beim Nachbau nicht aus flugbrand- oder septoriabefallenen Beständen."),
           RK, "Steckbriefe Haferflugbrand und Septoria-Blattflecken", region="BY")),
  ],
  "sortenkriterien": [
    ang("sorte.kriterien", "Wichtige Merkmale",
        fw("sorte.kriterien.by", "Mehr als nur Ertrag", T("Neben dem Kornertrag zählen Standfestigkeit, Neigung zu Halmknicken und gleichzeitige Reife von Korn und Stroh; feuchtes Stroh verzögert die Ernte. Für den Verkauf geben Sorten mit hohem Hektolitergewicht mehr Sicherheit."),
           UB, UBF, region="BY"),
        fw("sorte.kriterien.by.lsv", "Landessortenversuche", T("Auf hohe, stabile Erträge, Standfestigkeit und Strohstabilität achten; für die Vermarktung zählt das Hektolitergewicht."), IPZ, "Einleitung", region="BY")),
    ang("sorte.krankheit", "Bedeutung der Krankheitsresistenz",
        fw("sorte.krankheit.by", "Bayern", T("Krankheiten treten bei Hafer kaum nennenswert auf, Mehltau ist normalerweise kein Problem; Resistenzen spielen daher eine untergeordnete Rolle."), UB, UBF, region="BY"),
        fw("sorte.krankheit.sh", "Schleswig-Holstein", T("Unter den Pilzkrankheiten hat besonders der Mehltau eine größere Bedeutung; vereinzelt tritt Kronenrost auf."), LKS, LKSP, region="SH")),
    ang("sorte.spelzen", "Spelzenfarbe",
        fw("sorte.spelzen.by", "Gelb-, Weiß- und Schwarzhafer", T("Fast alle neuen Sorten sind Gelbhafer. Schwarzhafer ist bei Pferdehaltern beliebt, bringt etwas weniger Ertrag und wird von Schälmühlen nicht abgenommen."), UB, UBF, region="BY")),
    ang("sorte.stufen", "Ertragsnoten lesen",
        fw("sorte.stufen.de", "Behandlungsstufen", T("Stufe 1 ist der Anbau ohne Fungizid und Wachstumsregler, Stufe 2 der praxisübliche Anbau."),
           BSL, "Erläuterungen, Prüfmethodik (S. 20)")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 (Sommerhafer, Gelbhafer) – keine Sortenempfehlung. Noten 1–9: bei Lager, Halmknicken und Mehltau sind niedrige Noten günstig, bei Kornertrag und Hektolitergewicht hohe; Reife 1 = sehr früh; Spelzenanteil 1 = sehr niedrig.",
  "beispielsorten": [
    sorte("Apollon", "apollon", N(5, 4, 4, 7, 5, 5, 6, 3)),
    sorte("Caledon", "caledon", N(5, 5, 4, 1, 7, 7, 7, 3)),
    sorte("Karl", "karl", N(5, 5, 5, 1, 6, 6, 7, 1)),
    sorte("Lion", "lion", N(5, 4, 3, 7, 5, 5, 7, 1)),
  ],
}

# ---------------- 4 Nährstoffe ----------------
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
LFLB = "lfl-basisdaten"; LFLD = "lfl-leitfaden-duengung"
naehr = {
  "einleitung": "Der N-Bedarfswert der Düngeverordnung gilt für 55 dt/ha. Hafer braucht vergleichsweise wenig Dünger; zu viel Stickstoff fördert Lager und Kronenrost. Sommergetreide hat einen geringen Schwefelbedarf.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        duev("n.bedarf.de", "Hafer bei 55 dt/ha", Z(130), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 55 dt/ha – keine Düngeempfehlung."),
        fw("n.bedarf.winter.by", "Winterhafer", Z(130), LFLB, "Tabelle 9a", einheit="kg N/ha", region="BY",
           hinweis="Eigene Zeile der LfL-Basisdaten; gleicher Wert wie Sommerhafer. Ausgangswert, keine Düngeempfehlung.")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Der Düngebedarf ergibt sich erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 10 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha brauchen die Zustimmung der zuständigen Behörde."),
            duev("n.ertrag.ab", "Mindestabschlag je 10 dt/ha Minderertrag", Z(15), "Anlage 4, Tabelle 3")),
        ang("n.nmin", "Verfügbarer Stickstoff im Boden (Nmin)",
            duev("n.nmin.de", "Abschlag", T("Der im Frühjahr gemessene oder nach Richtwerten angesetzte Nmin-Gehalt wird abgezogen."),
                 "§ 4 Absatz 1 Nr. 3 und Absatz 4", einheit=None),
            fw("n.nmin.by", "Probenahmetiefe", T("Mindestens 60 cm; anders als beim Wintergetreide wird der Nmin-Wert beim Sommerhafer nicht bis 90 cm hochgerechnet."), LFLB,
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
        fw("naehr.verteilung.sh", "Gabenteilung", T("1. Gabe zur Saat bzw. zu Vegetationsbeginn 70–80 %, 2. Gabe zum Schossen (BBCH 30–32) 20–30 % der Gesamtmenge."),
           AT, ATF, region="SH", hinweis="Den aktuellen Vegetationsverlauf beachten."),
        fw("naehr.verteilung.by", "Nicht überdüngen", T("Überhöhte Stickstoffdüngung fördert Kronenrost; ausgewogen düngen."), RK, "Steckbrief Haferkronenrost", region="BY")),
    ang("naehr.n", "Stickstoff im Erntegut",
        fw("naehr.n.korn", "Korn, Sommerhafer", Z(1.51), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="Korn mit 86 % Trockenmasse, 11 % Rohprotein."),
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
        fw("naehr.mg.stroh", "Stroh", Z(0.20), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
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
BB = "jki-bbch"; DQ = "dwd-phaeno-ha"; KN = "Hafer"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Getreide, S. {seite}")
def m(id, bez, text, quelle, fund, region="BY"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
dwd = lambda *a: K.dwd(DQ, KN, *a)

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Korn über Quellung, Keimwurzel und Keimscheide bis zum Auflaufen (BBCH 09): die Keimscheide durchbricht die Bodenoberfläche.", 18),
   "zeitraum": dwd("00", "Bestellung", "00", "27.03.", "19.03.", "05.04."),
   "massnahmen": [m("00.saat", "Aussaat", "Zu Vegetationsbeginn mit 280–320 keimfähigen Körnern/m² in 3–5 cm Tiefe; spätere Saat mit 350–380 Körnern/m².", AT, ATF, region="SH"),
                  m("00.n1", "1. N-Gabe", "Zur Saat bzw. zu Vegetationsbeginn 70–80 % der geplanten N-Menge.", AT, ATF, region="SH")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Erstes Blatt tritt aus der Keimscheide (BBCH 10); danach je ein entfaltetes Laubblatt pro Stufe bis 9 und mehr Blätter (BBCH 19).", 18),
   "zeitraum": dwd("10", "Auflaufen", "10", "12.04.", "06.04.", "19.04."),
   "massnahmen": [m("10.erkennen", "Hafer erkennen", "Hafer lässt sich gleich nach dem Auflaufen an den rechts gedrehten Blättern erkennen; die anderen Getreidearten drehen links.", DWDH, DH4, region="DE"),
                  m("10.unkraut", "Unkraut und Ungras", "Bekämpfung ab dem Dreiblattstadium bis zum Ende der Bestockung.", LKS, LKSP, region="SH"),
                  m("10.fritfliege", "Fritfliege", "Eiablage im Frühjahr an den Blattscheiden vom Keimblatt- bis zum Dreiblattstadium; spät gesäter Hafer ist besonders gefährdet.", LS, "Steckbrief Fritfliege")]},
  {"code": "20–29", "name": "Bestockung",
   "beschreibung": bb("20", "Vom ersten sichtbaren Bestockungstrieb (BBCH 21) bis zur maximalen Zahl der Bestockungstriebe (BBCH 29).", 19),
   "zeitraum": K.keinz(DQ, KN, "20", "Für die Bestockung gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("20.laeuse", "Blattläuse kontrollieren", "Bestände häufig auf Blattläuse kontrollieren; sie übertragen die Haferröte.", AT, ATF, region="SH"),
                  m("20.haferroete", "Haferröte erkennen", "Das von Blattläusen übertragene Gelbverzwergungsvirus färbt die Haferblätter rötlich.", LKS, LKSP, region="SH")]},
  {"code": "30–39", "name": "Schossen",
   "beschreibung": bb("30", "Halme strecken sich (BBCH 30), Knoten werden sichtbar (BBCH 31–33). Mit BBCH 37 erscheint das Fahnenblatt, bei BBCH 39 ist es voll entwickelt.", 19),
   "zeitraum": dwd("30", "Schossen", "31", "15.05.", "08.05.", "22.05."),
   "massnahmen": [m("30.n2", "2. N-Gabe", "Zum Schossen (BBCH 30–32) 20–30 % der geplanten N-Menge.", AT, ATF, region="SH"),
                  m("30.mehltau", "Mehltau beobachten", "Auf weiße, watteartige Pusteln an Blattspreiten und -scheiden achten; warme Witterung (15–22 °C) ohne Starkregen fördert den Pilz.", RK, "Steckbrief Mehltau")]},
  {"code": "41–49", "name": "Rispenschwellen",
   "beschreibung": bb("40", "Blattscheide des Fahnenblattes verlängert sich und schwillt an (BBCH 41–45) und öffnet sich (BBCH 47).", 20),
   "zeitraum": K.keinz(DQ, KN, "40", "Für dieses Stadium gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("40.kronenrost", "Kronenrost", "Kronenrost braucht Wärme und tritt erst später im Jahr auf; auf leuchtend orangerote, pulvrige Rostlager achten.", RK, "Steckbrief Haferkronenrost")]},
  {"code": "51–59", "name": "Rispenschieben",
   "beschreibung": bb("50", "Spitze der Rispe tritt aus der Blattscheide (BBCH 51); bei BBCH 59 ist die Rispe vollständig sichtbar.", 20),
   "zeitraum": dwd("50", "Rispenschieben", "51", "09.06.", "04.06.", "15.06."),
   "massnahmen": [m("50.haehnchen", "Getreidehähnchen", "Schwelle bei Hafer: 0,75–1,5 Eier oder Larven je Fahnenblatt.", LS, "Steckbrief Getreidehähnchen"),
                  m("50.flugbrand", "Flugbrand", "Nach dem Rispenschieben auf schwarze, verstäubende Sporenmassen zwischen den Spelzen achten; solche Bestände nicht für den Nachbau verwenden.", RK, "Steckbrief Haferflugbrand"),
                  m("50.septoria", "Septoria und Streifenkrankheit", "Nach dem Rispenschieben auf rotbraune Blattflecken an den oberen Blättern achten.", RK, "Steckbriefe Streifenkrankheit und Septoria-Blattflecken")]},
  {"code": "61–69", "name": "Blüte",
   "beschreibung": bb("60", "Erste Staubgefäße sichtbar (BBCH 61), Mitte der Blüte (BBCH 65), Ende der Blüte (BBCH 69).", 21),
   "zeitraum": K.keinz(DQ, KN, "60", "Die Blüte meldet der DWD nur beim Winterroggen."),
   "massnahmen": [m("60.selbst", "Selbstbefruchter", "Hafer befruchtet sich überwiegend selbst; die Blüte hängt daher wenig von der Witterung ab.", DWDH, DH1, region="DE")]},
  {"code": "71–77", "name": "Fruchtentwicklung",
   "beschreibung": bb("70", "Körner wachsen von wässrigem Inhalt (BBCH 71) zur Milchreife; bei BBCH 75 haben alle Körner ihre endgültige Größe, Inhalt milchig.", 21),
   "zeitraum": dwd("70", "Milchreife", "75", "02.07.", "25.06.", "09.07."),
   "massnahmen": [m("70.reife", "Reife ansprechen", "Hafer reift in Bestand und Rispe ungleichmäßig; zur Bestimmung die am weitesten entwickelten Körner in der Rispenmitte ansehen.", DWDH, DH6, region="DE"),
                  m("70.zystenaelchen", "Zystenälchen kontrollieren", "Ab Mitte Juni an kümmernden Pflanzen die Wurzeln auf weiße bis braune, zitronenförmige Zysten prüfen.", LS, "Steckbrief Getreide-, Haferzystenälchen")]},
  {"code": "83–89", "name": "Reife",
   "beschreibung": bb("80", "Teigreife (BBCH 85): Fingernageleindruck geht zurück. Gelbreife (BBCH 87): Eindruck bleibt. Vollreife (BBCH 89): Korn hart.", 22),
   "zeitraum": dwd("80", "Gelbreife", "87", "18.07.", "11.07.", "25.07."),
   "massnahmen": [m("80.ernte", "Ernte vorbereiten", "Lager vermeiden und rechtzeitig ernten; die Kornfeuchte rasch auf höchstens 14 % bringen.", UB, UBF)]},
  {"code": "92–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Totreife (BBCH 92): Korn lässt sich mit dem Daumennagel nicht mehr eindrücken. BBCH 99 bezeichnet das Erntegut.", 22),
   "zeitraum": dwd("90", "Ernte", None, "05.08.", "28.07.", "13.08."),
   "massnahmen": [m("90.stoppel", "Nach der Ernte", "Ernterückstände und Ausfallhafer einarbeiten.", RK, "Steckbriefe Septoria-Blattflecken und Haferkronenrost")]},
]
bbch = {"einleitung": "Entwicklungsstadien nach BBCH-Skala mit beobachtetem Zeitraum (DWD) und den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen).",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
ks, eppo = K.ks, K.eppo
eintraege = [
  ks("mehltau", "Echter Mehltau", "Krankheit", eppo("ERYSGA", "Blumeria graminis f. sp. avenae", "mehltau"), RK, "Steckbrief Mehltau",
     "Watteartige weiße Pusteln auf Blattspreiten und -scheiden, später schmutzig bräunliche, abwischbare Beläge mit kleinen schwarzen Fruchtkörpern; befallene Flächen vergilben.",
     "Beim Hafer vor allem Befall der Blätter. Der Pilz überwintert auf Glatthafer; späte Saat, mastige Bestände, windgeschützte feuchte Lagen und 15–22 °C ohne Starkregen fördern ihn. Zur wirtschaftlichen Bedeutung beim Hafer gibt es wenig Erfahrung.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten.", "Hafer früh säen.", "Weniger anfällige Sorten wählen.", "Stickstoff bedarfsgerecht in mehreren Gaben düngen."]),
  ks("kronenrost", "Haferkronenrost", "Krankheit", eppo("PUCCCO", "Puccinia coronata", "kronenrost"), RK, "Steckbrief Haferkronenrost",
     "Rundliche bis ovale Rostlager mit pulvrigem, leuchtend orangerotem Inhalt auf Blattspreiten und -scheiden; später ringförmig darum schwarze, von der Blatthaut bedeckte Lager. Starker Befall führt zur Notreife.",
     "Braucht Wärme und tritt erst später im Jahr auf; rasche Vermehrung bei 15–25 °C und kurzer Blattnässe, etwa Tau. Zwischenwirt ist der Kreuzdorn. Gefährdet sind spät reifende Bestände; überhöhte N-Düngung fördert den Befall.",
     ["In Befallslagen weniger anfällige, frühreife Sorten wählen.", "Hafer früh säen.", "Ausgewogen mit Stickstoff düngen.", "Ernterückstände und Ausfallgetreide einarbeiten.", "Flughafer bekämpfen.", "In Feldnähe keinen Kreuzdorn neu pflanzen."]),
  ks("streifen", "Streifenkrankheit des Hafers", "Krankheit", eppo("PYRNAV", "Pyrenophora avenae (Drechslera avenae)", "streifen"), RK, "Steckbrief Streifenkrankheit des Hafers",
     "Stark befallene Keimlinge sterben vor dem Auflaufen. Später ist das älteste Blatt vom Grund her streifig verfärbt, die folgenden Blätter zeigen längliche, violettrote Flecken mit hellem Zentrum; Pflanzen bleiben zurück. Nach dem Rispenschieben langgestreckte rotbraune Flecken zwischen den Blattadern.",
     "Wird mit dem Saatgut übertragen. Frühe Saat in kalten, trockenen Boden fördert den Keimlingsbefall; später breitet sich der Pilz bei Wärme und Feuchte aus. Spätere Blattflecken haben meist keine wirtschaftliche Bedeutung.",
     ["Gesundes Saatgut verwenden.", "Saatbett für zügiges Auflaufen vorbereiten, flach säen.", "Flughafer in allen Fruchtfolgegliedern bekämpfen."]),
  ks("septoria", "Septoria-Blattflecken des Hafers", "Krankheit", eppo("PHSPAV", "Parastagonospora avenae (Septoria avenae)", "septoria"), RK, "Steckbrief Septoria-Blattfleckenkrankheit des Hafers",
     "Zuerst kleine, rotviolette, meist spindelförmige Flecken, daraus unregelmäßige rotbraune bis braungraue Flecken, auch auf Blattscheiden und Halm. Bei Feuchte dunkle Fruchtkörper mit rosa Sporenschleim. An verbräunten Stellen knickt der Halm vor der Reife um („Hoher Halmbruch“).",
     "In einzelnen feuchtkühlen Jahren und Lagen gefährlich; regenreiche, kühle Sommer beschleunigen die Ausbreitung. Nebenwirte sind Flughafer, Glatthafer und weitere Gräser.",
     ["Haferernterückstände sorgfältig einarbeiten.", "In Befallslagen standfeste, strohstabile und frühreife Sorten wählen.", "Flughafer bekämpfen.", "Saatgut möglichst aus gesunden Beständen, gebeizt."]),
  ks("fusarium", "Rispenfusariosen", "Krankheit", eppo("GIBBZE", "Fusarium graminearum (und weitere Fusarium-Arten)", "fusarium"), RK, "Steckbrief Ähren- und Rispenfusariosen",
     "Einzelne Ährchen oder Rispenäste taub oder mit Schmachtkorn, oft auch unsichtbar befallen; bei Feuchte rosa Sporenschleim, später Schwärzepilze. Taube Rispenteile haben auch andere Ursachen.",
     "Ab dem Rispenschieben bei warmer, zeitweise feuchter Witterung. Der spät abreifende Hafer ist besonders gefährdet; es entstehen auch Pilzgifte. Enge Getreide- und Maisfolgen, Stress, kurzes Stroh und starke Halmverkürzung fördern den Befall.",
     ["Keine engen Getreide- und Maisfolgen; in Lagen mit alljährlichem Befall auf Hafer verzichten.", "Frühreife Sorten wählen.", "Ernterückstände sorgfältig einarbeiten.", "Keine zu starke Halmverkürzung, Bestände nicht schwächen.", "Rechtzeitig ernten und das Erntegut schnell trocknen."]),
  ks("flugbrand", "Haferflugbrand", "Krankheit", eppo("USTIAV", "Ustilago avenae", "flugbrand"), RK, "Steckbrief Haferflugbrand",
     "Nach dem Rispenschieben schwarze, verstäubende Sporenmassen zwischen den Spelzen; zur Ernte bleiben nur leere Rispenäste. Befallene Pflanzen sind meist etwas kleiner.",
     "Übertragung über unsichtbar infiziertes Saatgut. Warme Keimbedingungen mit Bodentemperaturen über 16 °C, etwa nach später Saat, fördern die Keimlingsinfektion. Heute vor allem in Vermehrungsbeständen gefährlich.",
     ["Zertifiziertes Saatgut verwenden; beim Nachbau nicht aus befallenen Beständen.", "Hafer früh säen und die Jugendentwicklung fördern."]),
  ks("blattlaeuse", "Blattläuse (Gelbverzwergungsvirus)", "Schädling",
     eppo("BYDV00", "Barley yellow dwarf virus (übertragen von Blattläusen)", "blattlaeuse"), LS, "Steckbrief Blattläuse",
     "Große Getreideblattlaus grün bis rötlich mit schwarzen Röhrchen und langen Fühlern; Haferblattlaus rundlich, grünlich mit rötlichem Band um die rostroten Röhrchen; Bleiche Getreideblattlaus hellgrün mit grünem Rückenstreifen. Saugen an Blättern und Rispen.",
     "Zuflug geflügelter Läuse von Mitte Mai bis Ende Juni; 15–25 °C und überwiegend trockenes Wetter sind günstig. Massenvermehrung in Einzeljahren vor allem an Weizen und Hafer. Hohe späte N-Gaben fördern den Befall.",
     ["Keine hohen, späten Stickstoffgaben.", "Nützlinge schonen."]),
  ks("fritfliege", "Fritfliege", "Schädling", eppo("OSCIFR", "Oscinella frit", "fritfliege"), LS, "Steckbrief Fritfliege",
     "Im Frühjahr vergilbende Herztriebe bei noch grünen Hüllblättern, an der Triebbasis eine glasig-weiße, beinlose Larve bis 5 mm. Im Frühsommer zerstörte Kornanlagen in der Haferrispe („Fritkörner“), teils taube Rispen.",
     "Drei Generationen im Jahr. Eiablage im Frühjahr vom Keim- bis Dreiblattstadium, im Frühsommer an die Kornanlagen von Gerste und Hafer. Massenauftreten nach überwiegend trocken-warmer Witterung; späte Frühjahrssaaten sind besonders gefährdet.",
     ["Hafer nicht zu spät säen.", "Das Pflanzenwachstum fördern."]),
  ks("haehnchen", "Getreidehähnchen", "Schädling", eppo("LEMAME", "Oulema melanopus (Rothalsiges Getreidehähnchen; dazu O. lichenis)", "haehnchen"), LS, "Steckbrief Getreidehähnchen",
     "Ab Anfang Mai Streifenfraß der 4–6 mm großen, blauen Käfer; danach Fensterfraß der Larven, bei dem nur die untere Blatthaut bleibt. Die gelblichen Larven tragen meist eine schleimige Kothülle.",
     "Zuflug der Käfer ab etwa 12 °C; Larvenfraß zwei bis drei Wochen. Warmes, trockenes Wetter fördert die Vermehrung. Weizen und Hafer werden am häufigsten befallen. Schwelle bei Hafer: 0,75–1,5 Eier oder Larven je Fahnenblatt.",
     [fw("ks.haehnchen.vorbeugung.1", "Vorbeugung", KA("Die Quelle nennt keine vorbeugenden ackerbaulichen Maßnahmen, nur Kontrolle und Schadschwelle."), LS, "Steckbrief Getreidehähnchen", region="BY")]),
  ks("zystenaelchen", "Haferzystenälchen", "Schädling",
     fw("ks.zystenaelchen.erreger", "Erreger", T("Heterodera avenae"), LS, "Steckbrief Getreide-, Haferzystenälchen", region="BY"),
     LS, "Steckbrief Getreide-, Haferzystenälchen",
     "Anfangs nesterweise, später großflächig schlecht bestocktes, kümmerndes, verfärbtes Getreide mit Kümmerrispen; kurzes, dicht verzweigtes Wurzelwerk. Ab Mitte Juni weiße, später dunkelbraune, zitronenförmige Zysten von etwa 1 mm an den Wurzeln.",
     "Larven schlüpfen von März bis Mai, verteilt über mehrere Jahre. Hafer gehört mit Sommerweizen und Sommergerste zu den besonders geschädigten Arten. Ähnliche Schadbilder entstehen durch Nährstoffmangel, Verdichtung, Staunässe, Trockenheit oder Gelbverzwergung.",
     ["Weniger anfällige Sorten anbauen.", "Sommergetreide nur alle fünf bis sechs Jahre.", "Hack-, Öl- und Hülsenfrüchte in die Fruchtfolge nehmen."]),
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Für den Handel zählt beim Hafer vor allem das Hektolitergewicht. Schälmühlen verlangen zusätzlich Sortierung, niedrigen Spelzenanteil und gute Entspelzbarkeit. Wegen des hohen Fettgehalts muss Hafer trocken gelagert werden.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt",
        fw("ernte.zeitpunkt.de", "Beobachteter Erntetermin (DWD 2015–2024)",
           T("Median 5. August; die mittlere Hälfte der Meldungen lag zwischen 28. Juli und 13. August."), DQ, "Jahresmelder Hafer, Phase Ernte",
           hinweis="Beobachtete Termine, eigene Auswertung."),
        fw("ernte.zeitpunkt.spaet", "Zuletzt geerntet", T("Hafer steht von allen Getreidearten am längsten auf dem Halm und wird zuletzt geerntet."), DWDH, DH1)),
    ang("ernte.hl", "Hektolitergewicht",
        fw("ernte.hl.by", "Mindestanforderung des Handels", S(50, 55), UB, UBF, einheit="kg/hl", region="BY",
           hinweis="Je nach Abnehmer und Verwendung; die niedrigeren Werte gelten für Futterhafer."),
        fw("ernte.hl.sh", "Zu starke Halmverkürzung", T("Eine zu starke Einkürzung kann zu schwachem Hektolitergewicht führen."), AT, ATF, region="SH")),
    ang("ernte.schael", "Schälhafer",
        fw("ernte.schael.by", "Anforderungen der Schälmühlen", T("Größere, einheitliche Partien hoher Qualität; teils Vorgaben zu Sortierung, Spelzenanteil, Entspelzbarkeit und Sorte."), UB, UBF, region="BY")),
    ang("ernte.lagerung", "Kornfeuchte und Lagerung",
        fw("ernte.lagerung.by", "Maximale Kornfeuchte", Z(14), UB, UBF, einheit="%", region="BY",
           hinweis="Rasch erreichen; Hafer sorgfältig und trocken einlagern, weil er wegen des hohen Fettgehalts leicht verdirbt.")),
    ang("ernte.protein", "Rohprotein",
        fw("ernte.protein.by", "Rohprotein im Korn, Sommerhafer", Z(11), LFLB, "Tabelle 1a", einheit="% der Trockenmasse", region="BY",
           hinweis="Durchschnittswert für die Nährstoffbilanz, kein Handelswert.")),
    ang("ernte.merkmale", "Qualitätsmerkmale der Sortenliste",
        fw("ernte.merkmale.de", "Beschriebene Merkmale", T("Die Sortenliste beschreibt Sortierung über 2,0 und 2,5 mm, Hektolitergewicht, Spelzenanteil und den Anteil nicht entspelzter Körner."),
           BSL, "Tabelle Sommerhafer, S. 68")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['ha.standort.fruchtfolge.by.nematoden', 'ha.standort.fruchtfolge.by.fusarium', 'ha.standort.fruchtfolge.sh']
standort["folgefrucht"] = ['ha.standort.fruchtfolge.by.vorfrucht', 'ww.standort.vorfrucht.sh', 'wro.standort.fruchtfolge.sh', 'sg.standort.fruchtfolge.sh.hafer']

kultur = {"id": "hafer", "name": "Hafer", "lateinisch": "Avena sativa", "reihenfolge": 9,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
