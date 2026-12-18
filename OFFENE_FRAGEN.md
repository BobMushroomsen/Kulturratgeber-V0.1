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
