"""Erzeugt data/ackerbohne.json. Aufruf: python3 scripts/ackerbohne-erzeugen.py data/quellen.json data/ackerbohne.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steckbrief_hilfen import Kultur, T, Z, S, KA

K = Kultur(sys.argv[1], "ab", {
    "duev": "2024-12-11", "lfl-basisdaten": "2024-11", "lfl-leitfaden-duengung": "2022-08",
    "bsa-bsl-getreide-2026": "2026-07-21", "jki-bbch": "2018",
    "lksh-anbautelegramm-ab": "2018-01", "lksh-ackerbohnen-2018": "2018-01-27", "lfl-sortenempfehlung-ab": "2026-12-01"})
fw, ang = K.fw, K.ang
BSL = "bsa-bsl-getreide-2026"; BSLF = "Tabelle Ackerbohne, S. 268"
AT = "lksh-anbautelegramm-ab"; ATF = "Anbautelegramm"; AI = "lksh-ackerbohnen-2018"; LKS = "lksh-ackerbohnen"
NV = "lfl-nanoviren"; NVF = "Abschnitte Bedeutung und Schadbild"; SE = "lfl-sortenempfehlung-ab"
LFLB = "lfl-basisdaten"; LFLD = "lfl-leitfaden-duengung"
SH = "SH"

def ai(id, bez, text, fund, **kw):
    return fw(id, bez, T(text), AI, fund, region=SH, **kw)

# ---------------- 1 Standort und Fruchtfolge ----------------
standort = {
  "einleitung": "Die Ackerbohne ist eine Körnerleguminose, die sich über Knöllchenbakterien selbst mit Stickstoff versorgt. Sie braucht Wasser, vor allem zur Blüte, und lockert enge Getreide-Raps-Fruchtfolgen auf.",
  "angaben": [
    ang("standort.boden", "Boden und Wasser",
        fw("standort.boden.sh", "Bodenansprüche", T("Mittlere bis schwere Standorte mit ausreichender Wasserversorgung."), AT, ATF, region=SH),
        ai("standort.boden.sh.geest", "Leichte Böden", "Marsch- und Lehmböden erfüllen die Ansprüche gut. Leichtere Geestböden sind wegen der unsicheren Wasserversorgung im Sommer nicht zu empfehlen; dort eher Futtererbsen oder Blaue Lupinen.", "Abschnitt Ansprüche an den Standort")),
    ang("standort.ph", "pH-Wert",
        fw("standort.ph.sh", "Optimal für Knöllchenbakterien", S(6, 7), AT, ATF, einheit="pH", region=SH,
           hinweis="Knöllchen bilden sich auch bei niedrigerem pH-Wert ausreichend; eine Kalkung zur Ackerbohne kann sinnvoll sein.")),
    ang("standort.fruchtfolge", "Fruchtfolge",
        fw("standort.fruchtfolge.pause", "Anbaupause", T("Mindestens vier Jahre, je länger, desto besser (Bodenmüdigkeit)."), AT, ATF, region=SH),
        ai("standort.fruchtfolge.grund", "Grund der Anbaupause", "Bodenmüdigkeit, unter anderem durch bodenbürtige Fuß- und Wurzelkrankheiten wie Fusarium und Rhizoctonia.", "Abschnitt Aufnahme in die Fruchtfolge"),
        fw("standort.fruchtfolge.vorfrucht", "Ansprüche an die Vorfrucht", T("Keine besonderen Ansprüche an die Vorfrucht."), AT, ATF, region=SH),
        fw("standort.fruchtfolge.raps", "Alternative zu Raps", T("Fruchtfolgealternative für Winterraps auf Flächen mit starker Kohlhernie; lockert enge Getreide-Raps-Folgen auf."), AT, ATF, region=SH),
        ai("standort.fruchtfolge.beispiel", "Beispielfruchtfolge", "Statt Raps – Weizen – Gerste etwa Raps – Weizen – Ackerbohne – Weizen – Gerste; Raps und Ackerbohne stehen dann nur alle fünf Jahre auf der Fläche.", "Abschnitt Aufnahme in die Fruchtfolge")),
    ang("standort.vorfruchtwert", "Ackerbohne als Vorfrucht",
        fw("standort.vorfruchtwert.sh", "Vorfruchtwirkung", T("Sehr gute Vorfruchtwirkung für Getreide, vor allem Winterweizen – vergleichbar mit Winterraps und besser."), AT, ATF, region=SH),
        fw("standort.vorfruchtwert.duev", "N-Abschlag bei der Folgekultur nach Körnerleguminosen", Z(10), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha",
           hinweis="Mindestabschlag bei der Düngebedarfsermittlung der Folgekultur."),
        ai("standort.vorfruchtwert.raps", "Raps als Folgekultur", "Winterraps könnte den hinterlassenen Stickstoff vor Winter am besten nutzen; das gelingt in Schleswig-Holstein aber selten, weil die Bohnen oft erst nach dem spätesten Rapssaattermin gedroschen werden.", "Abschnitt Aufnahme in die Fruchtfolge")),
  ],
}

# ---------------- 2 Bodenbearbeitung ----------------
boden = {
  "einleitung": "Die Ackerbohne kommt mit Pflug und Mulchsaat zurecht. Wichtig ist ein gut abgetrocknetes Saatbett ohne Verdichtungen und Schmierschichten.",
  "angaben": [
    ang("boden.verfahren", "Bestellverfahren",
        ai("boden.verfahren.sh", "Pflug oder Mulchsaat", "Pflugfurche oder Lockerung mit dem Grubber als Mulchsaat sind betriebsindividuell zu wählen; die Ackerbohne kommt mit beiden zurecht. Für Neueinsteiger eher die Bestellung nach Pflugfurche.", "Abschnitt Bodenbearbeitung, Bestellung und Saatzeit"),
        ai("boden.verfahren.saatbett", "Saatbett vor Saatzeit", "Ein guter Bodenzustand zur Saat geht vor einem frühen Termin; Verdichtungen und Schmierschichten durch zu nasse Bedingungen vermeiden.", "Abschnitt Bodenbearbeitung, Bestellung und Saatzeit")),
    ang("boden.technik", "Sätechnik",
        fw("boden.technik.sh", "Geeignete Technik", T("Drillmaschine mit Rollscharen (Ablagetiefe beachten), Einzelkornsätechnik oder Direktsämaschine."), AT, ATF, region=SH),
        fw("boden.technik.reihe", "Reihenabstand", T("Einfacher oder doppelter Getreideabstand, je nach Drilltechnik."), AT, ATF, region=SH)),
    ang("boden.ungras", "Unkraut und Ungras",
        ai("boden.ungras.sh", "Spät schließende Bestände", "Weil sich die Bestände spät schließen, hat die Unkrautbekämpfung große Bedeutung. Auf stark mit Ackerfuchsschwanz belasteten Flächen ist die Ackerbohne nicht ohne Weiteres die beste Sommerung.", "Abschnitt Unkraut- und Ungrasbekämpfung"),
        fw("boden.ungras.mechanisch", "Mechanische Bekämpfung", T("Unter trockenen Bedingungen auf leichten bis mittleren Böden möglich."), LKS, "Abschnitt Pflanzenschutz", region=SH)),
  ],
}

# ---------------- 3 Sortenwahl und Aussaat ----------------
def sorte(name, kid, noten):
    return {"name": name, "merkmale": [fw(f"bsp.{kid}.{key}", bez, Z(note), BSL, BSLF, einheit="Note 1–9") for key, bez, note in noten if note is not None]}
N = lambda reife, lager, asc, botr, rost, tkm, ke, rpe, rp: [
    ("reife", "Reife (früh bis spät)", reife), ("lager", "Neigung zu Lager", lager),
    ("ascochyta", "Anfälligkeit für Ascochyta", asc), ("botrytis", "Anfälligkeit für Botrytis", botr), ("rost", "Anfälligkeit für Rost", rost),
    ("tkm", "Tausendkornmasse", tkm), ("ertrag", "Kornertrag", ke), ("rpertrag", "Rohproteinertrag", rpe), ("rp", "Rohproteingehalt", rp)]

aussaat = {
  "einleitung": "Ackerbohnen werden früh, tief und mit wenigen, großen Körnern gesät. Die tiefe Ablage sichert Wasser für Keimung und Blüte und schützt vor Vogelfraß.",
  "angaben": [
    ang("aussaat.saatzeit", "Saatzeit",
        fw("aussaat.saatzeit.sh", "Saatzeit", T("So früh wie möglich; die Ackerbohne verträgt Frost bis etwa −5 °C."), AT, ATF, region=SH),
        ai("aussaat.saatzeit.sh.feb", "Frühester Termin", "Wegen der Frosttoleranz ist die Saat ab Ende Februar möglich. Langjährig zeigt sich aber kein direkter Zusammenhang zwischen früher Saat und Ertrag; die Witterung im Sommer wiegt schwerer.", "Abschnitt Bodenbearbeitung, Bestellung und Saatzeit"),
        fw("aussaat.saatzeit.dwd", "Beobachtete Bestellung (DWD)", KA("Der DWD beobachtet die Ackerbohne nicht."), "dwd-phaenologie", "Jahresmelder Kulturpflanzen")),
    ang("aussaat.saatstaerke", "Saatstärke",
        fw("aussaat.saatstaerke.sh", "Empfohlene Saatstärke", S(45, 50), AT, ATF, einheit="keimfähige Körner/m²", region=SH,
           hinweis="In Versuchen der Kammer brachten 45 Körner/m² die höchste um die Saatgutkosten bereinigte Marktleistung.")),
    ang("aussaat.saattiefe", "Saattiefe",
        fw("aussaat.saattiefe.sh", "Ablagetiefe", S(6, 10), AT, ATF, einheit="cm", region=SH,
           hinweis="Sichert den Wasseranschluss für Keimung und Blüte und schützt vor Tauben und Krähen. Auf schweren Marschböden mit üblicher Drilltechnik oft schwer erreichbar.")),
    ang("aussaat.saatgut", "Saatgut",
        fw("aussaat.saatgut.impfung", "Impfung mit Knöllchenbakterien", T("In Schleswig-Holstein nach bisherigen Erfahrungen nicht nötig, auch nach sehr langen Anbaupausen."), LKS, "Abschnitt Düngung", region=SH),
        fw("aussaat.saatgut.beize", "Beizung", T("Das Saatgut kann gegen Auflaufkrankheiten gebeizt werden."), LKS, "Abschnitt Pflanzenschutz", region=SH)),
  ],
  "sortenkriterien": [
    ang("sorte.kriterien", "Wichtige Merkmale",
        fw("sorte.kriterien.sh", "Ertrag, Standfestigkeit, Abreife", T("Neben dem Ertrag zählen Standfestigkeit und Abreife; für die eigene Verfütterung auch Tannin- und Proteingehalt."), LKS, "Abschnitt Sortenwahl", region=SH)),
    ang("sorte.tannin", "Tannin und Vicin",
        fw("sorte.tannin.sh", "Tanninhaltig oder tanninfrei", T("Tanninhaltige Sorten eignen sich besser für Wiederkäuer, tanninfreie besser für Schweine."), LKS, "Abschnitt Sortenwahl", region=SH),
        ai("sorte.tannin.feldaufgang", "Nachteil tanninfreier Sorten", "Tanninfreie Sorten sind empfindlicher, was sich vor allem in schlechterem Feldaufgang zeigt.", "Abschnitt Die Spitze der Sortenempfehlungen"),
        ai("sorte.vicin", "Vicin- und convicinarme Sorten", "Besonders für die Fütterung von Legehennen geeignet.", "Abschnitt Die Spitze der Sortenempfehlungen"),
        fw("sorte.tannin.bsl", "Tanningehalt in der Sortenliste", T("Fast alle gelisteten Sorten enthalten Tannin; die Sortenliste kennzeichnet vicinarme Sorten eigens."), BSL, BSLF)),
    ang("sorte.empfehlung", "Sortenempfehlung Bayern",
        fw("sorte.empfehlung.by", "Standardsorten für 2027", T("Birgit, Allison und in einem Teil der Gebiete Stella; Hammer im Einlauf, Allison im Auslauf."), SE, "Tabelle Sortenempfehlung", region="BY",
           hinweis="Empfehlung der LfL nach Dienstgebieten; hier nur als Hinweis, die App gibt selbst keine Sortenempfehlung.")),
  ],
  "beispielsortenHinweis": "Beispiele aus der Beschreibenden Sortenliste 2026 (Frühjahrsaussaat) – keine Sortenempfehlung. Noten 1–9: bei Lager und Krankheitsanfälligkeit sind niedrige Noten günstig, bei Ertrag, Rohproteinertrag und -gehalt hohe. Merkmale ohne Einstufung in der Sortenliste sind weggelassen.",
  "beispielsorten": [
    sorte("Birgit", "birgit", N(5, 4, None, None, 5, 6, 7, 8, 5)),
    sorte("Allison (vicinarm)", "allison", N(5, 3, 5, 4, 4, 6, 6, 7, 4)),
    sorte("Hammer (vicinarm)", "hammer", N(5, 3, 5, 4, 4, 6, 8, 8, 4)),
    sorte("Stella (in einem anderen EU-Land eingetragen)", "stella", N(5, 3, None, 4, 5, 6, 7, 8, 5)),
  ],
}

# ---------------- 4 Nährstoffe ----------------
naehr = {
  "einleitung": "Ackerbohnen versorgen sich über Knöllchenbakterien selbst mit Stickstoff. Nach Düngeverordnung haben sie keinen Stickstoffdüngebedarf; Grundnährstoffe werden nach Abfuhr gedüngt.",
  "nBedarf": {
    "ausgangswert": ang("n.bedarf", "N-Bedarfswert",
        fw("n.bedarf.by", "Körnerleguminosen in Reinkultur", Z(0), LFLD, "Abschnitt Stickstoffbedarfswerte (S. 58)", einheit="kg N/ha", region="BY",
           hinweis="Ausgangswert, keine Düngeempfehlung. Der Bedarf wird über N-Fixierung und Bodenvorrat gedeckt; wegen des fehlenden Düngebedarfs ist nach DüV keine organische oder mineralische N-Düngung zulässig."),
        fw("n.bedarf.tab", "Eintrag in den LfL-Basisdaten bei 35 dt/ha", T("0 – (60) kg N/ha"), LFLB, "Tabelle 9a", region="BY",
           hinweis="Die Bedeutung des Klammerwerts (60) wird in der Tabelle nicht erläutert; siehe OFFENE_FRAGEN.md."),
        fw("n.bedarf.duev", "Düngeverordnung, Anlage 4 Tabelle 2", KA("Ackerbohnen sind in der Tabelle der N-Bedarfswerte nicht aufgeführt."), "duev", "Anlage 4, Tabelle 2")),
    "hinweis": "Ausgangswert, keine Düngeempfehlung. Bei einem Bedarfswert von null entfallen die üblichen Zu- und Abschläge; wichtig ist die N-Nachwirkung für die Folgekultur.",
    "zuUndAbschlaege": [
        ang("n.ertrag", "Abweichendes Ertragsniveau",
            fw("n.ertrag.by", "Zu- und Abschlag je 10 dt/ha", Z(0), LFLB, "Tabelle 9a", einheit="kg N/ha", region="BY")),
        ang("n.folge", "Nachwirkung für die Folgekultur",
            fw("n.folge.by", "Abschlag bei der Folgekultur", Z(10), LFLB, "Tabelle 9a", einheit="kg N/ha", region="BY"),
            fw("n.folge.duev", "Mindestabschlag nach Körnerleguminosen", Z(10), "duev", "Anlage 4, Tabelle 7", einheit="kg N/ha")),
        ang("n.sh", "Praxis in Schleswig-Holstein",
            ai("n.sh.keine", "Keine N-Düngung", "Mineralische oder organische N-Düngung ist nicht nötig, weil die Knöllchen bei mehr N-Angebot weniger fixieren; auch eine N-Startgabe lohnt sich laut Versuchen nicht. Organische Dünger mit später N-Nachlieferung sind für die Knöllchenbildung eher ungünstig.", "Abschnitt Nährstoffversorgung und Übersicht 1")),
    ],
  },
  "angaben": [
    ang("naehr.n", "Stickstoff im Erntegut",
        fw("naehr.n.korn", "Korn", Z(4.10), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY", hinweis="Korn mit 86 % Trockenmasse, 29,8 % Rohprotein."),
        fw("naehr.n.stroh", "Stroh", Z(1.50), LFLB, "Tabelle 1a", einheit="kg N/dt FM", region="BY"),
        fw("naehr.n.fix", "N-Fixierung", Z(5.00), LFLB, "Tabelle 1a", einheit="kg N/dt FM Korn", region="BY")),
    ang("naehr.p", "Phosphat (P₂O₅)",
        fw("naehr.p.korn", "Korn", Z(1.20), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.stroh", "Stroh", Z(0.30), LFLB, "Tabelle 1a", einheit="kg P₂O₅/dt FM", region="BY"),
        fw("naehr.p.sh", "Bedarf bei mittlerer Versorgung und 45 dt/ha", Z(45), AT, ATF, einheit="kg P₂O₅/ha", region=SH,
           hinweis="Bei mittlerer bis guter Versorgung reicht in der Regel eine Fruchtfolgedüngung in Höhe der Abfuhr; bei geringer Versorgung kann leicht verfügbares P sinnvoll sein, weil es die N-Fixierung beeinflusst.")),
    ang("naehr.k", "Kalium (K₂O)",
        fw("naehr.k.korn", "Korn", Z(1.40), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.stroh", "Stroh", Z(2.60), LFLB, "Tabelle 1a", einheit="kg K₂O/dt FM", region="BY"),
        fw("naehr.k.sh", "Bedarf bei mittlerer Versorgung und 45 dt/ha", Z(120), AT, ATF, einheit="kg K₂O/ha", region=SH)),
    ang("naehr.mg", "Magnesium (MgO)",
        fw("naehr.mg.korn", "Korn", Z(0.20), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.stroh", "Stroh", Z(0.30), LFLB, "Tabelle 1a", einheit="kg MgO/dt FM", region="BY"),
        fw("naehr.mg.sh", "Bedarf bei mittlerer Versorgung und 45 dt/ha", Z(30), AT, ATF, einheit="kg MgO/ha", region=SH)),
    ang("naehr.s", "Schwefel (S)",
        fw("naehr.s.leicht", "Düngebedarf, leichte Böden", S(20, 40), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY",
           hinweis="Leguminosen stehen mit Wintergerste in der Spalte zwischen mittlerem und hohem Bedarf; zu Leguminosen ist in der Regel eine Schwefeldüngung zu empfehlen."),
        fw("naehr.s.mittel", "Düngebedarf, mittlere Böden", S(10, 30), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.schwer", "Düngebedarf, schwere Böden", S(5, 20), LFLD, "Tabelle 16 (S. 34)", einheit="kg S/ha", region="BY"),
        fw("naehr.s.sh", "Bedarf bei mittlerer Versorgung und 45 dt/ha", Z(20), AT, ATF, einheit="kg S/ha", region=SH)),
    ang("naehr.spuren", "Spurennährstoffe",
        ai("naehr.spuren.sh", "Bedarf", "Mittlerer Bedarf an Bor, Kupfer, Zink und Molybdän.", "Übersicht 1")),
  ],
}

# ---------------- 5 BBCH ----------------
BB = "jki-bbch"
def bb(id, text, seite):
    return fw(f"bbch.{id}.beschreibung", "Merkmale des Stadiums", T(text), BB, f"Faba-Bohne, S. {seite}")
def m(id, bez, text, quelle, fund, region=SH):
    return fw(f"bbch.{id}", bez, T(text), quelle, fund, region=region)
def kz(id):
    return fw(f"bbch.{id}.zeitraum", "Beobachteter Zeitraum", KA("Der DWD beobachtet die Ackerbohne nicht; eine andere Quelle für Zeiträume wurde nicht gefunden."),
              "dwd-phaenologie", "Jahresmelder Kulturpflanzen")

stadien = [
  {"code": "00–09", "name": "Keimung",
   "beschreibung": bb("00", "Vom trockenen Samen über die Quellung und den Austritt der Keimwurzel bis zum Auflaufen (BBCH 09): der Spross durchbricht die Bodenoberfläche.", 37),
   "zeitraum": fw("bbch.00.zeitraum", "Saatzeitraum", T("Saat ab Ende Februar möglich, so früh wie es der Boden erlaubt."), AI, "Abschnitt Bodenbearbeitung, Bestellung und Saatzeit", region=SH,
                  hinweis="Kein beobachteter Zeitraum; der DWD beobachtet die Ackerbohne nicht."),
   "massnahmen": [m("00.saat", "Aussaat", "45–50 keimfähige Körner/m² in 6–10 cm Tiefe.", AT, ATF)]},
  {"code": "10–19", "name": "Blattentwicklung",
   "beschreibung": bb("10", "Zwei schuppenförmige Niederblätter sichtbar (BBCH 10); danach je ein entfaltetes Laubblatt pro Stufe bis 9 und mehr Laubblätter (BBCH 19).", 37),
   "zeitraum": kz("10"),
   "massnahmen": [m("10.blattrand", "Blattrandkäfer", "In der Auflaufphase auf bogenförmige Fraßstellen an den Blatträndern achten.", AT, ATF),
                  m("10.laeuse", "Grüne Blattläuse", "Nach dem Auflaufen bei wärmerer Witterung regelmäßig auf grüne Blattläuse achten; sie übertragen Nanoviren.", AI, "Abschnitt Eine Vielzahl an Insekten")]},
  {"code": "20–29", "name": "Seitensprosse",
   "beschreibung": bb("20", "Von keinem Seitenspross (BBCH 20) bis zu 9 oder mehr sichtbaren Seitensprossen (BBCH 29).", 38),
   "zeitraum": kz("20"),
   "massnahmen": []},
  {"code": "30–39", "name": "Längenwachstum",
   "beschreibung": bb("30", "Beginn des Längenwachstums (BBCH 30); je sichtbar gestrecktem Internodium eine Stufe bis 9 und mehr (BBCH 39).", 38),
   "zeitraum": kz("30"),
   "massnahmen": [m("30.bohnenlaus", "Schwarze Bohnenlaus", "Bei warmem, trockenem Wetter kann sie sich innerhalb weniger Tage explosionsartig ausbreiten; Bestände kontrollieren.", AI, "Abschnitt Eine Vielzahl an Insekten")]},
  {"code": "50–59", "name": "Blütenanlagen",
   "beschreibung": bb("50", "Blütenknospen vorhanden, noch von Blättern umhüllt (BBCH 50), erste Knospen sichtbar (BBCH 51), bis erste Blütenblätter sichtbar sind (BBCH 59).", 39),
   "zeitraum": kz("50"),
   "massnahmen": []},
  {"code": "60–69", "name": "Blüte",
   "beschreibung": bb("60", "Erste Blüten offen (BBCH 60), Vollblüte mit etwa fünf blühenden Blütentrauben je Pflanze (BBCH 65), Ende der Blüte (BBCH 69).", 39),
   "zeitraum": kz("60"),
   "massnahmen": [m("60.krankheiten", "Pilzkrankheiten beobachten", "Krankheiten treten oft erst ab Blühbeginn auf; bis zur Druschreife sind die Bedingungen für Pilze oft am besten. Auf erste kleine braune Flecken der Schokoladenfleckenkrankheit achten.", AI, "Abschnitt Auftreten von Krankheiten"),
                  m("60.wasser", "Wasserversorgung", "Hohe Erträge setzen eine gute Wasserversorgung während der Blüte voraus.", AI, "Abschnitt Ergebnisse der Landessortenversuche")]},
  {"code": "70–79", "name": "Fruchtentwicklung",
   "beschreibung": bb("70", "Erste Hülsen haben ihre sortentypische Größe erreicht (BBCH 70); bei BBCH 79 fast alle Hülsen (Grünreife).", 40),
   "zeitraum": kz("70"),
   "massnahmen": [m("70.bohnenkaefer", "Ackerbohnenkäfer", "Die Larven entwickeln sich in den Samen und mindern Tausendkornmasse und Keimfähigkeit; das Risiko steigt mit dem Ackerbohnenanteil in der Fruchtfolge.", AI, "Abschnitt Eine Vielzahl an Insekten")]},
  {"code": "80–89", "name": "Reife",
   "beschreibung": bb("80", "Beginn der Reife mit grünen Samen (BBCH 80); je 10 % mehr reife, dunkle Hülsen eine Stufe bis zur Vollreife (BBCH 89): alle Hülsen dunkel, Samen trocken und hart.", 40),
   "zeitraum": kz("80"),
   "massnahmen": []},
  {"code": "93–99", "name": "Absterben und Ernte",
   "beschreibung": bb("90", "Stängel werden dunkel (BBCH 93), die Hälfte der Stängel ist dunkel oder schwarz (BBCH 95), Pflanze abgestorben (BBCH 97); BBCH 99 bezeichnet das Erntegut.", 41),
   "zeitraum": fw("bbch.90.zeitraum", "Erntezeitraum", T("In der Regel August bis Anfang September."), AT, "Hinweise zum Anbau", region=SH),
   "massnahmen": [m("90.drusch", "Mähdrusch", "Weiter Korbabstand, Trommeldrehzahl 700–900 U/min und je nach Fabrikat so gering wie möglich, hohe Fahrgeschwindigkeit, Rapsschneidwerk ohne Seitenmesser.", AT, ATF)]},
]
bbch = {"einleitung": "Entwicklungsstadien der Fababohne nach BBCH mit den Maßnahmen, die in diesem Stadium anstehen (ohne Pflanzenschutzmittel und Aufwandmengen). Der DWD beobachtet die Ackerbohne nicht; Saat- und Erntezeitraum stammen aus der Anbauberatung.",
        "stadien": stadien}

# ---------------- 6 Krankheiten und Schädlinge ----------------
eppo = K.eppo
def eintrag(id, name, art, erreger, erkennung, zeitraum, vorbeugung):
    return {"id": id, "name": name, "art": art, "erreger": erreger, "erkennung": erkennung, "zeitraum": zeitraum, "vorbeugung": vorbeugung}
def e(id, text, quelle=AI, fund="Abschnitt Auftreten von Krankheiten", region=SH):
    return fw(f"ks.{id}.erkennung", "Erkennungsmerkmale", T(text) if text else KA("In den erreichbaren Quellen keine Beschreibung des Schadbilds gefunden."), quelle, fund, region=region)
def z(id, text, quelle=AI, fund="Abschnitt Auftreten von Krankheiten", region=SH):
    return fw(f"ks.{id}.zeitraum", "Zeitraum und Befallsbedingungen", T(text) if text else KA("In den erreichbaren Quellen keine Angabe gefunden."), quelle, fund, region=region)
def v(id, i, text, quelle=AI, fund="Abschnitt Auftreten von Krankheiten", region=SH):
    return fw(f"ks.{id}.vorbeugung.{i}", "Vorbeugung", T(text) if text else KA("Die Quelle nennt keine vorbeugenden ackerbaulichen Maßnahmen."), quelle, fund, region=region)
KRANK = "Abschnitt Auftreten von Krankheiten"; INS = "Abschnitt Eine Vielzahl an Insekten"
eintraege = [
  eintrag("schokolade", "Schokoladenfleckenkrankheit", "Krankheit", eppo("BOTRFA", "Botrytis fabae", "schokolade"),
          e("schokolade", "Erste Symptome sind kleine braune Flecken; bei starkem Befall bis zum völligen Blattverlust."),
          z("schokolade", "Ab Blühbeginn bis zur Druschreife; bei günstiger Witterung rascher Verlauf, wie im Jahr 2017 in Schleswig-Holstein."),
          [fw("ks.schokolade.vorbeugung.1", "Weniger anfällige Sorten", T("Die Sortenliste stuft die Anfälligkeit für Botrytis ein (Noten 1–9)."), BSL, BSLF)]),
  eintrag("rost", "Ackerbohnenrost", "Krankheit", eppo("UROMVF", "Uromyces viciae-fabae", "rost"),
          e("rost", None, LKS, "Abschnitt Pflanzenschutz"),
          z("rost", "Krankheiten treten in der Ackerbohne oft erst spät ab Blühbeginn auf.", AI, KRANK),
          [fw("ks.rost.vorbeugung.1", "Weniger anfällige Sorten", T("Die Sortenliste stuft die Anfälligkeit für Rost ein (Noten 1–9)."), BSL, BSLF)]),
  eintrag("brennflecken", "Brennfleckenkrankheit", "Krankheit", eppo("ASCOFA", "Ascochyta fabae", "brennflecken"),
          e("brennflecken", None, LKS, "Abschnitt Pflanzenschutz"),
          z("brennflecken", "Krankheiten treten in der Ackerbohne oft erst spät ab Blühbeginn auf.", AI, KRANK),
          [fw("ks.brennflecken.vorbeugung.1", "Weniger anfällige Sorten", T("Die Sortenliste stuft die Anfälligkeit für Ascochyta ein (Noten 1–9)."), BSL, BSLF)]),
  eintrag("mehltau", "Echter Mehltau", "Krankheit",
          fw("ks.mehltau.erreger", "Erreger", KA("Die Quelle nennt nur den Krankheitsnamen, keinen Erreger."), AI, "Übersicht 5", region=SH),
          e("mehltau", None, AI, "Übersicht 5"),
          z("mehltau", "Krankheiten treten in der Ackerbohne oft erst spät ab Blühbeginn auf.", AI, KRANK),
          [v("mehltau", 1, None, AI, "Übersicht 5")]),
  eintrag("fuss", "Fuß- und Wurzelkrankheiten", "Krankheit",
          fw("ks.fuss.erreger", "Erreger", T("Bodenbürtige Pilze, unter anderem Fusarium und Rhizoctonia"), AI, "Abschnitt Aufnahme in die Fruchtfolge", region=SH),
          e("fuss", None, AI, "Abschnitt Aufnahme in die Fruchtfolge"),
          z("fuss", "Reichern sich bei zu häufigem Anbau im Boden an und verursachen Bodenmüdigkeit.", AI, "Abschnitt Aufnahme in die Fruchtfolge"),
          [v("fuss", 1, "Anbaupause von mindestens vier Jahren, je länger, desto besser.", AI, "Abschnitt Aufnahme in die Fruchtfolge"),
           fw("ks.fuss.vorbeugung.2", "Vorbeugung", T("Saatgutbeizung gegen Auflaufkrankheiten ist möglich."), LKS, "Abschnitt Pflanzenschutz", region=SH)]),
  eintrag("nanovirus", "Nanoviren (Grüne Erbsenblattlaus)", "Schädling",
          eppo("PNYDV0", "Nanovirus necropisi (Pea necrotic yellow dwarf virus), übertragen vor allem von der Grünen Erbsenblattlaus", "nanovirus"),
          e("nanovirus", "Zunächst nesterweise starkes Vergilben und Verzwergen; Pflanzenteile und schließlich ganze Pflanzen sterben ab. Bis zum Totalausfall möglich.", NV, NVF, region="BY"),
          z("nanovirus", "Die Laus ist schwer zu erkennen und kann das Virus immer wieder abgeben. Nach dem Auflaufen bei wärmerer Witterung besonders aufmerksam sein. 2016 fielen in Schleswig-Holstein gelbe, zurückgebliebene Pflanzen auf.", AI, INS),
          [v("nanovirus", 1, None, NV, NVF, region="BY")]),
  eintrag("pemv", "Scharfes Adernmosaik-Virus", "Schädling",
          fw("ks.pemv.erreger", "Erreger", T("Pea enation mosaic virus (Erbsen-Enationenmosaik-Virus), von Blattläusen übertragen"), NV, NVF, region="BY"),
          e("pemv", None, NV, NVF, region="BY"),
          z("pemv", "Beim starken Virusbefall 2016 war der Großteil der infizierten Leguminosen mit diesem Virus befallen; es verursacht Ertragseinbußen, aber keine Totalverluste.", NV, NVF, region="BY"),
          [v("pemv", 1, None, NV, NVF, region="BY")]),
  eintrag("bohnenlaus", "Schwarze Bohnenlaus", "Schädling", eppo("APHIFA", "Aphis fabae", "bohnenlaus"),
          e("bohnenlaus", "Saugschäden mit Wuchsdepressionen bis zum Absterben von Blättern; stark befallene Triebe, taube Blüten und verkümmerte Hülsen führen zu hohen Ertragsverlusten.", AI, INS),
          z("bohnenlaus", "Bei warmem, trockenem Wetter explosionsartige Ausbreitung innerhalb weniger Tage.", AI, INS),
          [v("bohnenlaus", 1, "Auf Nützlinge im Bestand achten; sie helfen, Blattläuse einzudämmen.", AI, INS)]),
  eintrag("blattrand", "Blattrandkäfer", "Schädling", eppo("SITNLI", "Sitona lineatus", "blattrand"),
          e("blattrand", "Bogenförmige Fraßstellen an den Blatträndern, die nur in einzelnen Fällen ertragswirksam werden. Die Larven fressen unterirdisch an den Wurzelknöllchen.", AI, INS),
          z("blattrand", "In der Auflaufphase beachten.", AT, ATF),
          [v("blattrand", 1, None, AI, INS)]),
  eintrag("bohnenkaefer", "Ackerbohnenkäfer", "Schädling", eppo("BRCHRU", "Bruchus rufimanus", "bohnenkaefer"),
          e("bohnenkaefer", "Die Larven entwickeln sich in den Samen; Tausendkornmasse und Keimfähigkeit sinken.", AI, INS),
          z("bohnenkaefer", "Tritt vor allem bei hohem Ackerbohnenanteil in der Fruchtfolge auf.", AI, INS),
          [v("bohnenkaefer", 1, "Den Ackerbohnenanteil in der Fruchtfolge begrenzen.", AI, INS)]),
]
krank = {"einleitung": "Erkennung, typischer Zeitraum und vorbeugende Maßnahmen. Zu mehreren Pilzkrankheiten der Ackerbohne fehlt in den erreichbaren Quellen eine Schadbildbeschreibung; siehe OFFENE_FRAGEN.md.",
         "eintraege": eintraege}

# ---------------- 7 Ernte und Qualität ----------------
ernte = {
  "einleitung": "Ackerbohnen werden meist nach dem Weizen gedroschen. Für die Verwertung zählen Rohprotein, Tannin- und Vicingehalt.",
  "angaben": [
    ang("ernte.zeitpunkt", "Erntezeitpunkt",
        fw("ernte.zeitpunkt.sh", "Übliche Erntezeit", T("In der Regel August bis Anfang September; die Druschreife folgt meist erst nach der Weizenernte."), AT, "Hinweise zum Anbau", region=SH),
        fw("ernte.zeitpunkt.dwd", "Beobachteter Erntetermin (DWD)", KA("Der DWD beobachtet die Ackerbohne nicht."), "dwd-phaenologie", "Jahresmelder Kulturpflanzen")),
    ang("ernte.drusch", "Mähdrusch",
        fw("ernte.drusch.sh", "Einstellung", T("Weiter Korbabstand, Trommel 700–900 U/min, hohe Fahrgeschwindigkeit, Rapsschneidwerk ohne Seitenmesser."), AT, ATF, region=SH),
        fw("ernte.drusch.stand", "Standfestigkeit", T("Gute Mähdruschfähigkeit durch sehr gute Standfestigkeit."), AT, "Hinweise zum Anbau", region=SH)),
    ang("ernte.protein", "Rohprotein",
        fw("ernte.protein.by", "Rohprotein im Korn", Z(29.8), LFLB, "Tabelle 1a", einheit="% der Trockenmasse", region="BY", hinweis="Durchschnittswert für die Nährstoffbilanz."),
        ai("ernte.protein.sh", "Rohprotein empfohlener Sorten (LSV 2015–2017)", "Je nach Sorte etwa 26,6–28,0 % bei 86 % Trockenmasse.", "Übersicht 3",
           hinweis="Ältere Versuchsergebnisse; die Sorten sind teils nicht mehr im Handel.")),
    ang("ernte.verwertung", "Verwertung",
        fw("ernte.verwertung.sh", "Absatz", T("Gesicherte Nachfrage im Mischfutter und steigende Bedeutung als Eiweißträger; Preisvorteil bei Verwertung im eigenen Betrieb."), AT, "Hinweise zum Anbau", region=SH)),
    ang("ernte.merkmale", "Qualitätsmerkmale der Sortenliste",
        fw("ernte.merkmale.de", "Beschriebene Merkmale", T("Die Sortenliste beschreibt Tanningehalt, Tausendkornmasse, Rohproteinertrag und Rohproteingehalt und kennzeichnet vicinarme Sorten."), BSL, BSLF)),
    ang("ernte.lagerung", "Lagerfeuchte",
        fw("ernte.lagerung.de", "Maximale Kornfeuchte für die Lagerung", KA("In den gelesenen Quellen keine Angabe für Ackerbohnen gefunden."), AT, ATF, einheit="%", region=SH)),
  ],
}

# Vor- und Folgefrucht: Verweise auf Fachwert-IDs (auch aus anderen Kulturen), angezeigt in Übersicht und Abschnitt 1.
standort["vorfrucht"] = ['ab.standort.fruchtfolge.vorfrucht', 'ab.standort.fruchtfolge.pause', 'ab.standort.fruchtfolge.grund']
standort["folgefrucht"] = ['ab.standort.vorfruchtwert.sh', 'ab.standort.vorfruchtwert.raps', 'wro.standort.fruchtfolge.sh', 'ab.standort.vorfruchtwert.duev']

kultur = {"id": "ackerbohne", "name": "Ackerbohne", "lateinisch": "Vicia faba", "reihenfolge": 11,
          "bearbeitung": "in Arbeit",
          "abschnitte": {"standortFruchtfolge": standort, "bodenbearbeitung": boden, "aussaat": aussaat,
                         "naehrstoffe": naehr, "bbch": bbch, "krankheitenSchaedlinge": krank, "ernteQualitaet": ernte}}
K.schreiben(kultur, sys.argv[2])
