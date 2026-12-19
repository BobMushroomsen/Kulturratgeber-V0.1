# Geplante Erweiterungen

Notiert am 19.12.2026. Umgesetzt am 19.12.2026 bis auf die BBCH-Abbildungen (siehe Punkt 3). Für alle Punkte gelten weiter die Datenregeln aus der README und aus `OFFENE_FRAGEN.md`: keine erfundenen Werte, jeder Wert mit Quelle und Status „ungeprüft“, ohne Beleg „Keine Angabe“.

## 1. Vorfrucht und Folgefrucht je Kultur

- Jede Kultur bekommt klare Angaben:
  - Was ist eine gute Vorfrucht?
  - Was ist eine gute Folgefrucht?
- Jede Aussage mit Quelle, wie alle anderen Fachwerte.

## 2. Neue Startseite und Kurzübersicht je Kultur

- Eine Startübersicht je Kultur fasst die wichtigsten Informationen knapp zusammen.
- Stichpunkte statt Fließtext, damit auf einen Blick klar ist, was die Pflanze braucht (z. B. Boden, Saatzeit, Saatstärke, N-Bedarf, wichtigste Krankheiten, Ernte).

## 3. Seite „Aktueller Zustand“

Neue Seite zwischen der Auswahl der Kultur und Abschnitt 1. Sie zeigt, wo die Kultur zum heutigen Datum üblicherweise steht.

- **BBCH-Stadium** zum heutigen Datum, z. B. aus den DWD-Zeiträumen abgeleitet.
- **Blattzahl** bzw. eine kurze Beschreibung des Stadiums.
- **Abbildung aus der BBCH-Monografie.** Noch offen: In der App steht ein markierter Platzhalter. Die Abbildungen lädt der Nutzer noch hoch; vor der Verwendung klären, ob die Nutzungsbedingungen der Monografie das erlauben.
- **Nächste Maßnahme**, z. B. Düngung, Pflanzenschutz (ohne Mittel und Aufwandmengen), Hacken, Drillen.
- **Grobes Zeitfenster bis zur Ernte.**
- **Kultur nicht auf dem Feld** (z. B. Zuckerrübe im Winter, nach der Ernte im Herbst und vor der Saat im Frühjahr): BBCH 00 anzeigen, nächste Maßnahme ist das Drillen bzw. die Aussaat.
- Offene Frage: Die DWD-Zeiträume fehlen für Triticale und Ackerbohne. Dort kann der aktuelle Zustand nur angezeigt werden, wenn eine andere Quelle Zeiträume nennt, sonst „Keine Angabe“.

## 4. Jahres-Zeitstrahl

- Ein Zeitstrahl über das Jahr: jeder Monat mit 2 Kacheln, also je etwa 2 Wochen.
- Farbliche Markierungen:
  - Aussaat
  - Ernte
  - dazwischen Maßnahmen wie Düngung, Pflanzenschutz, Hacken
- Das heutige Datum ist auf dem Zeitstrahl markiert.
- Bei Winterkulturen reicht die Kultur über den Jahreswechsel; der Zeitstrahl muss das darstellen können (z. B. ab der Aussaat im Herbst beginnen).

## 5. Schreibweise bei negativen Spannen

- Spannen mit negativen Zahlen mit „bis“ statt Bindestrich schreiben, z. B. „−4 bis −2 °C“ statt „−4–−2 °C“. Das betrifft z. B. die Frostempfindlichkeit.
- Am einfachsten zentral in der Anzeige von Spannen umsetzen, dann gilt es für alle Kulturen.
