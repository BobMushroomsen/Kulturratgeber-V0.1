# Offene Fragen

> Am 19.12.2026 hat der Nutzer alle Werte als „geprüft“ freigegeben. Die Hinweise unten („bitte prüfen“) bleiben als Merkposten stehen.

Hier steht alles, wofür (noch) keine belegte Quelle vorliegt oder was fachlich geklärt werden muss.
Jeder Eintrag nennt die `id` des Fachwerts in `/data`, damit er sich leicht finden lässt.

## Quellenzugang

| Quelle | Problem | Stand |
|---|---|---|
| gesetze-im-internet.de (DüV Anlage 4) | Aus der Arbeitsumgebung nicht erreichbar (Verbindung von der Gegenseite abgebrochen). Gelesen wurde die vom Nutzer hochgeladene PDF-Fassung desselben Anbieters (zuletzt geändert 11.12.2024). | umgangen |
| openagrar.de (BBCH-Monografie) | Liefert eine Bot-Sicherheitsprüfung statt der PDF; nicht umgangen. Dieselbe Monografie (2. Auflage 2018) wurde über julius-kuehn.de gelesen. | umgangen |
| isip.de | Teile nur mit Anmeldung. Genutzt wurden nur frei zugängliche Seiten (Blattläuse, Halmbruch). | offen |
| LfL Pflanzenbau, LTZ Augustenberg | Ausgewertet (Dez. 2026). Weder LfL noch LTZ nennen auf den frei zugänglichen Seiten eine Saatstärke in Körnern/m²; das LTZ nennt auch keine allgemeine Saatzeit (nur Termine einzelner Versuchsstandorte). | offen |
| LfL-Website | Die Suchfunktion war per Skript nicht nutzbar (404); gesucht wurde über die Navigationsseiten. | Hinweis |

## Winterweizen – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `ww.aussaat.saatstaerke.by` | Saatstärke in Körnern/m² für Bayern – Quelle gesucht (z. B. LfL-Druckschrift, AELF). | offen |
| `ww.aussaat.saatstaerke.bw` | Saatstärke in Körnern/m² für Baden-Württemberg – Quelle gesucht (LTZ, LEL). | offen |
| `ww.aussaat.saatzeit.bw` | Allgemeine Saatzeit für Baden-Württemberg – Quelle gesucht. | offen |
| `ww.aussaat.bestandesdichte.by` | LfL nennt 500–550 ährentragende Halme ohne ausdrücklichen Flächenbezug; vermutlich je m², bitte prüfen. | zu prüfen |
| `ww.ernte.kornfeuchte.de` | Maximale Kornfeuchte für eine sichere Lagerung – Quelle gesucht (Kammer, Landesanstalt). | offen |
| `ww.ks.getreidehaehnchen.vorbeugung.1` | Vorbeugende Maßnahmen gegen Getreidehähnchen – LfL nennt nur Kontrolle und Schwelle. | offen |
| `ww.bbch.20.zeitraum` | Zeitraum der Bestockung – DWD-Jahresmelder erfassen diese Phase bei Winterweizen nicht. | offen |
| `ww.bbch.40.zeitraum` | Zeitraum Ähren-/Rispenschwellen – nicht in den DWD-Daten. | offen |
| `ww.bbch.60.zeitraum` | Zeitraum der Blüte – DWD meldet die Blüte nur bei Winterroggen. | offen |

## Winterweizen – Hinweise zur Prüfung

- Zeiträume der BBCH-Stadien, die beobachtete Bestellung und der Erntetermin sind **eigene Auswertungen** der DWD-Rohdaten (2015–2024, Qualitätsbyte 1, Median und mittlere 50 %). Bitte Methode mitprüfen.
- Stand von Webseiten ohne eigenes Datum ist das Abrufdatum (2026-12); das steht beim jeweiligen Wert als Hinweis.
- Weizengallmücke, Bayern: Zwei LfL-Seiten nennen unterschiedliche Orientierungswerte für die Orangerote Weizengallmücke (1 Mücke je 2 Ähren bzw. 1 Mücke je Pflanze). Beide stehen in der BBCH-Zeitleiste (Stadium 51–59).
- Das Fusarium-Merkblatt auf der LTZ-Seite stammt von 2010 und ist länderübergreifend; es ist daher mit Region DE eingetragen. Die darin genannten Pflanzenschutzmittel und der damalige DON-Höchstgehalt wurden bewusst nicht übernommen.
- pH-Zielbereiche: LKSH (SH) nennt 6,5–7,0 speziell für Weizen, die LfL (BY) nennt allgemeine Zielbereiche für Ackerböden je Bodenart. Beide werden nebeneinander gezeigt.

## Winterraps – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `wr.aussaat.saattiefe.de` | Saattiefe für Raps – in LfL, LKSH, DWD und Bundessortenamt nicht gefunden. | offen |
| `wr.ernte.feuchte.de` | Maximale Kornfeuchte für eine sichere Lagerung von Rapssaat – Quelle gesucht. | offen |
| `wr.bbch.20.zeitraum` | Zeitraum der Seitensprossbildung – nicht in den DWD-Jahresmeldern. | offen |
| `wr.bbch.70.zeitraum` | Zeitraum der Schotenentwicklung – nicht in den DWD-Jahresmeldern. | offen |
| `wr.ks.erdfloh.vorbeugung.1`, `wr.ks.staengelruessler.vorbeugung.1`, `wr.ks.kohltriebruessler.vorbeugung.1`, `wr.ks.glanzkaefer.vorbeugung.1`, `wr.ks.schotenruessler.vorbeugung.1`, `wr.ks.schotenmuecke.vorbeugung.1` | Vorbeugende Maßnahmen gegen die Rapsschädlinge – die LfL nennt nur Kontrolle (Gelbschale, Schüttelprobe) und Schadensschwellen; diese stehen bei den BBCH-Stadien. | offen |

## Winterraps – Hinweise zur Prüfung

- Winterhärte: DWD nennt −17 bis −19 °C Winterfestigkeit, die LfL nennt Kahlfröste unter −15 °C als Schadursache. Beide stehen nebeneinander (DE und BY).
- Saatstärke: LfL (BY) nennt 50 keimfähige Körner/m² bei Saat um den 25. August, die LKSH (SH) 35–45 bzw. 50–60 Körner/m² für Hybridraps bei mittlerer bzw. später Saat. Beide stehen nebeneinander.
- Das LKSH-Anbautelegramm Winterraps hat den Stand 01/2018; die dort genannten Grundnährstoffmengen sind laut Kammer nur grobe Richtwerte.
- Ölgehalt: Bundessortenamt (rund 45 % bei jüngeren Spitzensorten) und DWD (bis über 46 %, Bezugsbasis nicht angegeben) stehen nebeneinander.
- Resistenzgene der Beispielsorten sind Züchterangaben aus der Beschreibenden Sortenliste; das Bundessortenamt prüft deren Wirksamkeit nicht.
- Für Baden-Württemberg enthält der LTZ-Versuchsbericht Winterraps 2026 nur Saattermine einzelner Versuchsstandorte, keine allgemeine Empfehlung; daher keine BW-Werte.

