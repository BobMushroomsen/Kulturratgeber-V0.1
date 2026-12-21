# Kultur-Steckbriefe

Ratgeber für Ackerkulturen in Deutschland. Pro Kultur stehen die wichtigsten Anbaudaten in sieben Abschnitten, jeder Wert mit Quelle, Fundstelle, Region, Stand und Prüfstatus. Die Quellen stehen nicht bei jedem Wert, sondern öffnen sich über den Knopf „Quellen“ neben der Überschrift jeder Infokarte (`KartenKopf` in `src/components/Fachwert.tsx`). Die App ist fürs Handy gestaltet, läuft ohne Backend und funktioniert nach dem ersten Aufruf auch offline.

**Stand:** Elf Kulturen mit allen sieben Abschnitten: Winterweizen, Winterraps, Mais, Winterroggen, Kartoffel, Zuckerrübe, Wintergerste, Sommergerste, Hafer, Wintertriticale und Ackerbohne. Alle Werte sind seit dem 19.12.2026 vom Nutzer als „geprüft“ freigegeben; offene Punkte stehen in `OFFENE_FRAGEN.md`.

Dazu kommt der Reiter **Ertrag**: eine Ertragsschätzung für Winterweizen je Kreis in 13 Bundesländern (Lernmodell, siehe unten).

Nicht enthalten: Login, Pflanzenschutzmittel und Aufwandmengen.

## Starten

Voraussetzung: Node.js 20 oder neuer.

```bash
npm install
npm run dev          # Entwicklungsserver, Adresse steht in der Ausgabe
```

Weitere Befehle:

