# Offene Fragen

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
| `ma.aussaat.saatstaerke.de` | Saatstärke (Körner/m²) für Silo- und Körnermais – in LfL, LKSH, LTZ, DWD und Bundessortenamt nicht gefunden. Mögliche Quellen: Deutsches Maiskomitee (maiskomitee.de, nicht freigegeben), Landwirtschaftskammern Niedersachsen/NRW. | offen |
| `ma.aussaat.saattiefe.de` | Saattiefe für Mais – Quelle gesucht. | offen |
| `ma.ernte.lagerung.de` | Maximale Kornfeuchte für die Lagerung von Körnermais – Quelle gesucht. | offen |

## Mais – Hinweise zur Prüfung

- Die DWD-Meldungen unterscheiden nicht zwischen Silo-, CCM- und Körnermais; die Zeiträume gelten für Mais insgesamt.
- Silomais-Erntezeitpunkt: LfL (BY) nennt 32–35 % TS, das DWD-Handbuch 30–35 % TS. Beide stehen nebeneinander.
- `ma.ernte.koerner.ccm`: Das DWD-Handbuch nennt für CCM „ab 55 % Kornfeuchte“. Das wirkt ungewöhnlich hoch; bitte am Original prüfen.
- Bodenbearbeitung nach der Ernte: LKSH (SH) empfiehlt nur flache Bearbeitung zum Gewässer- und Erosionsschutz, die LfL (BY) tiefes Unterpflügen befallener Stoppeln gegen Maiszünsler. Beide stehen nebeneinander; die Ziele unterscheiden sich.
- Die LKSH-Empfehlungen zum Maisanbau stammen von 2011, das LTZ-Merkblatt Maiswurzelbohrer von 2014.
- Die Maiszünsler-Bekämpfung mit Trichogramma-Schlupfwespen ist biologisch (Nützlinge, keine Pflanzenschutzmittel im Sinne des Ausschlusses); bitte prüfen, ob das so in der App bleiben soll.