## Mais – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `ma.aussaat.saatstaerke.de` | Erledigt am 19.12.2026: DMK-Lexikon nennt 6–12 Pflanzen/m² als Bestandesdichte (keine Saatstärke in Körnern/m²). | beantwortet, ungeprüft |
| `ma.aussaat.saattiefe.de` | Erledigt am 19.12.2026: DMK-Lexikon (Eintrag Saatbett) nennt üblicherweise 4–6 cm. | beantwortet, ungeprüft |
| `ma.ernte.lagerung.de` | Erledigt am 19.12.2026: DMK-Lexikon nennt höchstens 15 % Feuchte. | beantwortet, ungeprüft |

## Mais – Hinweise zur Prüfung

- Neu am 19.12.2026 aus dem DMK-Lexikon (maiskomitee.de): Bestandesdichte 6–12 Pflanzen/m², Saattiefe 4–6 cm, Saatzeit zweite Aprilhälfte, Lagerfeuchte höchstens 15 %, Druschreife bei 65 % TM, Silomais 30–35 % TS. Die DMK-Angabe zur Silomais-Ernte stimmt mit dem DWD überein (30–35 % TS), die LfL nennt 32–35 % TS; alle drei stehen nebeneinander.
- Das DMK nennt eine Keimtemperatur von 8–10 °C im Boden, das DWD-Handbuch etwa 7 °C. Beide stehen in der App (Standort bzw. Saatzeit).

- Die DWD-Meldungen unterscheiden nicht zwischen Silo-, CCM- und Körnermais; die Zeiträume gelten für Mais insgesamt.
- Silomais-Erntezeitpunkt: LfL (BY) nennt 32–35 % TS, das DWD-Handbuch 30–35 % TS. Beide stehen nebeneinander.
- `ma.ernte.koerner.ccm`: Das DWD-Handbuch nennt für CCM „ab 55 % Kornfeuchte“. Das wirkt ungewöhnlich hoch; bitte am Original prüfen.
- Bodenbearbeitung nach der Ernte: LKSH (SH) empfiehlt nur flache Bearbeitung zum Gewässer- und Erosionsschutz, die LfL (BY) tiefes Unterpflügen befallener Stoppeln gegen Maiszünsler. Beide stehen nebeneinander; die Ziele unterscheiden sich.
- Die LKSH-Empfehlungen zum Maisanbau stammen von 2011, das LTZ-Merkblatt Maiswurzelbohrer von 2014.
- Die Maiszünsler-Bekämpfung mit Trichogramma-Schlupfwespen ist biologisch (Nützlinge, keine Pflanzenschutzmittel im Sinne des Ausschlusses); bitte prüfen, ob das so in der App bleiben soll.

## Winterroggen – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `wro.bbch.20.zeitraum` | Zeitraum der Bestockung – der DWD erhebt dafür keine eigene Phase. | offen |
| `wro.bbch.40.zeitraum` | Zeitraum der Ähren-/Rispenschwellung – keine DWD-Phase. | offen |
| `wro.bbch.70.zeitraum` | Zeitraum der Milchreife – der DWD meldet sie beim Roggen nicht. | offen |
| `wro.ks.haehnchen.vorbeugung.1` | Vorbeugung gegen Getreidehähnchen – Quelle nennt nur Kontrolle und Schadschwelle. | offen |
| `wro.ks.thripse.vorbeugung.1` | Vorbeugung gegen Thripse – Quellen nennen nur Kontrolle und Schadschwelle. | offen |
| `wro.ernte.lagerung.de` | Maximale Kornfeuchte für die Lagerung von Roggen – Quelle gesucht. | offen |

## Winterroggen – Hinweise zur Prüfung

- Mutterkorn-Grenzwerte: Bundessortenamt (S. 23) nennt 0,02 % für Lebensmittel und 0,1 % für Futter; die LfL (BY) nennt 0,5 g/kg bzw. 1 g/kg. Die Werte stehen nebeneinander; sie beziehen sich vermutlich auf unterschiedliche Rechtsstände bzw. Verwendungen. Bitte am Original prüfen. Die MRI-Broschüre zu Mutterkorn (mri.bund.de) ist hier nicht freigegeben.
- Thripse: Die LKSH nennt sie für Schleswig-Holstein besonders bedeutend, die LfL für Bayern von geringer Bedeutung. Beides steht in der App (SH-Hinweis bei BBCH 70).
- Ährenfusarium wurde nicht aufgenommen, weil keine gelesene Quelle es für Roggen beschreibt.
- Das LKSH-Anbautelegramm Winterroggen stammt von 2018 (Überarbeitung 03/2022).
- Bei SU Performer ist laut Sortenliste eine Populationssorte (10 %) als Pollenspender beigemischt.

## Kartoffel – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `ka.boden.damm.abstand` | Reihen-/Dammabstand in cm – Quelle gesucht. | offen |
| `ka.aussaat.saatstaerke.de` | Pflanzgutmenge bzw. Pflanzen/ha – in LfL, LKSH, LTZ, DWD und Bundessortenamt nicht gefunden. | offen |
| `ka.aussaat.saattiefe.de` | Legetiefe in cm – Quellen sagen nur „nicht zu tief legen“. | offen |
| `ka.bbch.40.zeitraum` | Zeitraum der Knollenbildung – keine DWD-Phase. | offen |
| `ka.bbch.60.zeitraum` | Zeitraum der Blüte – keine DWD-Phase. | offen |
| `ka.bbch.90.zeitraum` | Zeitraum von Absterben und Ernte – keine DWD-Sofortmelder-Phase. | offen |
| `ka.ks.nematoden.erkennung` | Schadbild der Kartoffelzystennematoden – die gelesene Quelle beschreibt keins. | offen |
| `ka.ernte.zeitpunkt.dwd` | Erntezeitraum – der DWD erhebt im Sofortmeldeprogramm keine Erntephase. | offen |
| `ka.ernte.lagerung.temp` | Lagertemperatur – die LfL nennt nur „kühl und trocken“. | offen |