| Befehl | Was er tut |
|---|---|
| `npm run build` | Typprüfung und fertige App in `dist/` |
| `npm run preview` | Gebaute App lokal ansehen (http://localhost:4173) |
| `npm run typecheck` | Nur Typprüfung |
| `npm test` | Prüft alle Datendateien gegen das Schema und die Quellenpflicht |
| `npm run test:mobil` | Nach `npm run build`: prüft alle Seiten bei 375 px Breite auf seitliches Scrollen (braucht Playwright mit Chromium) |
| `npm run pruefliste` | Schreibt `PRUEFLISTE.md` mit allen Werten und Quellen |

## Aufbau

```
data/                 Inhalte – eine JSON-Datei pro Kultur, dazu quellen.json
  quellen.json        alle Quellen (Titel, Herausgeber, URL)
  winterweizen.json
  winterraps.json     (in Vorbereitung)
  mais.json           (in Vorbereitung)
src/schema.ts         Zod-Schema für alle Datendateien
src/daten.ts          lädt und prüft alle Dateien aus data/ automatisch
src/seiten/           Startseite, Kulturseite, Übersicht (aktueller Zustand, Jahreslauf, Kurzübersicht), Quellen, Info
src/jahreslauf.ts     liest die DWD-Zeiträume der BBCH-Stadien und leitet Zustand und Zeitstrahl ab
src/components/       Anzeige von Werten, Angaben, Abschnitten
tests/                Vitest-Tests
scripts/              375-px-Prüfung, Prüflisten-Erzeugung, Generatoren der Kulturdateien
OFFENE_FRAGEN.md      Werte ohne belegte Quelle und offene Punkte
PRUEFLISTE.md         erzeugte Liste aller Werte zum Abhaken
```

## Übersicht je Kultur

Nach der Auswahl einer Kultur erscheint zuerst die Übersicht (Schritt 00), danach die sieben Abschnitte:

- **Aktueller Zustand:** übliches BBCH-Stadium zum heutigen Datum, Beschreibung des Stadiums, Maßnahmen jetzt und danach, Zeit bis zur Ernte. Grundlage sind nur die DWD-Mediane (`Phase (BBCH 00): Median TT.MM.; mittlere Hälfte der Meldungen TT.MM.–TT.MM.`). Liegt das Datum zwischen Ernte und Aussaat, zeigt die Seite BBCH 00 und die Aussaat als nächsten Schritt. Ohne DWD-Zeiträume steht dort „Keine Angabe“.
- **Jahreslauf:** 12 Monate mit je zwei Kacheln (1.–15. und 16.–Monatsende); Aussaat, Feldzeit, Ernte, beobachtete Schritte mit Maßnahmen und heute sind markiert.
- **Auf einen Blick:** Vorfrucht, Folgefrucht, Saatzeit, Saatstärke, Saattiefe, N-Bedarfswert, Krankheiten und Schädlinge als Stichpunkte, jeweils mit Region, Herausgeber und Prüfstatus.

## Eine Kultur hinzufügen

Es ist kein Code nötig. Jede JSON-Datei in `data/` (außer `quellen.json`) wird automatisch als Kultur geladen.

1. **Datei anlegen**, z. B. `data/wintergerste.json`. Der Dateiname muss der `id` entsprechen.
   Für den Anfang genügt:

   ```json
   { "id": "wintergerste", "name": "Wintergerste", "lateinisch": "Hordeum vulgare", "reihenfolge": 4, "bearbeitung": "in Vorbereitung" }
   ```

   Die Kultur erscheint dann auf der Startseite als „in Vorbereitung“.

2. **Inhalte ergänzen:** `bearbeitung` auf `"in Arbeit"` setzen und ein Objekt `abschnitte` mit allen sieben Abschnitten anlegen. Am einfachsten `data/winterweizen.json` kopieren und die Werte ersetzen. Die sieben Abschnitte heißen:
   `standortFruchtfolge`, `bodenbearbeitung`, `aussaat`, `naehrstoffe`, `bbch`, `krankheitenSchaedlinge`, `ernteQualitaet`.

   Im Abschnitt `standortFruchtfolge` stehen `vorfrucht` und `folgefrucht`, jeweils mit den Listen `geeignet` und `ungeeignet`. Jeder Eintrag ist ein Fachwert, dessen Text nur Kulturen nennt (z. B. „Winterweizen“ oder „Silomais, Körnermais/CCM“); ein Grund steht höchstens als `bezeichnung`. Sie erscheinen in der Übersicht und oben in Abschnitt 1.

   Einfacher: die Kultur als Spalte in `vorlage/Kultur-Steckbriefe_Daten.xlsx` ergänzen und importieren (siehe „Excel-Daten“).

3. **Neue Quellen** in `data/quellen.json` eintragen und in den Werten über ihre `id` verweisen.

4. **Prüfen:** `npm test`. Fehler nennen Datei und Feld, z. B. `naehrstoffe.angaben.0.werte.0.stand: Stand muss JJJJ, JJJJ-MM oder JJJJ-MM-TT sein`. Auch die laufende App zeigt Datenfehler oben rot an.

5. `npm run pruefliste` ausführen und die Werte fachlich prüfen.

### Generator-Skripte (nur noch Archiv)

Die Kulturdateien wurden ursprünglich aus Python-Skripten erzeugt. **Seit dem Excel-Import (12/2026) ist die Excel-Datei die Datengrundlage**; die Skripte erzeugen das alte Format und würden den Import überschreiben. Nicht mehr ausführen, sie bleiben nur zur Nachvollziehbarkeit:

| Kultur | Skript |
|---|---|
| Winterweizen | `python3 scripts/winterweizen-erzeugen.py data/quellen.json data/winterweizen.json` |
| Winterraps | `python3 scripts/winterraps-erzeugen.py data/quellen.json data/winterraps.json` |
| Mais | `python3 scripts/mais-erzeugen.py data/quellen.json data/mais.json` |
| Winterroggen | `python3 scripts/winterroggen-erzeugen.py data/quellen.json data/winterroggen.json` |
| Kartoffel | `python3 scripts/kartoffel-erzeugen.py data/quellen.json data/kartoffel.json` |
| Zuckerrübe | `python3 scripts/zuckerruebe-erzeugen.py data/quellen.json data/zuckerruebe.json` |
| Wintergerste | `python3 scripts/wintergerste-erzeugen.py data/quellen.json data/wintergerste.json` |
| Sommergerste | `python3 scripts/sommergerste-erzeugen.py data/quellen.json data/sommergerste.json` |
| Hafer | `python3 scripts/hafer-erzeugen.py data/quellen.json data/hafer.json` |
| Wintertriticale | `python3 scripts/wintertriticale-erzeugen.py data/quellen.json data/wintertriticale.json` |
| Ackerbohne | `python3 scripts/ackerbohne-erzeugen.py data/quellen.json data/ackerbohne.json` |

Gemeinsame Hilfen liegen in `scripts/steckbrief_hilfen.py`. Wer eine Datei von Hand ändert (z. B. einen Wert auf „geprüft“ setzt), sollte das Skript dieser Kultur danach nicht mehr ausführen oder die Änderung auch im Skript nachtragen – sonst wird sie überschrieben.

### Ein Fachwert

Jede fachliche Angabe, ob Zahl oder Aussage, ist ein Fachwert mit allen Pflichtfeldern:

```json
{
  "id": "ww.n.bedarf.ab",
  "bezeichnung": "Qualitätsgruppe A, B",
  "wert": { "typ": "zahl", "zahl": 230 },
  "einheit": "kg N/ha",
  "region": "DE",
  "quelle": "duev",
  "fundstelle": "Anlage 4, Tabelle 2",
  "url": "https://www.gesetze-im-internet.de/d_v_2017/anlage_4.html",
  "stand": "2024-12-11",
  "status": "ungeprüft",
  "hinweis": "Ausgangswert bei einem Ertragsniveau von 80 dt/ha – keine Düngeempfehlung."
}
```

| Feld | Bedeutung |
|---|---|
| `id` | eindeutig innerhalb der Kultur, z. B. `ww.aussaat.saattiefe.sh` |
| `wert.typ` | `zahl`, `spanne` (`von`, `bis`), `text`, `keineAngabe` (`grund`) oder `platzhalter` (`geplant`, nur beim Aufbau) |
| `einheit` | Pflicht bei Zahl und Spanne, sonst `null` |
| `region` | `DE`, Länderkürzel (`BW`, `BY`, … `TH`) oder `INT` für internationale Quellen |
| `quelle` | `id` aus `quellen.json` |
| `fundstelle` | genaue Stelle in der Quelle (Tabelle, Seite, Kapitel) |
| `url` | Link zur Quelle oder zur Fundstelle |
| `stand` | Stand der Quelle als `JJJJ`, `JJJJ-MM` oder `JJJJ-MM-TT`. `offen` ist nur bei Platzhaltern erlaubt |
| `status` | `ungeprüft` oder `geprüft` |

Regeln für die Daten:

- Keine Werte ohne Quelle. Findet sich keine belegte Angabe, ist der Wert `{ "typ": "keineAngabe", "grund": "…" }` und kommt in `OFFENE_FRAGEN.md`.
- Neue Werte sind immer `ungeprüft`. Auf `geprüft` setzt nur die fachlich verantwortliche Person. Die Generatoren in `scripts/` erzeugen seit der Freigabe vom 19.12.2026 `geprüft`; für eine neue Kultur `status` in `steckbrief_hilfen.py` vorher wieder auf `ungeprüft` stellen.
- Widersprechen sich Quellen oder unterscheiden sich Regionen, kommen mehrere Fachwerte in dieselbe Angabe (`werte: [...]`). Die App zeigt sie nebeneinander mit Region.
- Den N-Bedarfswert immer als Ausgangswert kennzeichnen; das Schema verlangt das im Feld `nBedarf.hinweis`.
- Texte selbst formulieren, keine Passagen, Bilder oder ganzen Tabellen kopieren.

## Wetter (DWD)

`scripts/wetter-holen.py` holt die Wetterdaten vom Deutschen Wetterdienst (opendata.dwd.de) und schreibt sie nach `public/wetter/`:
`index.json` (Stationsliste) und `s/<Station>.json` (letzte 14 Tage, Bodentemperatur 5 cm, Vorhersage der Nachttiefstwerte aus MOSMIX,
phänologische Sofortmeldungen im Umkreis von 50 km aus den letzten 120 Tagen). Nur Python-Standardbibliothek, Laufzeit etwa 1,5 Minuten.

- Der Workflow ruft das Skript bei jedem Push und zweimal täglich (05:47 und 17:47 UTC) vor dem Build auf. Die Dateien werden nicht
  eingecheckt (`.gitignore`). Schlägt der Abruf fehl, wird trotzdem veröffentlicht; die App zeigt dann „nicht verfügbar“.
- Lokal: `python3 scripts/wetter-holen.py public/wetter`, danach `npm run dev`.
- Welche Steckbrief-Werte zum Vergleich dienen (Frostgrenzen, Bodentemperaturen), steht in `WETTERBEZUG` in `src/wetter.ts`.
  Es sind nur Verweise auf vorhandene Fachwerte mit Zahl oder Spanne in °C; ein Test prüft das.
- Die App speichert die Wetterdateien nicht vorab für offline, sondern beim Abruf; ohne Netz gilt der zuletzt geladene Stand.

## Veröffentlichen (GitHub Pages)

Der Workflow `.github/workflows/pages.yml` prüft bei jedem Push (Typen, Tests, Build, 375-px-Test) und veröffentlicht `main` auf GitHub Pages. Einmalig im Repository unter *Settings → Pages → Source* „GitHub Actions“ wählen. Bei privaten Repositories ist GitHub Pages nur mit einem kostenpflichtigen GitHub-Plan verfügbar.

Die App nutzt relative Pfade und Hash-Adressen (`#/kultur/winterweizen/bbch`) und läuft daher unter jedem Unterpfad.

## App-Symbol

Die Vorlagen liegen in `icons-quelle/` (normal und „maskable“ mit Schutzrand für runde Android-Symbole). Nach einer Änderung die PNG-Dateien in `public/` neu erzeugen: `node scripts/icons.cjs` (braucht Playwright mit Chromium).

## Darstellung

Standard ist das dunkle Design; über den Sonne/Mond-Knopf oben rechts lässt sich auf Hell umstellen. Die Wahl und die Region werden auf dem Gerät gespeichert. Schriften sind eingebunden, es werden keine externen Schriftdienste aufgerufen.

## Ertragsberechnung (Reiter „Ertrag“)

**Navigation:** Hat eine Kultur eine Ertragsprognose (Liste `ERTRAGSPROGNOSEN` in `src/ertrag-liste.ts`), führt die Kachel auf der Startseite zuerst zu einer Auswahl mit zwei großen Kacheln: oben **Steckbrief** (Kulturführung, `#/kultur/<id>/uebersicht`), unten **Ertragsprognose** (`#/kultur/<id>/ertrag`). Kulturen ohne Prognose öffnen direkt den Steckbrief. Die Info-Seite ist über die Fußzeile der Startseite erreichbar.


Schätzt den Winterweizenertrag für einen Kreis und ein Erntejahr. Zuerst wird das Bundesland gewählt, dann der Kreis. Die Seite und die Kreisdaten werden erst beim Öffnen geladen. Ackerzahl, Wetter, Sorte und Düngung sind freiwillig: Was fehlt, ersetzt das Modell durch den Normalwert des Kreises und macht das 80-%-Band entsprechend breiter.

- `src/ertrag.ts` rechnet, `data/ertragsmodelle/winterweizen-hessen.json` enthält Modellparameter, Kreiserträge und Wettermerkmale je Kreis und Jahr (unverändert aus dem Artefakt „Weizen-Ertragsschätzer Hessen“, mit Quellen, Stand und Status „ungeprüft“), `src/seiten/Ertrag.tsx` ist die Seite, `tests/ertrag.test.ts` prüft die Rechnung, auch gegen fünf Ergebnisse des Original-Artefakts. Die Winterweizen-Übersicht verlinkt auf den Reiter.
- **Zwei Modelle:** Für die 18 hessischen Landkreise gilt das Original-Modell des Nutzers. Für alle übrigen 328 Kreise gilt `data/ertragsmodelle/winterweizen-deutschland.json`: gleiche Methode, neu geschätzt über alle Kreise mit mindestens 8 Ertragsjahren 2005–2025 (6.477 Kreisjahre). Fehler bei weggelassenen Jahren: 7,4 dt/ha mit, 7,8 dt/ha ohne Wetter; je Bundesland zwischen 5,8 (Hessen) und 8,6 dt/ha, die App rechnet mit dem Wert des Bundeslands. Ohne Kreisdaten: Berlin, Hamburg, Bremen und einzelne kreisfreie Städte.
- **Bundesweites Modell neu erzeugen:** `scripts/ertragsmodell-deutschland.py` (Ablauf im Kopf der Datei). Erträge: Regionaldatenbank Tabelle 41241-01-03-4, abgerufen mit `scripts/regionalstatistik-holen.sh` über die Weboberfläche (die REST-Schnittstelle verlangt ein Konto). Kreise und Kreismittelpunkte: Destatis-Gemeindeverzeichnis 31.12.2025. Wetter: DWD-Tageswerte KL (Temperatur, Schnee, Regen), Mittel der Stationen bis 30 km um den Kreismittelpunkt. Das Modell hat einen eigenen Trend je Kreis und Regen April–Juni mit Optimum. Der Unterbefehl `boden` holt die DWD-Bodenfeuchte (AMBAV); `modell` vergleicht damit mehrere Varianten und schreibt das Ergebnis nach `vergleich`, nimmt sie aber nicht in die Formel, solange sie den Prüffehler nicht senkt. Der Prüfstatus bleibt beim Neuerzeugen erhalten.
- Hessen-Grundmodell: Panelregression über 18 Landkreise, 2005–2025 ohne 2009 (Erträge: Hessisches Statistisches Landesamt; Wetter: DWD-Tageswerte, je Kreis zwei Stationen). Merkmale: Trend, kältester Wintertag, Kahlfrost-Tage ohne Schneedecke, Mitteltemperatur Mai–Juni. Fehler bei weggelassenen Jahren: 5,3 dt/ha mit, 6,4 dt/ha ohne Wetter.
- Bausteine: Boden +0,27 dt/ha je Bodenpunkt gegenüber dem Kreis-Vergleichswert; Düngung −2,5 dt/ha je 30 kg N/ha unter Bedarf (LfL Bayern, Versuchsserie 103); Sorte als Prozentfaktor.
- Als Annahmen gekennzeichnet, nicht aus Daten geschätzt: Streuung zwischen Feldern ±4 dt/ha, Ackerzahl im Kreis ±10 Punkte, Sorten ±4 %.

### Winterroggen, Silomais, Zuckerrübe (seit 21.12.2026)

- **Navigation:** Eine Kultur kann mehrere Prognosen haben (`ERTRAGSPROGNOSEN` ist eine Liste je Kultur). Mais zeigt zwei Kacheln: **Silomais** (`#/kultur/mais/ertrag/silomais`) und **Körnermais** als gesperrte Kachel, weil die Regionalstatistik keine Körnermais-Erträge je Kreis enthält.
- **Rechnung:** `src/ertrag-kulturen.ts`, Seite `src/seiten/ErtragKultur.tsx`, Tests `tests/ertrag-kulturen.test.ts`. Jede Modelldatei (`data/ertragsmodelle/<modell>-deutschland.json`) wird erst beim Öffnen ihrer Seite geladen. Die Merkmale stehen in der Datei (`modell.merkmale`), die Seite baut die Eingabefelder daraus.
- **Ergebnis ist der Kreisdurchschnitt.** Boden, Sorte und Düngung gehen nicht ein, weil für diese Kulturen keine belegten Zu- und Abschläge vorliegen.
- **Neu erzeugen:** `scripts/ertragsmodell-kulturen.py` (Ablauf im Kopf der Datei). Gleiche Kreis- und Stationsdaten wie beim Weizen; der Unterbefehl `dwd` in `scripts/ertragsmodell-deutschland.py` speichert dafür zusätzlich die Tageshöchsttemperatur (TXK).

| Modell | Wettermerkmale | Kreise | Fehler¹ mit / ohne Wetter | Prognose 2019–2025² mit / ohne Wetter |
|---|---|---|---|---|
| Winterroggen | kältester Wintertag, Temperatur Mai–Juni, Regen April–Juni (Optimum) | 280 | 8,4 / 8,4 dt/ha | 8,0 / 8,2 dt/ha |
| Silomais | Hitzetage (≥ 30 °C) Juni–September, Regen Juni–Juli (Optimum) | 318 | 45 / 61 dt/ha | 47 / 65 dt/ha |
| Zuckerrübe | Temperatur Juni–August, Regen Juni–August (Optimum) | 242 | 70 / 86 dt/ha | 83 / 91 dt/ha |

¹ jedes Jahr weggelassen und vorhergesagt. ² nur aus früheren Jahren vorhergesagt. Beim Roggen bringt das Wetter kaum etwas; Niveau und Trend des Kreises tragen die Schätzung.

## Excel-Daten

`vorlage/Kultur-Steckbriefe_Daten.xlsx` ist die Datengrundlage für die Abschnitte Standort und Fruchtfolge, Bodenbearbeitung, Aussaat, Nährstoffe, die Maßnahmen je BBCH-Makrostadium sowie Ernte und Qualität: alle Kulturen als Spalten, einheitliche Merkmale als Zeilen, Angaben als kurze Stichpunkte.

- **Werte:** je Zeile `Region (Bezeichnung): Wert`, z. B. `DE (Saattiefe): 2–4 cm`. Vor- und Folgefrucht gelten bundesweit, daher ohne Regionskürzel und nur Kulturen: `Silomais, Körnermais/CCM` oder mit Grund `Halmbruch: Weizen, Triticale`; der Beleg dazu ohne Kürzel.
- **Belege:** gleiche Zeilenfolge, `Region: quellen-id · Fundstelle · Stand MM/JJJJ`.
- **IDs** (ausgeblendet): verbindet jede Zeile mit ihrem Wert in der App. Neue Zeilen brauchen keine ID; der Import vergibt eine und trägt sie ein.
- **Quellen:** neue Quellen unten anfügen; ohne öffentliche Adresse bei URL „Keine Angabe“ eintragen.

Einlesen:

```bash
python3 -I scripts/excel-import.py vorlage/Kultur-Steckbriefe_Daten.xlsx data
npm test && npm run pruefliste
```

Bekannte Zeilen behalten ihren Prüfstatus aus `data/*.json`; neue Zeilen sind „ungeprüft“. Zahlen mit bekannter Einheit (z. B. `2–4 cm`) werden als Zahl gelesen. Name, BBCH-Stadien mit Zeiträumen, Krankheiten/Schädlinge und Beispielsorten kommen weiterhin aus `data/*.json`.

Die Excel-Datei neu aus den App-Daten aufbauen (verliert eigene Zusatzblätter): `python3 -I scripts/excel-vorlage.py data vorlage/Kultur-Steckbriefe_Daten.xlsx`.
