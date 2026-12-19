"""Erzeugt data/winterroggen.json. Aufruf: python3 scripts/winterroggen-erzeugen.py data/quellen.json data/winterroggen.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "wro", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018", "dwd-handbuch": "2015", "dwd-phaeno-wro": "2024",
    "lksh-anbautechnik-roggen": "2022-03"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-getreide-2026"; LK = "lfl-roggenkrankheiten"; LS = "lfl-getreideschaedlinge"; AT = "lksh-anbautechnik-roggen"
LKS = "lksh-winterroggen"; IPZ = "lfl-ipz-roggen"; DWDH = "dwd-handbuch"; DH = "Beschreibung der Pflanzen, Getreide (S. 92)"
DH3 = "Beschreibung der Pflanzen, Getreide (S. 94)"; DH5 = "Beschreibung der Pflanzen, Getreide (S. 95–96)"
ATF = "Tabelle Anbautechnik"

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Winterroggen ist die anspruchsloseste Wintergetreideart: sehr winterhart, mit geringem Wärme- und Wasserbedarf und auch auf leichten Sandböden anbauwürdig. Auf nassen, schweren Böden neigt er zu üppigem Wuchs und Lager.",
  "angaben": [
    ang("standort.winterhaerte", "Winterhärte",
        fw("standort.winterhaerte.de", "Verträgliche Kahlfröste ohne Schaden", Z(-25), DWDH, DH, einheit="°C",
           hinweis="Die größte Winterhärte erreicht Roggen, wenn er vor der Vegetationsruhe in die Bestockung geht.")),
    ang("standort.boden", "Boden und Klima",
        fw("standort.boden.de", "Ansprüche", T("Geringer Wärmebedarf und Wasserverbrauch; auch auf ärmeren Böden mit geringer Wasserkapazität anbauwürdig. Auf nassen, schweren Böden reagiert er mit zu üppigem Wachstum und frühem Lager."),
           DWDH, DH),
        fw("standort.boden.leicht", "Roggen im Vergleich zu Weizen", T("Auf leichten Böden bringt Roggen höhere Erträge als Triticale, auf schweren Böden ist Weizen überlegen."),
           DWDH, "Beschreibung der Pflanzen, Getreide (S. 92, Abschnitt Triticale)"),
        fw("standort.boden.sh", "Bodenanspruch", T("Sandböden ab 25 Bodenpunkten."), AT, ATF, region="SH")),
    ang("standort.ph", "pH-Wert",
        fw("standort.ph.sh", "Optimaler pH-Wert (je nach Standort)", S(6.5, 7.0), AT, ATF, einheit="pH", region="SH")),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.sh", "Stellung in der Fruchtfolge",
           T("Roggen kann als abtragende Frucht in einer Getreidefruchtfolge stehen. Geeignete Getreide-Vorfrüchte sind Weizen, Gerste und Hafer; gut geeignete Vorfrüchte sind Raps, Mais, Ackerbohne und Erbse."),
           AT, ATF, region="SH"),
        fw("standort.fruchtfolge.by", "Fruchtfolge und Krankheiten",
           T("Enge Folgen von Wintergetreide fördern Halmbruch; Gerste und Roggen nicht zu eng nacheinander anbauen, weil der Erreger der Rhynchosporium-Blattflecken beide befällt."),
           LK, "Steckbriefe Halmbruchkrankheit und Rhynchosporium-Blattfleckenkrankheit", region="BY")),
    ang("standort.vorfruchtwert", "Roggen als Vorfrucht",
        fw("standort.vorfruchtwert.duev", "N-Abschlag bei der Folgekultur nach Getreide", Z(0), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Ernterückstände und Ausfallgetreide gut einzuarbeiten ist beim Roggen die wichtigste ackerbauliche Vorbeugung gegen Schneeschimmel, Halmbruch, Rhynchosporium, Braunrost und Mutterkorn.",
  "angaben": [
    ang("boden.saatbett", "Saatbett",
        fw("boden.saatbett.sh", "Beschaffenheit", T("Unten fest, oben locker und feinkrümelig."), AT, ATF, region="SH")),
    ang("boden.stoppel", "Stoppel- und Grundbodenbearbeitung",
        fw("boden.stoppel.by", "Ernterückstände einarbeiten",
           T("Alle Getreideernterückstände und aufgelaufenes Ausfallgetreide sorgfältig einarbeiten und die Stoppelrotte beschleunigen; eine nur flache Stoppelbearbeitung fördert Rhynchosporium."),
           LK, "Steckbriefe Schneeschimmel, Halmbruch, Rhynchosporium und Roggenbraunrost", region="BY"),
        fw("boden.stoppel.mutterkorn", "Mutterkorn", T("Ausgefallene Mutterkörner tief einpflügen."), LK, "Steckbrief Mutterkorn", region="BY"),
        fw("boden.stoppel.brachfliege", "Brachfliege", T("Tiefes Pflügen kann Schäden durch die Brachfliege mindern."), LS, "Steckbrief Brachfliege", region="BY")),
    ang("boden.ungras", "Ungräser",
        fw("boden.ungras.by", "Ungräser in allen Fruchtfolgegliedern bekämpfen",
           T("Quecken und andere Ungräser sind Wirte für Schneeschimmel, Halmbruch und Mutterkorn; sie sollten deshalb in der ganzen Fruchtfolge bekämpft werden."),
           LK, "Steckbriefe Schneeschimmel, Halmbruch und Mutterkorn", region="BY")),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
def sorte(name, kid, typ, seite, noten, fussnote=None):
    m = [fw(f"bsp.{kid}.typ", "Sortentyp", T(typ), BSL, f"Tabelle Winterroggen, S. {seite}",
            hinweis=fussnote)]
    for key, bez, note in noten:
        m.append(fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, f"Tabelle Winterroggen, S. {seite}", einheit="Note 1–9"))
    return {"name": name, "merkmale": m}

N = lambda lager, mehltau, rhy, braun, mk, ke1, ke2: [
    ("lager", "Neigung zu Lager", lager), ("mehltau", "Anfälligkeit für Mehltau", mehltau),
    ("rhynchosporium", "Anfälligkeit für Rhynchosporium", rhy), ("braunrost", "Anfälligkeit für Braunrost", braun),
    ("mutterkorn", "Anfälligkeit für Mutterkorn", mk), ("ertrag1", "Kornertrag Stufe 1 (ohne Fungizid und Wachstumsregler)", ke1),
    ("ertrag2", "Kornertrag Stufe 2 (praxisüblich)", ke2)]

aussaat = {
  "einleitung": "Roggen wird früher gesät als Weizen. Die Saatstärke richtet sich nach dem Saattermin: früh gesät dünner, spät gesät dichter. Zu frühe Saat fördert Mehltau, Braunrost, Rhynchosporium und Halmbruch.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.sh", "Saattermine",
           T("Früh: 15. September; normal: 1.–15. Oktober; spät: ab 15. Oktober."), AT, ATF, region="SH"),
        fw("aussaat.saatzeit.de", "Übliche Saatzeit", T("Winterroggen wird Ende September bis Anfang Oktober gesät, nach der Wintergerste und vor dem Winterweizen."),
           DWDH, DH3),
        fw("aussaat.saatzeit.dwd", "Beobachtete Bestellung (DWD-Meldungen 2015–2024)",
           T("Median 30. September; die mittlere Hälfte der Meldungen lag zwischen 24. September und 7. Oktober."),
           "dwd-phaeno-wro", "Jahresmelder Winterroggen, Phase Bestellung (BBCH 00)",
           hinweis="Beobachtete Termine, keine Empfehlung. Eigene Auswertung der DWD-Rohdaten."),
        fw("aussaat.saatzeit.by", "Nicht zu früh säen",
           T("Zu frühe Saat begünstigt Mehltau, Braunrost, Rhynchosporium und Halmbruch."),
           LK, "Steckbriefe Mehltau, Roggenbraunrost, Rhynchosporium und Halmbruch", region="BY")),
    ang("aussaat.saatstaerke", "Saatstärke",
        fw("aussaat.saatstaerke.frueh", "Früher Saattermin", S(140, 160), AT, ATF, einheit="keimfähige Körner/m²", region="SH"),
        fw("aussaat.saatstaerke.normal", "Normaler Saattermin", S(160, 220), AT, ATF, einheit="keimfähige Körner/m²", region="SH"),
        fw("aussaat.saatstaerke.spaet", "Spätsaat", S(220, 250), AT, ATF, einheit="keimfähige Körner/m²", region="SH",
           hinweis="Bei früher Saat und guten Bodenbedingungen eher die niedrige, bei später Saat und ungünstigen Bedingungen die hohe Saatmenge."),
        fw("aussaat.saatmenge", "Saatmenge berechnen",
           T("Saatmenge (kg/ha) = keimfähige Körner je m² × Tausendkornmasse × 100 ÷ (Keimfähigkeit in % × Feldaufgang in %)."),
           AT, ATF, region="SH")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.sh", "Ablagetiefe", S(1.5, 2), AT, ATF, einheit="cm", region="SH"),
        fw("aussaat.saattiefe.by", "Nicht zu tief", T("Wintergetreide nicht zu tief säen; das senkt das Halmbruchrisiko."),
           LK, "Steckbrief Halmbruchkrankheit", region="BY")),
    ang("aussaat.beize", "Saatgut",
        fw("aussaat.beize.sh", "Ziel der Saatgutbehandlung", T("Die Beizung richtet sich beim Roggen vor allem gegen Schneeschimmel und Roggenstängelbrand."),
           LKS, "Abschnitt Pflanzenschutz", region="SH"),
        fw("aussaat.beize.by", "Gesundes Saatgut", T("Saatgut aus gesund abgereiften, nicht lagernden Beständen verwenden, scharf reinigen, möglichst zertifiziert und frei von Mutterkorn."),
           LK, "Steckbriefe Schneeschimmel und Mutterkorn", region="BY")),
  ],
  "sortenkriterien": [
    ang("sorte.typ", "Hybrid- oder Populationssorte",
        fw("sorte.typ.de", "Einmischung von Populationssaatgut",
           T("Das Saatgut einiger Hybridsorten wird nur mit 10 % Beimischung einer Populationssorte verkauft. Das verbessert je nach Sorte die Befruchtung und senkt den Mutterkornbefall."),
           BSL, "Erläuterungen, Mutterkorn (S. 23)")),
    ang("sorte.kriterien", "Wichtige Merkmale",
        fw("sorte.kriterien.by", "Auswahlkriterien", T("Bei der Sortenwahl zählen vor allem Standfestigkeit, Krankheitsresistenz und die Anfälligkeit für Mutterkorn."),
           IPZ, "Abschnitt Landessortenversuche und Sortenberatung", region="BY"),
        fw("sorte.kriterien.mutterkorn", "Mutterkorn", T("Sorten mit guter Pollenschüttung und kurzer, einheitlicher Blüte sind weniger anfällig für Mutterkorn."),
           LK, "Steckbrief Mutterkorn", region="BY")),
    ang("sorte.stufen", "Ertragsnoten lesen",
        fw("sorte.stufen.de", "Behandlungsstufen", T("Stufe 1 ist der Anbau ohne Fungizid und Wachstumsregler, Stufe 2 der praxisübliche Anbau. Ist die Note in Stufe 2 höher als in Stufe 1, reagiert die Sorte überdurchschnittlich auf Pflanzenschutz."),
           BSL, "Erläuterungen, Prüfmethodik (S. 20)")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 – keine Sortenempfehlung. Noten 1–9: bei Lager und Krankheitsanfälligkeit sind niedrige Noten günstig, beim Kornertrag hohe.",
  "beispielsorten": [
    sorte("Conduct", "conduct", "Populationssorte", 78, N(7, 5, 5, 4, 3, 1, 1)),
    sorte("Inspector", "inspector", "Populationssorte", 78,
          [x for x in N(7, None, 5, 4, 3, 2, 2) if x[0] != "mehltau"]),
    sorte("KWS Tayo", "kws-tayo", "Hybridsorte", 78, N(4, 4, 4, 5, 4, 7, 8)),
    sorte("SU Performer", "su-performer", "Hybridsorte", 78, N(6, 5, 5, 5, 6, 6, 7),
          fussnote="Wird nur mit 10 % Beimischung einer Populationssorte in Verkehr gebracht."),
  ],
}

# ---------------- 4 Nährstoffe ----------------
def duev(id, bez, wert, fund, einheit="kg N/ha", hinweis=None):
    return fw(id, bez, wert, "duev", fund, einheit=einheit, hinweis=hinweis)
LFLB = "lfl-basisdaten"; LFLD = "lfl-leitfaden-duengung"
naehr = {
  "einleitung": "Der N-Bedarfswert der Düngeverordnung gilt für ein Ertragsniveau von 70 dt/ha. Roggen gehört zu den Kulturen mit mittlerem Schwefelbedarf. Eine Stickstoffdüngung im Herbst ist für Roggen nicht vorgesehen.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        duev("n.bedarf.de", "Winterroggen bei 70 dt/ha", Z(170), "Anlage 4, Tabelle 2",
             hinweis="Ausgangswert bei einem Ertragsniveau von 70 dt/ha – keine Düngeempfehlung.")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung: Der Düngebedarf ergibt sich erst nach den Zu- und Abschlägen unten. In nitratbelasteten Gebieten gelten zusätzliche Regeln.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            duev("n.ertrag.zu", "Höchstzuschlag je 10 dt/ha Mehrertrag", Z(10), "Anlage 4, Tabelle 3",
                 hinweis="Maßstab ist der Durchschnittsertrag der letzten fünf Jahre. Zuschläge über 40 kg N/ha brauchen die Zustimmung der zuständigen Behörde."),
            duev("n.ertrag.ab", "Mindestabschlag je 10 dt/ha Minderertrag", Z(15), "Anlage 4, Tabelle 3")),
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
            duev("n.vorfrucht.getreide", "Getreide, Silo- und Körnermais, Kartoffeln, Gemüse ohne Kohl", Z(0), "Anlage 4, Tabelle 7")),
    ],
  },
  "angaben": [
    ang("naehr.herbst", "Stickstoff im Herbst",
        duev("naehr.herbst.de", "Herbstdüngung", T("Winterroggen gehört nicht zu den Kulturen, die nach der Ernte der Vorfrucht im Herbst noch Stickstoff erhalten dürfen; die Ausnahmen gelten nur für Zwischenfrüchte, Winterraps, Feldfutter und Wintergerste nach Getreide."),
             "§ 6 Absatz 8 und 9", einheit=None)),
    ang("naehr.verteilung", "Aufteilung der N-Gaben",
        fw("naehr.verteilung.sh", "Gabenteilung", T("1. Gabe zu Vegetationsbeginn etwa 40 %, 2. Gabe zum Schossen (BBCH 30–32) 35–40 %, 3. Gabe (BBCH 39–47) 20–25 % der Gesamtmenge. Bei kleinen N-Mengen 2. und 3. Gabe eventuell zusammenlegen."),
           AT, ATF, region="SH", hinweis="Den aktuellen Vegetationsverlauf beachten.")),
    ang("naehr.n", "Stickstoff im Erntegut",
        fw("naehr.n.korn", "Korn", Z(1.51), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="Korn mit 86 % Trockenmasse."),
        fw("naehr.n.stroh", "Stroh", Z(0.50), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY")),
    ang("naehr.p", "Phosphat (P₂O₅)",
        fw("naehr.p.korn", "Korn", Z(0.80), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.stroh", "Stroh", Z(0.30), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY")),
    ang("naehr.k", "Kalium (K₂O)",
        fw("naehr.k.korn", "Korn", Z(0.60), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.stroh", "Stroh", Z(2.00), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY")),
    ang("naehr.mg", "Magnesium (MgO)",
        fw("naehr.mg.korn", "Korn", Z(0.10), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.stroh", "Stroh", Z(0.20), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY")),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.leicht", "Düngebedarf, leichte Böden", S(10, 30), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Winterroggen gehört zu den Kulturen mit mittlerem Schwefelbedarf."),
        fw("naehr.s.mittel", "Düngebedarf, mittlere Böden", S(5, 20), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.schwer", "Düngebedarf, schwere Böden", S(0, 10), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.pflanze", "Ausreichender Gehalt in der Pflanze", T("Wintergetreide: mehr als 0,30 % S in der Trockenmasse der ganzen oberirdischen Pflanze zu Schossbeginn bzw. im 1-Knoten-Stadium."),
           LFLD, "Tabelle 15 (S. 34)", region="BY")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"; DQ = "dwd-phaeno-wro"; KN = "Winterroggen"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Getreide, S. {seite}")
def m(id, bez, text, quelle, fund, region="BY"):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
dwd = lambda *a: K.dwd(DQ, KN, *a)

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Korn über Quellung, Keimwurzel und Keimscheide bis zum Auflaufen (BBCH 09): die Keimscheide durchbricht die Bodenoberfläche.", 18),
   "zeitraum": dwd("00", "Bestellung", "00", "30.09.", "24.09.", "07.10."),
   "massnahmen": [m("00.saat", "Aussaat", "Normaler Saattermin 1.–15. Oktober mit 160–220 keimfähigen Körnern/m² in 1,5–2 cm Tiefe.", AT, ATF, region="SH")]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Erstes Blatt tritt aus der Keimscheide (BBCH 10); danach je ein entfaltetes Laubblatt pro Stufe bis 9 und mehr Blätter (BBCH 19).", 18),
   "zeitraum": dwd("10", "Auflaufen", "10", "12.10.", "05.10.", "20.10."),
   "massnahmen": [m("10.fritfliege", "Fritfliege", "Frühe Herbstsaaten sind durch die Fritfliege gefährdet; die Eiablage erfolgt bis zum 3-Blatt-Stadium.", LS, "Steckbrief Fritfliege")]},
  {"code": "20–29", "name": "Bestockung",
   "beschreibung": bb("20", "Vom ersten sichtbaren Bestockungstrieb (BBCH 21) bis zur maximalen Zahl der Bestockungstriebe (BBCH 29).", 19),
   "zeitraum": K.keinz(DQ, KN, "20", "Für die Bestockung gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("20.winter", "Winterhärte", "Vor der Vegetationsruhe geht Roggen in die Bestockung und erreicht dann seine größte Winterhärte.", DWDH, DH, region="DE"),
                  m("20.n1", "1. N-Gabe", "Zu Vegetationsbeginn etwa 40 % der geplanten N-Menge.", AT, ATF, region="SH"),
                  m("20.schneeschimmel", "Nach der Schneeschmelze", "Bestände auf Schneeschimmel kontrollieren. Geschädigte Bestände früh mit Stickstoff versorgen; umbrechen nur bei weniger als 40 % des Sollbestands oder großen Lücken.", LK, "Steckbrief Schneeschimmel")]},
  {"code": "30–39", "name": "Schossen",
   "beschreibung": bb("30", "Halme strecken sich (BBCH 30), Knoten werden sichtbar (BBCH 31–33). Mit BBCH 37 erscheint das Fahnenblatt, bei BBCH 39 ist es voll entwickelt.", 19),
   "zeitraum": dwd("30", "Schossen", "31", "13.04.", "06.04.", "20.04."),
   "massnahmen": [m("30.n2", "2. N-Gabe", "Zu BBCH 30–32 etwa 35–40 % der geplanten N-Menge.", AT, ATF, region="SH"),
                  m("30.mehltau", "Mehltau kontrollieren", "In der Schossphase kann sich Mehltau beim Roggen gefährlich ausbreiten. Schwelle in Anlehnung an das Weizenmodell Bayern: 60 % Befallshäufigkeit auf den Indikationsblättern.", LK, "Steckbrief Mehltau"),
                  m("30.blatt", "Blattkrankheiten", "Rhynchosporium und Braunrost beobachten; Warndiensthinweise beachten.", LKS, "Abschnitt Pflanzenschutz", region="SH")]},
  {"code": "41–49", "name": "Ähren- und Rispenschwellen",
   "beschreibung": bb("40", "Blattscheide des Fahnenblattes verlängert sich und schwillt an (BBCH 41–45), öffnet sich (BBCH 47); bei BBCH 49 werden Grannenspitzen sichtbar.", 20),
   "zeitraum": K.keinz(DQ, KN, "40", "Für dieses Stadium gibt es keine eigene DWD-Phase."),
   "massnahmen": [m("40.n3", "3. N-Gabe", "Zu BBCH 39–47 etwa 20–25 % der geplanten N-Menge.", AT, ATF, region="SH")]},
  {"code": "51–59", "name": "Ährenschieben",
   "beschreibung": bb("50", "Ährenspitze tritt aus der Blattscheide (BBCH 51); bei BBCH 59 ist die Ähre vollständig sichtbar.", 20),
   "zeitraum": dwd("50", "Ährenschieben", "51", "12.05.", "07.05.", "17.05."),
   "massnahmen": [m("50.wasser", "Wasserversorgung", "Zwischen Schossen und Blüte ist der Wasserbedarf des Getreides am höchsten.", DWDH, DH5, region="DE"),
                  m("50.raine", "Mutterkorn vorbeugen", "Feldraine vor der Getreideblüte mähen, damit frühblühende Gräser nicht zur Infektionsquelle werden.", LK, "Steckbrief Mutterkorn"),
                  m("50.haehnchen", "Getreidehähnchen", "Schwelle beim Roggen: 0,5–1,5 Eier oder Larven je Fahnenblatt.", LS, "Steckbrief Getreidehähnchen")]},
  {"code": "61–69", "name": "Blüte",
   "beschreibung": bb("60", "Erste Staubgefäße sichtbar (BBCH 61), Mitte der Blüte (BBCH 65), Ende der Blüte (BBCH 69).", 21),
   "zeitraum": dwd("60", "Beginn der Blüte", "61", "27.05.", "22.05.", "02.06."),
   "massnahmen": [m("60.voll", "Vollblüte (DWD)", "Vollblüte (BBCH 65): Median 01.06., mittlere Hälfte der Meldungen 27.05.–08.06.", DQ, "Jahresmelder Winterroggen, Phase Vollblüte", region="DE"),
                  m("60.bestaeubung", "Bestäubung", "Roggen ist Fremdbefruchter. Nässe, Kälte und frühes Lager verzögern die Bestäubung; der Kornansatz wird dann geringer.", DWDH, DH5, region="DE"),
                  m("60.mutterkorn", "Mutterkorn-Risiko", "Infektion nur über offene Blüten. Regnerisches oder sehr heißes, trockenes Wetter zur Blüte und lange Blühdauer in lückigen Beständen erhöhen das Risiko.", LK, "Steckbrief Mutterkorn")]},
  {"code": "71–77", "name": "Fruchtentwicklung",
   "beschreibung": bb("70", "Körner wachsen von wässrigem Inhalt (BBCH 71) zur Milchreife; bei BBCH 75 haben alle Körner ihre endgültige Größe, Inhalt milchig.", 21),
   "zeitraum": K.keinz(DQ, KN, "70", "Beim Winterroggen meldet der DWD keine Milchreife."),
   "massnahmen": [m("70.thripse", "Thripse", "Schwelle: mehr als 30 Larven oder Thripse je Ähre zu Beginn der Kornentwicklung.", LS, "Steckbrief Blasenfüße – Thripse"),
                  m("70.thripse.sh", "Thripse in Schleswig-Holstein", "Die LKSH nennt Thripse als besonders bedeutenden Schädling im Winterroggen; die LfL Bayern stuft die Gruppe allgemein als wenig bedeutend ein.", LKS, "Abschnitt Pflanzenschutz", region="SH")]},
  {"code": "83–89", "name": "Reife",
   "beschreibung": bb("80", "Teigreife (BBCH 85): Fingernageleindruck geht zurück. Gelbreife (BBCH 87): Eindruck bleibt. Vollreife (BBCH 89): Korn hart.", 22),
   "zeitraum": dwd("80", "Gelbreife", "87", "09.07.", "01.07.", "16.07."),
   "massnahmen": [m("80.rand", "Ränder getrennt ernten", "Stärker mit Mutterkorn befallene Randstreifen getrennt ernten und aufbereiten.", LK, "Steckbrief Mutterkorn")]},
  {"code": "92–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Totreife (BBCH 92): Korn lässt sich mit dem Daumennagel nicht mehr eindrücken. BBCH 99 bezeichnet das Erntegut.", 22),
   "zeitraum": dwd("90", "Ernte", None, "28.07.", "20.07.", "07.08."),
   "massnahmen": [m("90.stoppel", "Nach der Ernte", "Ernterückstände und Ausfallgetreide sorgfältig einarbeiten; ausgefallene Mutterkörner tief einpflügen.", LK, "Steckbriefe Schneeschimmel, Roggenbraunrost und Mutterkorn")]},
]
bbch = {"einleitung": "Entwicklungsstadien nach BBCH-Skala mit beobachtetem Zeitraum (DWD) und den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen).",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
ks, eppo = K.ks, K.eppo
eintraege = [
  ks("braunrost", "Roggenbraunrost", "Krankheit", eppo("PUCCRE", "Puccinia recondita", "braunrost"), LK, "Steckbrief Roggenbraunrost",
     "Rostbraune, ovale Pusteln auf der Blattoberseite, nesterweise oder verstreut; später schwärzliche, von der Oberhaut bedeckte Lager auf der Blattunterseite. Stark befallene Blätter sterben vorzeitig ab.",
     "Wichtigste Krankheit im Roggenanbau, vor allem in warmen Lagen. Tritt meist erst im späteren Frühjahr und Sommer auf; günstig sind 15–20 °C mit nassen Blättern, etwa durch Tau. Übersommerung meist auf Ausfallroggen.",
     ["Ernterückstände und Ausfallgetreide sorgfältig beseitigen.", "Weniger anfällige Sorten bevorzugen.", "Winterroggen nicht zu früh säen.", "Stickstoff nach Bedarf düngen."]),
  ks("rhynchosporium", "Rhynchosporium-Blattflecken", "Krankheit", eppo("RHYNSE", "Rhynchosporium secalis", "rhynchosporium"), LK, "Steckbrief Rhynchosporium-Blattfleckenkrankheit",
     "Erst wässrig graugrüne, dann fahlgraue große Flecken auf Blattspreite und Blattgrund – anders als bei Gerste ohne dunkelbraunen Rand. Die Flecken wachsen zu unregelmäßigen abgestorbenen Flächen zusammen.",
     "Schon im Herbst, verstärkt im Frühjahr; begünstigt durch 10–20 °C und häufigen Regen. Schäden vor allem, wenn die oberen Blattetagen befallen sind.",
     ["Gerste und Roggen nicht in zu enger Fruchtfolge.", "Ernterückstände und Ausfallgetreide sorgfältig einarbeiten, Stoppelrotte fördern.", "Weniger anfällige Sorten wählen."]),
  ks("mehltau", "Echter Mehltau", "Krankheit", eppo("ERYSGS", "Blumeria graminis f. sp. secalis", "mehltau"), LK, "Steckbrief Mehltau",
     "Watteartige weiße Pusteln auf Blattspreiten und Blattscheiden, später schmutzig-bräunliche, abwischbare Beläge mit kleinen schwarzen Fruchtkörpern. Befallene Flächen vergilben.",
     "Gefährliche Ausbreitung vor allem in der Schossphase; danach gewisse Altersresistenz. Günstig sind 15–22 °C ohne heftige Niederschläge, mastige Bestände und windgeschützte, luftfeuchte Lagen.",
     ["Ernterückstände und Ausfallgetreide sorgfältig einarbeiten.", "Weniger anfällige Sorten wählen.", "Roggen nicht zu früh säen.", "Stickstoff bedarfsgerecht in mehreren Teilgaben düngen."]),
  ks("mutterkorn", "Mutterkorn", "Krankheit", eppo("CLAVPU", "Claviceps purpurea", "mutterkorn"), LK, "Steckbrief Mutterkorn",
     "Während der Blüte gelbliche Schleimtropfen an einzelnen Blüten (Honigtau); später statt Körnern dunkelviolette, hornartige Mutterkörner mit hartem, weißem Inneren. Die Alkaloide sind giftig für Mensch und Tier.",
     "Infektion nur über geöffnete Blüten, ausgehend von gekeimten Mutterkörnern am Boden. Risiko bei regnerischer oder sehr heißer, trockener Blühwitterung, langer Blühdauer in lückigen Beständen und am Feldrand.",
     ["Ausgefallene Mutterkörner tief einpflügen.", "Für eine frühe, einheitliche und kurze Blüte sorgen (Sorte, Saatstärke, Saattiefe, Düngung).",
      "Weniger anfällige Sorten mit guter Pollenschüttung wählen.", "Feldraine vor der Getreideblüte mähen, Ungräser bekämpfen.",
      "Mutterkornfreies Saatgut verwenden; stark befallene Randstreifen getrennt ernten.",
      fw("ks.mutterkorn.vorbeugung.6", "Hybridsorten mit Populationsanteil", T("Die 10-%-Beimischung einer Populationssorte bei einigen Hybridsorten verbessert die Befruchtung und senkt den Mutterkornbefall."),
         BSL, "Erläuterungen, Mutterkorn (S. 23)")]),
  ks("schneeschimmel", "Schneeschimmel", "Krankheit", eppo("MONGNI", "Microdochium nivale", "schneeschimmel"), LK, "Steckbrief Schneeschimmel",
     "Nach der Schneeschmelze liegen Pflanzen reihen- oder nesterweise am Boden, zuerst mit weißlich-rötlichem Pilzgeflecht überzogen, abgetrocknet schmutzig-weiß. Auch Keimlings-, Halmbasis-, Blatt- und Ährensymptome sind möglich.",
     "Herbst und Winter: begünstigt durch dichte, üppige Herbstentwicklung, Stress wie Sauerstoffmangel unter verharschtem Schnee oder Kahlfrost und lange Schneedecke auf ungefrorenem Boden. Blattbefall nach nasskaltem Mai/Juni.",
     ["Getreideernterückstände sorgfältig einarbeiten.", "Saatgut aus gesunden, nicht lagernden Beständen, scharf gereinigt, möglichst zertifiziert.", "Keine zu üppige Herbstentwicklung.", "Quecken und andere Ungräser bekämpfen."]),
  ks("halmbruch", "Halmbruchkrankheit", "Krankheit", eppo("PSDCHE", "Oculimacula yallundae", "halmbruch"), LK, "Steckbrief Halmbruchkrankheit",
     "Im zeitigen Frühjahr eng begrenzte Verbräunungen an den Blattscheiden über dem Boden. Zur Milchreife unscharf begrenzte Verbräunung und Vermorschung der Halmbasis; Weißährigkeit und Umknicken der Halme.",
     "Bei intensivem Roggenanbau und in feuchtkühlen Jahren; günstig sind lange Abschnitte mit 4–15 °C. Über 20 °C wird der Pilz gehemmt. Überdauert mehrere Jahre an Stoppelresten.",
     ["Stoppeln sorgfältig einarbeiten und die Rotte beschleunigen.", "Wintergetreide nicht zu früh, zu dicht und zu tief säen.", "Ungräser in allen Fruchtfolgegliedern bekämpfen."]),
  ks("brachfliege", "Brachfliege", "Schädling", eppo("HYLECO", "Delia coarctata", "brachfliege"), LS, "Steckbrief Brachfliege",
     "Von Februar bis April vergilben bei Winterweizen und Winterroggen reihenweise die Herztriebe. An der Triebbasis sitzen bis 8 mm große, weißliche, beinlose Larven mit schwarzen Mundhaken; eine Larve kann mehrere Triebe vernichten. Verwechslung mit Fritfliegen- oder Drahtwurmschaden möglich.",
     "Eiablage im Juli und August in lockere Böden, vor allem auf Brach- und Hackfruchtflächen; die Larven bohren sich im zeitigen Frühjahr ein. Viel Regen im Mai/Juni nach dem Fliegenschlupf und Trockenheit nach der Eiablage mindern den Befall.",
     ["Eier durch eine tiefe Pflugfurche vergraben.", "Schnelles Auflaufen und gute Bestockung fördern.", "Geschädigte Bestände im Frühjahr durch Walzen rückverfestigen."]),
  ks("haehnchen", "Getreidehähnchen", "Schädling", eppo("LEMAME", "Oulema melanopus (Rothalsiges Getreidehähnchen)", "haehnchen"), LS, "Steckbrief Getreidehähnchen",
     "Ab Anfang Mai Streifenfraß der 4–6 mm großen, blauen Käfer in den Blättern; danach großflächiger Fensterfraß der Larven, bei dem nur die untere Blatthaut stehen bleibt. Die gelblichen Larven sind meist von einer schleimigen Kothülle bedeckt.",
     "Zuflug der Käfer im Frühjahr ab etwa 12 °C; Eiablage auf die obersten Blätter, Larvenfraß zwei bis drei Wochen. Warmes, trockenes Wetter fördert die Vermehrung. Schwelle beim Roggen: 0,5–1,5 Eier oder Larven je Fahnenblatt. Am häufigsten sind Weizen und Hafer befallen.",
     [fw("ks.haehnchen.vorbeugung.1", "Vorbeugung", KA("Die Quelle nennt keine vorbeugenden ackerbaulichen Maßnahmen, nur Kontrolle und Schadschwelle."), LS, "Steckbrief Getreidehähnchen", region="BY")]),
  ks("thripse", "Thripse (Blasenfüße)", "Schädling",
     fw("ks.thripse.erreger", "Erreger", T("Verschiedene Arten der Gattungen Limothrips, Haplothrips, Stenothrips und weitere"), LS, "Steckbrief Blasenfüße – Thripse", region="BY"),
     LS, "Steckbrief Blasenfüße – Thripse",
     "Befall wird meist übersehen: Die 1–2 mm großen, schlanken, dunklen Tiere und ihre hellen bis roten Larven leben verborgen. Silbrig glänzende Saugflecken mit Kotpünktchen an Blättern, in der Fahnenblattscheide, an Spelzen und Kornanlagen; bei Ährenbefall schlecht ausgebildete Körner.",
     "Zuflug bei warmem (mindestens 21 °C), fast windstillem Wetter; warmes, trockenes Frühjahr und Frühsommer fördern die Vermehrung. Schwelle: mehr als 30 Larven oder Thripse je Ähre zu Beginn der Kornentwicklung. Die LfL schreibt der Gruppe allgemein geringe Bedeutung zu.",
     [fw("ks.thripse.vorbeugung.1", "Vorbeugung", KA("Die Quellen nennen keine vorbeugenden ackerbaulichen Maßnahmen, nur Kontrolle und Schadschwelle."), LS, "Steckbrief Blasenfüße – Thripse", region="BY")]),
  ks("fritfliege", "Fritfliege", "Schädling", eppo("OSCIFR", "Oscinella frit", "fritfliege"), LS, "Steckbrief Fritfliege",
     "Im Herbst und Frühjahr vergilben die Herztriebe, die Hüllblätter bleiben zunächst grün; schließlich sterben Trieb oder Pflanze ab. An der Triebbasis eine glasig-weiße, bis 5 mm große, beinlose Larve.",
     "Drei Generationen im Jahr; im Herbst Eiablage an die Blattscheiden bis zum 3-Blatt-Stadium. Frühe Herbstsaaten sind besonders gefährdet; Massenauftreten nach überwiegend trocken-warmer Witterung.",
     ["Wintergetreide nicht zu früh säen.", "Das Pflanzenwachstum fördern."]),
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Aktuelle Befallslage regional bei ISIP und dem Pflanzenschutzdienst prüfen.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Roggen wird überwiegend als Futter und zur Energiegewinnung genutzt. Für Brotroggen zählen Hektolitergewicht, Fallzahl und Amylogramm; bei jeder Verwendung ist der Mutterkornbesatz entscheidend.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt (beobachtet)",
        fw("ernte.zeitpunkt.de", "Beobachteter Erntetermin (DWD 2015–2024)",
           T("Median 28. Juli; die mittlere Hälfte der Meldungen lag zwischen 20. Juli und 7. August."), DQ, "Jahresmelder Winterroggen, Phase Ernte",
           hinweis="Beobachtete Termine, eigene Auswertung.")),
    ang("ernte.nutzung", "Verwendung",
        fw("ernte.nutzung.de", "Anteile", T("Über 80 % des Roggens werden als Futter und zur Energiegewinnung (auch als Ganzpflanzensilage) genutzt."),
           BSL, "Qualitätseigenschaften der Roggensorten (S. 92)")),
    ang("ernte.mutterkorn", "Mutterkorn im Erntegut (Höchstwerte)",
        fw("ernte.mutterkorn.de", "Grenzwerte im Handel (Bundessortenamt)",
           T("Lebensmittel: 0,02 Gewichtsprozent (entspricht 0,2 g/kg); Futtermittel: 0,1 Gewichtsprozent (1 g/kg)."),
           BSL, "Erläuterungen, Mutterkorn (S. 23)"),
        fw("ernte.mutterkorn.by", "Zulässige Höchstwerte (LfL Bayern)",
           T("Konsumgetreide: 0,5 g je kg; Futtergetreide: 1 g je kg."),
           LK, "Steckbrief Mutterkorn", region="BY",
           hinweis="Widerspricht beim Konsumgetreide der Angabe des Bundessortenamts (0,2 g/kg). Möglicherweise unterschiedlicher Rechtsstand; siehe OFFENE_FRAGEN.md.")),
    ang("ernte.hlg", "Hektolitergewicht",
        fw("ernte.hlg.de", "Spanne der Sorten", S(74, 80), BSL, "Qualitätseigenschaften der Roggensorten (S. 92)", einheit="kg/hl",
           hinweis="Mittel über Orte und Jahre. Nur in kritischen Jahren werden die Mindestwerte von Handel und Verarbeitung nicht erreicht.")),
    ang("ernte.backqualitaet", "Backqualität (Brotroggen)",
        fw("ernte.backqualitaet.fallzahl", "Fallzahl", T("Eine hohe Fallzahl zeigt eine geringe Alpha-Amylase-Aktivität an und umgekehrt; sie ist eine wichtige Schnellmethode in der Roggenverarbeitung."),
           BSL, "Qualitätseigenschaften der Roggensorten (S. 92)"),
        fw("ernte.backqualitaet.amylo", "Amylogramm: ungünstig hohe Werte", T("Viskosität über 800 Amylogrammeinheiten oder Verkleisterungstemperatur über 72 °C deuten auf enzymarmes Mehl hin; zu niedrige Werte auf schlechtes Backverhalten."),
           BSL, "Qualitätseigenschaften der Roggensorten (S. 93)"),
        fw("ernte.backqualitaet.protein", "Rohprotein", T("Für Futter ist ein hoher Proteingehalt günstig; bei Brotroggen kann er die Mehlausbeute senken."),
           BSL, "Qualitätseigenschaften der Roggensorten (S. 92)"),
        fw("ernte.backqualitaet.rp", "Rohprotein im Korn", Z(11), LFLB, "Tabelle 1a", einheit="% der Trockenmasse", region="BY")),
    ang("ernte.lagerung", "Lagerfeuchte",
        fw("ernte.lagerung.de", "Maximale Kornfeuchte für die Lagerung", KA("In den gelesenen Quellen keine Angabe für Roggen gefunden."),
           IPZ, "Seite Winterroggen", einheit="%", region="BY")),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['wro.standort.fruchtfolge.sh', 'wro.standort.fruchtfolge.by']
standort["folgefrucht"] = ['wg.standort.fruchtfolge.halmbruch', 'wro.standort.vorfruchtwert.duev']

kultur = {"id": "winterroggen", "name": "Winterroggen", "lateinisch": "Secale cereale", "reihenfolge": 4,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