Mögliche Quellen (nicht freigegeben): Landwirtschaftskammer Niedersachsen, Kartoffelberatung der Länder. Die LKSH-Kartoffelseiten lieferten 404.

## Kartoffel – Hinweise zur Prüfung

- N-Bedarfswert: DüV nennt 180 kg N/ha bei 450 dt/ha; die LfL-Basisdaten (BY) nennen für Veredelungskartoffeln 200 kg N/ha. Beide stehen nebeneinander, bitte die Bezugsgröße der LfL-Angabe prüfen.
- Die DWD-Daten stammen aus dem Sofortmeldeprogramm (weniger Stationen als die Jahresmelder) und liegen tendenziell früh.
- Der Stand der Beschreibenden Sortenliste Kartoffel 2026 (01.11.2026) ist der Downloadseite entnommen.
- Beispielsorten Belana und Corinna haben laut Sortenliste PVY-Note 1; die Notenskala steht in den Erläuterungen der Sortenliste.

## Zuckerrübe – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `zr.aussaat.saatstaerke.de` | Erledigt am 19.12.2026: LIZ-Saatgutrechner (Ablageweite 19–23 cm bei 45 cm Reihenabstand, 0,97–1,17 Einheiten/ha, anzustrebende Bestandesdichte aus Farbmarkierung abgelesen). | beantwortet, ungeprüft |
| `zr.aussaat.saattiefe.de` | Saattiefe – auch bei LIZ nicht frei zugänglich (Broschüren nur mit Login). | offen |
| `zr.ks.cercospora.erkennung` | Schadbild der Cercospora-Blattflecken – LIZ-Broschüre „Blattkrankheiten erkennen“ nur mit Login. | offen |
| `zr.ks.cercospora.zeitraum` | Teilweise erledigt am 19.12.2026: LIZ-Monitoring 2026 (Ausbreitung August bis Mitte September). Nur ein Beobachtungsjahr. | beantwortet, ungeprüft |
| `zr.ks.mehltau.erkennung` | Schadbild des Rübenmehltaus – auch bei LIZ nicht frei zugänglich. | offen |
| `zr.ks.mehltau.zeitraum` | Befallszeitraum Rübenmehltau – auch bei LIZ nicht frei zugänglich. | offen |
| `zr.ernte.lagerung.de` | Teilweise erledigt am 19.12.2026: LIZ beschreibt Zuckerverluste, Vlies und Frostschutz. | beantwortet, ungeprüft |
| `zr.ernte.lagerung.temp` | Lagertemperatur und Lagerdauer als Zahlen – LIZ-Broschüre „Ernte und Lagerung“ nur mit Login. | offen |

## Zuckerrübe – Hinweise zur Prüfung

- Rübenmehltau: Laut Bundessortenamt tritt er relativ häufig auf, laut LKSH in Schleswig-Holstein nur selten stark. Beide stehen in der App.
- Vorfruchtwert: Die DüV nennt 10 kg N/ha für Zuckerrüben ohne Blattbergung; die LfL-Basisdaten (BY) 0 kg N/ha mit Blattbergung. Die Werte schließen sich nicht aus, gelten aber für unterschiedliche Fälle.
- Nematodentolerante Sorten bringen laut LfL bei geringem Befall bis zu 20 % weniger Ertrag; das steht als Hinweis bei der Sortenwahl.
- liz-online.de ist seit 19.12.2026 freigegeben. Frei lesbar sind nur Saatgutrechner und Meldungen; die Broschüren (Blattkrankheiten, Ernte und Lagerung, Sägeräte-Check, BBCH-Grafik) verlangen einen Rübenportal-Login. Für die Zuckerrübe bleiben deshalb Saattiefe, Schadbilder von Cercospora und Mehltau sowie Lagerzahlen offen.
- Saatgutrechner: Die Tabelle markiert die „anzustrebende Bestandesdichte“ in zwei Blautönen, erklärt aber nur einen. Die App zeigt die kräftig markierten Felder (rund 85.000–92.000 Pflanzen/ha); bitte am Original prüfen.
- LIZ ist der Beratungsdienst eines Zuckerunternehmens (Pfeifer & Langen), vor allem für das Rheinland. Das Deutsche Maiskomitee ist ein Fachverband. Beide sind in der Quellenliste als „Verband“ gekennzeichnet.

## Wintergerste – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `wg.aussaat.saatstaerke.de` | Saatstärke (keimfähige Körner/m²) – in LfL, LKSH, DWD und Bundessortenamt nicht gefunden; die LKSH bietet für Wintergerste kein Anbautelegramm an. | offen |
| `wg.aussaat.saattiefe.de` | Saattiefe in cm – die LfL sagt nur „nicht zu tief“. | offen |
| `wg.bbch.20.zeitraum` | Zeitraum der Bestockung – keine DWD-Phase. | offen |
| `wg.bbch.40.zeitraum` | Zeitraum des Ährenschwellens – keine DWD-Phase. | offen |
| `wg.bbch.60.zeitraum` | Zeitraum der Blüte – der DWD meldet die Blüte nur beim Roggen. | offen |
| `wg.bbch.70.zeitraum` | Zeitraum der Milchreife – keine DWD-Phase für Wintergerste. | offen |
| `wg.ks.haehnchen.vorbeugung.1` | Vorbeugung gegen Getreidehähnchen – Quelle nennt nur Kontrolle und Schadschwelle. | offen |
| `wg.ernte.hlg.min` | Mindest-Hektolitergewicht des Handels – die LfL erwähnt ihn, nennt aber keine Zahl. | offen |
| `wg.ernte.lagerung.de` | Maximale Kornfeuchte für die Lagerung – Quelle gesucht. | offen |

## Wintergerste – Hinweise zur Prüfung

- Die DüV-Tabelle nennt nur „Wintergerste“ (180 kg N/ha). Die LfL-Basisdaten führen zusätzlich Winterbraugerste mit 160 kg N/ha; beide stehen nebeneinander.
- Schwefel: In Tabelle 16 des LfL-Leitfadens steht Wintergerste in einer eigenen Spalte mit den Leguminosen zwischen „mittel“ und „hoch“. Die App übernimmt die Werte dieser Spalte.
- Hektolitergewicht, Tausendkornmasse und Sortierung sind bayerische Praxismittel (LfL-Erntebericht), keine Mindestwerte.
- Die Schwellen des Gerstenmodells Bayern stehen als Kontrollhilfe in der App; Mittel und Aufwandmengen sind bewusst nicht enthalten. Den LKSH-Hinweis auf Wachstumsregler gegen Lager habe ich deshalb weggelassen.
- Die Virusresistenz-Spalten der Sortenliste verwenden APS 1 = resistent und APS 9 = nicht resistent (Erläuterungen S. 24). Bitte an der Tabelle S. 26/36 gegenprüfen.

## Sommergerste – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `sg.bbch.20.zeitraum` | Zeitraum der Bestockung – keine DWD-Phase. | offen |
| `sg.bbch.40.zeitraum` | Zeitraum des Ährenschwellens – keine DWD-Phase. | offen |
| `sg.bbch.60.zeitraum` | Zeitraum der Blüte – der DWD meldet die Blüte nur beim Roggen. | offen |
| `sg.bbch.70.zeitraum` | Zeitraum der Milchreife – keine DWD-Phase für Sommergerste. | offen |
| `sg.ks.haehnchen.vorbeugung.1` | Vorbeugung gegen Getreidehähnchen – Quelle nennt nur Kontrolle und Schadschwelle. | offen |
| `sg.ernte.brau.grenze` | Höchster Eiweißgehalt für Braugerste im Handel – Quelle gesucht. | offen |
| `sg.ernte.lagerung.de` | Maximale Kornfeuchte für die Lagerung – Quelle gesucht. | offen |

## Sommergerste – Hinweise zur Prüfung

- N für Braugerste: DüV 140 kg N/ha (Sommergerste allgemein, 50 dt/ha), LfL-Basisdaten 120 kg N/ha für Sommerbraugerste, LKSH rät zu einer Begrenzung auf 80–100 kg N/ha. Die LKSH-Spanne ist eine Düngungsobergrenze, kein Bedarfswert; alle drei stehen nebeneinander.
- Schwefel: LfL (BY) nennt für Sommergetreide 0–20 kg S/ha je nach Boden, das LKSH-Beispiel 10–20 kg „SO4“/ha. Die Einheit der LKSH-Angabe ist unklar (SO₄ oder S); bitte am Original prüfen.
- Die LKSH-Anbautechnik Sommergerste hat den Stand März 2022. Die dort genannten Mittel und Aufwandmengen sind bewusst nicht übernommen.
- Bei den Beispielsorten bedeutet beim Eiweißgehalt eine niedrige Note wenig Eiweiß (für Braugerste günstig). Bitte die Notenrichtung an den Erläuterungen der Sortenliste prüfen.

## Hafer – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `ha.bbch.20.zeitraum` | Zeitraum der Bestockung – keine DWD-Phase. | offen |
| `ha.bbch.40.zeitraum` | Zeitraum des Rispenschwellens – keine DWD-Phase. | offen |
| `ha.bbch.60.zeitraum` | Zeitraum der Blüte – der DWD meldet die Blüte nur beim Roggen. | offen |
| `ha.ks.haehnchen.vorbeugung.1` | Vorbeugung gegen Getreidehähnchen – Quelle nennt nur Kontrolle und Schadschwelle. | offen |

## Hafer – Hinweise zur Prüfung

- Mehltau: Die LKSH (SH) nennt ihn die wichtigste Pilzkrankheit im Hafer, die LfL (BY) schreibt, Krankheiten träten in Bayern kaum auf und Mehltau sei normalerweise kein Problem. Beide stehen nebeneinander unter „Bedeutung der Krankheitsresistenz“.
- Saattiefe: LKSH empfiehlt 3–5 cm wegen des Keimwasserbedarfs; die LfL rät gegen die Streifenkrankheit zu flacher Saat. Beide stehen nebeneinander.
- Die LKSH-Anbautechnik Sommerhafer hat den Stand März 2022; Wachstumsregler, Fungizide und Insektizide daraus sind bewusst nicht übernommen. Die Schwefelangabe steht dort wieder als „SO4“ (siehe Sommergerste).
- N-Bedarf: DüV und LKSH nennen 130 kg N/ha bei 55 dt/ha; die LfL führt Winterhafer mit demselben Wert. Für Winterhafer gibt es sonst keine eigenen Anbauwerte in der App.
- Der Blattlaus-Steckbrief der LfL nennt keine eigene Vorbeugung; die beiden Punkte „keine hohen späten N-Gaben“ und „Nützlinge schonen“ sind aus den dort genannten befallsfördernden Umständen abgeleitet. Bitte prüfen, ob das so stehen bleiben soll.
- EPPO-Code für Septoria des Hafers: PHSPAV (Parastagonospora avenae); bitte den Namen prüfen.

## Wintertriticale – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `wt.standort.boden.de` | Ansprüche an Boden und Klima – keine Triticale-spezifische Quelle gefunden. | offen |
| `wt.aussaat.saatzeit.dwd` | Beobachtete Saattermine – der DWD beobachtet Triticale nicht. | offen |
| `wt.aussaat.saatstaerke.de` | Saatstärke (keimfähige Körner/m²) – Quelle gesucht. | offen |
| `wt.aussaat.saattiefe.de` | Saattiefe – Quelle gesucht. | offen |
| `wt.naehr.verteilung.korn` | Aufteilung der N-Gaben bei Körnernutzung – Quelle gesucht. | offen |
| `wt.bbch.00.zeitraum` bis `wt.bbch.90.zeitraum` | Zeiträume aller zehn BBCH-Abschnitte – keine DWD-Beobachtung für Triticale. | offen |
| `wt.ernte.zeitpunkt.korn` | Zeitraum der Körnerernte – Quelle gesucht. | offen |
| `wt.ernte.lagerung.de` | Maximale Kornfeuchte für die Lagerung – Quelle gesucht. | offen |

## Wintertriticale – Hinweise zur Prüfung

- Für Triticale gibt es weder bei der LfL noch bei der LKSH ein Anbautechnik-Blatt wie bei Roggen oder Gerste; die LKSH-Datei „Wintertriticale_Anbautechnik.pdf“ liefert eine Fehlerseite. Saatstärke, Saattiefe, Gabenteilung und Lagerfeuchte bleiben daher offen. Mögliche Quellen: LTZ Augustenberg oder andere Landwirtschaftskammern (noch nicht freigegeben bzw. nicht gefunden).
- Der DWD führt Triticale weder bei den Jahres- noch bei den Sofortmeldern. Die Zeiträume von Roggen oder Weizen habe ich bewusst nicht übernommen.
- Schwefel: Tabelle 16 des LfL-Leitfadens nennt Triticale nicht. Die App zeigt den allgemeinen Wert für Mangelstandorte (10–30 kg S/ha) und den Wintergetreide-Richtwert aus Tabelle 15. Ob Triticale in die Spalte „mittel“ (wie Weizen und Roggen) gehört, bitte fachlich klären.
- Braunrost und Blattseptoria stehen in der Sortenliste, haben aber keinen eigenen Steckbrief: Die LfL-Steckbriefe beschreiben Braunrost nur für Roggen bzw. Weizen und Septoria nur für Weizen. Die LfL nennt Gelb- und Braunrost unter den häufigsten Krankheiten bei Triticale-GPS.
- Die Saatzeit „Ende September bis Anfang Oktober“ und die Gabenteilung stammen aus der Beschreibung der bayerischen GPS-Sortenversuche; sie sind Versuchspraxis, keine Empfehlung.
- Mutterkorn-Höchstwerte (0,5 g/kg Konsum-, 1 g/kg Futtergetreide) stehen so im LfL-Steckbrief; beim Roggen nennt das Bundessortenamt abweichende Werte. Aktuelle Rechtslage bitte prüfen.
- EPPO: Für den Triticale-Mehltau ist der allgemeine Code ERYSGR (Blumeria graminis) eingetragen.

## Ackerbohne – Werte ohne belegte Quelle („Keine Angabe“)

| id | Frage | Status |
|---|---|---|
| `ab.aussaat.saatzeit.dwd` | Beobachtete Saattermine – der DWD beobachtet die Ackerbohne nicht. | offen |
| `ab.n.bedarf.duev` | N-Bedarfswert nach DüV Anlage 4 – Ackerbohne ist in Tabelle 2 nicht aufgeführt. | offen |
| `ab.bbch.10.zeitraum` bis `ab.bbch.80.zeitraum` | Zeiträume der BBCH-Abschnitte 10–80 – keine DWD-Beobachtung. | offen |
| `ab.ks.rost.erkennung` | Schadbild Ackerbohnenrost – in den erreichbaren Quellen nicht beschrieben. | offen |
| `ab.ks.brennflecken.erkennung` | Schadbild Brennfleckenkrankheit (Ascochyta) – nicht beschrieben. | offen |
| `ab.ks.mehltau.erreger`, `ab.ks.mehltau.erkennung`, `ab.ks.mehltau.vorbeugung.1` | Echter/Falscher Mehltau: Erreger, Schadbild, Vorbeugung – nicht beschrieben. | offen |
| `ab.ks.fuss.erkennung` | Schadbild Fuß- und Welkekrankheiten – nicht beschrieben. | offen |
| `ab.ks.nanovirus.vorbeugung.1` | Vorbeugung gegen Nanoviren – der LfL-Beitrag nennt keine. | offen |
| `ab.ks.pemv.erkennung`, `ab.ks.pemv.vorbeugung.1` | Scharfes Adernmosaikvirus (PEMV): Schadbild und Vorbeugung – nicht beschrieben. | offen |
| `ab.ks.blattrand.vorbeugung.1` | Vorbeugung gegen den Blattrandkäfer – nicht beschrieben. | offen |
| `ab.ernte.zeitpunkt.dwd` | Beobachteter Erntezeitraum – keine DWD-Beobachtung. | offen |
| `ab.ernte.lagerung.de` | Maximale Kornfeuchte für die Lagerung – Quelle gesucht. | offen |

## Ackerbohne – Hinweise zur Prüfung

- N-Bedarf: Der LfL-Leitfaden (S. 58) schreibt, dass für Leguminosen keine N-Düngung zulässig ist; Tabelle 9a führt die Ackerbohne mit „0 – (60)“. Was die eingeklammerte 60 bedeutet, erklärt die Tabelle nicht – bitte am Original prüfen. Die App zeigt beide Angaben nebeneinander.
- Die LKSH-Quellen (Anbautelegramm und Bauernblatt-Beitrag) haben den Stand 2018. Saatstärke, Saattiefe und Nährstoffentzüge daraus bitte auf Aktualität prüfen.
- Die Vorbeugung „widerstandsfähige Sorte wählen“ bei Schokoladenflecken und Rost ist daraus abgeleitet, dass die Beschreibende Sortenliste Noten für Botrytis und Rost führt; ein ausdrücklicher Satz dazu fehlt.
- Die Beispielsorten stammen aus der Beschreibenden Sortenliste (S. 268); fehlende Noten sind weggelassen. Die LfL-Sortenempfehlung 2027 ist als Quelle eingetragen.
- PlantwisePlus (CABI) antwortet mit 403 und konnte für Schadbilder nicht genutzt werden.
- Der DWD beobachtet die Ackerbohne nicht; Saat- (ab Ende Februar) und Erntezeitraum (August bis Anfang September) stammen aus den LKSH-Quellen.

## Übersicht „Aktueller Zustand“ (seit 19.12.2026)

- **BBCH-Abbildungen:** Seit 19.12.2026 eingebaut, aus dem vom Nutzer hochgeladenen Grafikteil (S. 153–208). Die Monografie (2. Auflage 2018) steht laut Impressum der deutschen Ausgabe unter CC BY 4.0; der Grafikteil selbst enthält keinen Lizenzvermerk. Bitte bestätigen, dass die Lizenz auch für den Grafikteil gilt. Weitere Punkte zur Prüfung:
  - Die Getreide-Tafel ist ein allgemeines Schema; sie wird für alle sechs Getreidearten gezeigt, auch für Hafer (Rispe statt Ähre) und Triticale.
  - Bei Mais und Raps überlappen sich die Zeichnungen auf der Tafel; einige Ausschnitte enthalten Teile benachbarter Stadien.
  - Für die Zuckerrübe gibt es nur Zeichnungen zu BBCH 10, 12 und 17; die übrigen Zeichnungen der Beta-Tafel zeigen Samenträger im zweiten Jahr und sind nicht übernommen.
  - Kartoffel „19/112“ ist als BBCH 19 eingeordnet.
  - Für Stadien ohne eigene Zeichnung in der Monografie zeigt die App die nächstliegende Zeichnung derselben Tafel, gekennzeichnet als „Ersatz“ (gestrichelter Rahmen und Hinweis). Betroffen: Getreide 83–89 und 92–99 (Ersatz BBCH 73); Mais 00–09 (10), 71–79, 83–89 und 97–99 (69); Raps 00–09 (10), 20–29 (18), 97–99 (89); Ackerbohne 20–29 (15), 30–39 (51), 93–99 (89); Kartoffel 21–39 (19), 91–99 (79); Zuckerrübe 00–09 (10), 31–39 und 40–49 (17).
- **Wintertriticale und Ackerbohne:** Der DWD beobachtet beide nicht. Aktueller Zustand und Jahreslauf zeigen deshalb „Keine Angabe“, bis eine Quelle mit Terminen gefunden ist.
- **Kartoffel:** Es fehlen DWD-Zeiträume ab der Knollenbildung und für die Ernte. Nach „Bestand geschlossen“ zeigt die Übersicht deshalb „Keine Angabe“ zur Ernte und kann nicht sagen, ob die Kultur noch auf dem Feld steht.
- **Zeitpunkte von Maßnahmen:** Maßnahmen sind in den Daten BBCH-Stadien zugeordnet, nicht festen Terminen. Der Zeitstrahl markiert sie deshalb nur dort, wo ein Stadium einen DWD-Median hat; Stadien ohne DWD-Zeitraum (z. B. Bestockung) erscheinen im Zeitstrahl nicht.
- **Vor- und Folgefrucht:** Die Angaben verweisen auf vorhandene, belegte Aussagen, teils aus anderen Steckbriefen (z. B. „gute Vorfrüchte für Weizen“ als Folgefrucht-Angabe bei Raps, Rüben, Kartoffeln und Hafer). Für Wintergerste und Wintertriticale fehlt eine ausdrückliche Empfehlung, welche Kultur danach gut passt; dort stehen nur Hinweise wie das Halmbruchrisiko und der N-Abschlag.

## Wetter (DWD), seit 19.12.2026

- **Stadium nach Temperatursumme:** Nicht umgesetzt. Dafür bräuchte es belegte Temperatursummen (Basistemperatur und Gradtage je BBCH-Stadium und Kultur); in den gelesenen Quellen stehen sie nicht. Stattdessen zeigt die App die tatsächlichen DWD-Sofortmeldungen aus dem Umkreis von 50 km. Umkreis (50 km) und Zeitfenster (120 Tage) sind technische Einstellungen, keine Fachwerte.
- **Keine Sofortmeldungen:** Für Wintertriticale und Ackerbohne erhebt der DWD keine Sofortmeldungen. Für die Zuckerrübe gibt es nur „Rüben“ allgemein (DWD-Objekt 25) und nur die Phasen Bestellung, Auflaufen und Bestand geschlossen.
- **Frostgrenzen:** Verglichen wird nur mit Zahlwerten aus den Steckbriefen (Winterweizen, Winterroggen, Wintergerste, Winterraps, Mais, Kartoffel). Für Sommergerste, Hafer, Wintertriticale, Ackerbohne und Zuckerrübe steht kein Zahlwert zur Frostverträglichkeit im Steckbrief (bei der Ackerbohne nur als Text „bis etwa −5 °C“, Region SH). Die Grenzen gelten in den Quellen meist für Kahlfrost ohne Schneedecke und für abgehärtete Bestände; die App vergleicht nur die Lufttemperatur in 2 m Höhe.
- **Bodentemperatur:** Verglichen wird nur bei Mais (Keimtemperatur 7 °C) und Kartoffel (Roden ab 10 °C, BY). Weitere Schwellen stehen nur als Text in den Steckbriefen (z. B. Sommergetreide, Stängelrüssler 6 °C).
- **Kartoffel:** Ohne DWD-Zeitraum für die Ernte kann die App nicht sagen, ob die Kartoffel noch auf dem Feld steht; der Frostvergleich wird deshalb nicht als Warnung markiert.

## Ertragsschätzung Winterweizen Hessen (Reiter „Ertrag“), seit 20.12.2026

- Die Ertragsprognose war in Version 1 ausgeschlossen; der Nutzer hat am 20.12.2026 die Übernahme seines Modells gewünscht.
- Das Modell ist eine eigene Auswertung, keine Fachquelle. Status „ungeprüft“, bis der Nutzer es freigibt (Feld `status` in `data/ertragsmodelle/winterweizen-hessen.json`).
- Kreiserträge gegengeprüft (20.12.2026): Die Regionaldatenbank (Tabelle 41241-01-03-4) stimmt in 288 von 290 Kreisjahren mit den HSL-Werten im Modell überein; Abweichungen je 0,1 dt/ha (Odenwaldkreis und Vogelsbergkreis 2023). Bodenpunkte sind nicht gegengeprüft.
- Wetterwerte nachgerechnet: Aus den DWD-Tageswerten (Mittel der Stationen bis 30 km) ergeben sich für die 18 Kreise ähnliche, aber nicht gleiche Werte (Korrelation kältester Tag 0,96, Mai–Juni 0,95, Kahlfrost-Tage 0,87). Welche 29 Stationen das Original nutzt, ist nicht dokumentiert.
- Angenommene Streuungen ohne eigene Quelle: Feld gegenüber Kreis ±4 dt/ha, Sorten ±4 % (bekannte Sorte ±2 %), Düngung unbekannt ±2 dt/ha, Ackerzahl im Kreis ±10 Punkte.
- Offen: Wetterwerte des laufenden Winters automatisch aus der gewählten DWD-Station übernehmen. Dafür müsste feststehen, wie das Modell die Kreiswerte aus den Stationen gebildet hat (laut README je Kreis zwei Stationen).

## Ertragsschätzung Winterweizen bundesweit, seit 20.12.2026

- Eigene Auswertung mit der Methode des hessischen Modells, keine Fachquelle. Status „ungeprüft“ (`data/ertragsmodelle/winterweizen-deutschland.json`).
- **Keine Kreisdaten:** Berlin, Hamburg und Bremen (keine Kreiserträge veröffentlicht) sowie 50 weitere Kreise, meist kreisfreie Städte, mit weniger als 8 Ertragsjahren seit 2005 oder ohne Wetterwerte. Kreise nach Gebietsreformen (Sachsen 2008, Sachsen-Anhalt 2007, Mecklenburg-Vorpommern 2011, Göttingen 2016, Wartburgkreis 2021) haben erst ab der Reform Werte.
- **Lücken in der Statistik:** Viele Kreisjahre sind geheim („.“) oder nicht vorhanden („-“, „/“); sie fehlen im Modell.
- **Boden:** Außerhalb Hessens gibt es keine mittleren Bodenpunkte je Kreis. Der Bodenzuschlag (0,27 dt/ha je Bodenpunkt) ist aus Hessen übertragen und wirkt nur, wenn der Nutzer selbst einen Vergleichswert im Kreis einträgt.
- **Wetter je Kreis:** Mittel der DWD-Stationen bis 30 km um den flächengewichteten Kreismittelpunkt, sonst nächste Station bis 60 km. Höhenunterschiede zwischen Station und Ackerflächen sind nicht ausgeglichen. 1 von 35.200 Kreis-Jahr-Werten fehlt (inklusive Regen).
- **Gleiche Wetterwirkung überall:** Die Wettereffekte gelten für alle Kreise gemeinsam. Regionale Unterschiede (z. B. Trockenheit im Osten) sind nicht abgebildet; das zeigt sich in den höheren Fehlern einzelner Länder (bis 8,3 dt/ha in Nordrhein-Westfalen). Eigene Wettereffekte je Land wurden geprüft und machten die Vorhersage schlechter (7,44 statt 7,39 dt/ha).
- **Trend je Kreis (seit 21.12.2026):** Jeder Kreis hat einen eigenen Trend, zum gemeinsamen Trend hin gezogen (Ridge-Gewicht 20, getestet 5–80). Spanne −0,64 bis +1,03 dt/ha je Jahr, Mitte +0,17. Die Erntejahre 2026–2028 schreiben den Kreistrend fort; ob sich Kreistrends fortsetzen, ist nicht belegt.
- **Regen April–Juni (seit 21.12.2026):** Niederschlagssumme der DWD-Stationen, geht mit Optimum ein (höchster Schätzwert bei etwa 180 mm). Das Optimum ist ein statistischer Befund über alle Kreise, kein agronomischer Richtwert.
- **DWD-Bodenfeuchte geprüft, nicht im Modell (21.12.2026):** Bodenfeuchte unter Wintergetreide aus dem DWD-Modell AMBAV (484 Stationen, 0–60 cm, % nFK): Mittel April–Juni für lehmigen Schluff und Sand, auch mit Optimum, Tage Mai–Juni unter 50 % nFK, Verdunstungsdefizit April–Juni, außerdem einzelne Monate (März–April, Mai, Juni), Staunässe-Tage und Wirkungen je Region. Keine Variante senkt den Prüffehler gegenüber Regen April–Juni (6,95 dt/ha; mit Bodenfeuchte 6,96–6,99). Mögliche Gründe: Die AMBAV-Werte gelten für einen Standardboden an der Station, nicht für die Böden des Kreises; Regen und Bodenfeuchte enthalten weitgehend dieselbe Information. Der Vergleich steht in der Modelldatei (`vergleich`) und in der App.
- **Prüffehler:** bisheriges Modell 7,39 dt/ha (Jahr ausgelassen) bzw. 7,90 dt/ha (2019–2025 nur aus Vorjahren vorhergesagt); jetzt 6,95 bzw. 7,26 dt/ha. Der größte Rest ist ein gemeinsamer Jahreseffekt je Region, den Monatswerte von Temperatur, Regen und Bodenfeuchte nicht erfassen (Obergrenze mit Land-Jahr-Effekten: 4,8 dt/ha).
- **Kreisgrenzen:** Stand 31.12.2025 (Gemeindeverzeichnis). Gleichnamige Stadt und Landkreis heißen in der Auswahl „(Stadt)“ bzw. „(Landkreis)“.

## Excel-Import (21.12.2026)

Die überarbeitete Excel-Datei ist eingelesen (`vorlage/Kultur-Steckbriefe_Daten.xlsx`, Import mit `scripts/excel-import.py`). Angaben sind auf Stichpunkte gekürzt, Vor- und Folgefrucht nennen nur noch Kulturen.

**Neu und „ungeprüft“:** 278 Angaben, die aus der Excel-Datei neu kamen oder beim Kürzen inhaltlich umgestellt wurden – vor allem alle Vor-/Folgefrucht-Listen (aus Fließtext in Kulturlisten übertragen) sowie die Ergänzungen aus lokalen Quellen (Lehrbuch, Firmenratgeber, LWK-NRW-Tabelle). Bitte in `PRUEFLISTE.md` prüfen. Bestehende Werte, die nur kürzer formuliert wurden, behalten „geprüft“.

**Quellen ohne öffentliche Adresse (17):** `lwk-nrw-fruchtfolge`, `grundstufe-landwirt`, `kws-getreide`, `lg-getreidefibel`, `kws-raps`, `kws-raps-anbauplaner`, `lg-raps-fibel`, `kws-mais`, `pioneer-mais`, `kws-ruebe`, `kws-ruebe-leitfaden`, `kws-schaubild-zr`, `bat-oeko-2024`, `baywa-2023`, `bat-pflanzenbau-abc-2026`, `agroscope-fruchtfolge`, `bbch-de-lokal`. In der App steht dort „keine öffentliche Adresse“. Firmenratgeber (KWS, LG, Pioneer, BayWa, BAT) sind keine neutralen Quellen; beim Lehrbuch „Grundstufe Landwirt“ ist die Weitergabe laut Vermerk nicht erlaubt – übernommen sind nur einzelne Fakten, keine Textpassagen.

**Entfernt:** Zeilen „Entfällt“ (z. B. Herbst-N bei Sommerungen) und „Keine Angabe“-Zeilen, wenn dasselbe Merkmal einen belegten Wert hat. Doppelte Aussagen (gleicher Satz in Vorfrucht und Anbaupause) stehen nur noch einmal.

**Merkmale ohne Angabe (Zelle leer, keine Quelle gefunden oder entfällt):**

- **Winterweizen:** Vorfruchtwert / N-Nachwirkung für die Folgekultur; Kalkung und organische Dünger vor der Saat; Reihenabstand; Organische Düngung (Eignung, Zeitpunkt); Öl-, Stärke- bzw. Zuckergehalt
- **Winterraps:** Tausendkornmasse; BBCH 4x Entwicklung der Ernteorgane (Knolle, Rübe): Maßnahmen; Lagerung; Fallzahl; Hektolitergewicht; Mykotoxine, Mutterkorn, Höchstgehalte
- **Mais:** Vorfrucht – geeignet; Unkraut- und Ungrasvorbeugung (ackerbaulich); Stickstoff im Herbst; BBCH 2x Bestockung / Seitentriebe: Maßnahmen; BBCH 4x Entwicklung der Ernteorgane (Knolle, Rübe): Maßnahmen; Fallzahl; Hektolitergewicht; Öl-, Stärke- bzw. Zuckergehalt; Mykotoxine, Mutterkorn, Höchstgehalte
- **Winterroggen:** Folgefrucht – geeignet; Kalkung und organische Dünger vor der Saat; Reihenabstand; Organische Düngung (Eignung, Zeitpunkt); Erntereife / Kriterium für den Erntezeitpunkt; Ernteverfahren; Lagerung; Öl-, Stärke- bzw. Zuckergehalt
- **Kartoffel:** Nutzungsrichtungen / Verwendung; Winterhärte / Frostempfindlichkeit; Vorfrucht – geeignet; Grundbodenbearbeitung (Pflug, Mulchsaat, Direktsaat); Unkraut- und Ungrasvorbeugung (ackerbaulich); Verdichtung, Staunässe, Erosionsschutz; Angestrebte Bestandesdichte; Reihenabstand; Tausendkornmasse; Mindest-Bodentemperatur zur Saat; Stickstoff im Herbst; BBCH 6x Blüte: Maßnahmen; BBCH 7x Frucht- und Samenbildung: Maßnahmen; BBCH 8x Reife: Maßnahmen; Lagerfeuchte (höchstens); Rohproteingehalt; Fallzahl; Hektolitergewicht; Öl-, Stärke- bzw. Zuckergehalt; Mykotoxine, Mutterkorn, Höchstgehalte
- **Zuckerrübe:** Unkraut- und Ungrasvorbeugung (ackerbaulich); Tausendkornmasse; Stickstoff im Herbst; BBCH 2x Bestockung / Seitentriebe: Maßnahmen; BBCH 5x Ähren-, Rispen- bzw. Knospenschieben: Maßnahmen; BBCH 6x Blüte: Maßnahmen; BBCH 7x Frucht- und Samenbildung: Maßnahmen; BBCH 8x Reife: Maßnahmen; BBCH 9x Absterben / Ernte: Maßnahmen; Erntereife / Kriterium für den Erntezeitpunkt; Lagerfeuchte (höchstens); Rohproteingehalt; Fallzahl; Hektolitergewicht; Mykotoxine, Mutterkorn, Höchstgehalte
- **Wintergerste:** Vorfrucht – geeignet; Kalkung und organische Dünger vor der Saat; Reihenabstand; Organische Düngung (Eignung, Zeitpunkt); Erntereife / Kriterium für den Erntezeitpunkt; Ernteverfahren; Lagerung; Fallzahl; Öl-, Stärke- bzw. Zuckergehalt; Mykotoxine, Mutterkorn, Höchstgehalte
- **Sommergerste:** Klima- und Wärmeansprüche; Winterhärte / Frostempfindlichkeit; Vorfrucht – geeignet; Kalkung und organische Dünger vor der Saat; Angestrebte Bestandesdichte; Reihenabstand; Stickstoff im Herbst; Organische Düngung (Eignung, Zeitpunkt); BBCH 8x Reife: Maßnahmen; Erntereife / Kriterium für den Erntezeitpunkt; Ernteverfahren; Lagerung; Fallzahl; Hektolitergewicht; Öl-, Stärke- bzw. Zuckergehalt; Mykotoxine, Mutterkorn, Höchstgehalte
- **Hafer:** Klima- und Wärmeansprüche; Winterhärte / Frostempfindlichkeit; Vorfrucht – geeignet; Kalkung und organische Dünger vor der Saat; Angestrebte Bestandesdichte; Reihenabstand; Stickstoff im Herbst; Organische Düngung (Eignung, Zeitpunkt); Erntereife / Kriterium für den Erntezeitpunkt; Ernteverfahren; Lagerung; Fallzahl; Öl-, Stärke- bzw. Zuckergehalt; Mykotoxine, Mutterkorn, Höchstgehalte
- **Wintertriticale:** Klima- und Wärmeansprüche; Wasserbedarf; Vorfrucht – geeignet; Folgefrucht – geeignet; Saatbett / Bodenzustand zur Saat; Kalkung und organische Dünger vor der Saat; Angestrebte Bestandesdichte; Reihenabstand; Tausendkornmasse; Mindest-Bodentemperatur zur Saat; Organische Düngung (Eignung, Zeitpunkt); BBCH 4x Entwicklung der Ernteorgane (Knolle, Rübe): Maßnahmen; Ernteverfahren; Lagerung; Fallzahl; Hektolitergewicht; Öl-, Stärke- bzw. Zuckergehalt
- **Ackerbohne:** Klima- und Wärmeansprüche; Stoppelbearbeitung nach der Vorfrucht; Umgang mit Ernterückständen; Verdichtung, Staunässe, Erosionsschutz; Kalkung und organische Dünger vor der Saat; Angestrebte Bestandesdichte; Tausendkornmasse; Abschlag Nmin im Frühjahr; Abschlag hoher Humusgehalt; Abschlag organische Düngung im Vorjahr; Abschlag Vorfrucht / Zwischenfrucht; Stickstoff im Herbst; Organische Düngung (Eignung, Zeitpunkt); BBCH 2x Bestockung / Seitentriebe: Maßnahmen; BBCH 4x Entwicklung der Ernteorgane (Knolle, Rübe): Maßnahmen; Lagerung; Fallzahl; Hektolitergewicht; Öl-, Stärke- bzw. Zuckergehalt; Mykotoxine, Mutterkorn, Höchstgehalte

**Offen zur Fruchtfolge:** Für Wintergerste, Sommergerste, Hafer, Wintertriticale, Kartoffel und Mais nennen die Quellen keine ausdrücklich *geeigneten* Vorfrüchte, nur ungeeignete; bei Winterroggen und Wintertriticale fehlt eine geeignete Folgefrucht.

## Ertragsprognosen Roggen, Mais, Zuckerrübe (21.12.2026)

- **Körnermais: keine Prognose.** Die Regionaldatenbank (Tabelle 41241-01-03-4) enthält je Kreis nur Silomais, keinen Körnermais. Destatis-GENESIS (genesis.destatis.de), wo Körnermais auf Landesebene stehen könnte, ist in dieser Sitzung nicht freigegeben. Offen: Quelle für Körnermais-Erträge je Kreis oder wenigstens je Bundesland.
- **Roggen = „Roggen und Wintermenggetreide“:** Die Statistik trennt Winterroggen nicht vom Wintermenggetreide.
- **Silomais in Frischmasse:** Die Statistik gibt den Grünmaisertrag als Frischmasse an, nicht als Trockenmasse.
- **Hitzetage:** Schwelle 30 °C Tageshöchsttemperatur an der Station; nicht aus einer Fachquelle, sondern übliche meteorologische Definition. Bitte prüfen.
- **Wetter 2026:** Die Stationsdaten reichen bis 31.07.2026. Für Silomais und Zuckerrübe fehlt deshalb 2026 unter „Wie ein Vorjahr“.
- **Einzelne Kreise mit lückenhaften Reihen** (z. B. Zuckerrübe Coesfeld: 9 Jahre, Sprung von ~550 auf ~1.150 dt/ha) bekommen steile Trends; die Schätzung für 2027 liegt dort über 1.100 dt/ha.
- **Alle drei Modelle „ungeprüft“** (eigene Auswertung, keine Fachquelle).

