#!/bin/bash
# Lädt Tabelle 41241-01-03-4 der Regionaldatenbank (Hektarerträge je Kreis) als Flatfile-CSV über die Weboberfläche,
# ohne Anmeldung. Die REST-Schnittstelle verlangt seit 2025 ein Konto. Große Zeiträume liefern kein Ergebnis,
# deshalb in Blöcken von höchstens 5 Jahren abrufen:
#   for v in 1999 2005 2010 2015 2020; do scripts/regionalstatistik-holen.sh $v $((v+4)) arbeit/rs/e$v.csv; done
# Aufruf: regionalstatistik-holen.sh VON BIS ziel.csv
set -u
U=https://www.regionalstatistik.de/genesis/online
D=$(mktemp -d); J=$D/jar
for i in 1 2 3 4; do curl -s -m 60 -c $J -b $J -L "$U?operation=table&code=41241-01-03-4&bypass=true&levelindex=0&levelid=1" -o $D/t.html; grep -q 'Tabelle abrufen' $D/t.html && break; sleep 5; done
LID=$(grep -o 'name="levelid" value="[0-9]*"' $D/t.html | head -1 | grep -o '[0-9]\{6,\}')
curl -s --retry 4 --retry-all-errors --retry-delay 5 -b $J -c $J -L -m 60 -G --data "operation=abruftabelleBearbeiten&levelindex=0&levelid=$LID&auswahloperation=abruftabelleAuspraegungAuswaehlen&auswahlverzeichnis=ordnungsstruktur&auswahlziel=werteabruf&code=41241-01-03-4&auswahltext=" --data-urlencode 'auspraegungen$$$4=Zeit auswählen' "$U" -o $D/z.html
L1=$(grep -o 'name="levelid" value="[0-9]*"' $D/z.html | head -1 | grep -o '[0-9]\{6,\}')
curl -s --retry 4 --retry-all-errors --retry-delay 5 -b $J -c $J -L -m 120 --data "levelindex=1&levelid=$L1&operation=abruftabelleAuspraegungAuswaehlen&auswahlziel=werteabruf&ziauswahl=zeitspannen&ZI_VON=$1&ZI_BIS=$2&ZI_VON=&ZI_BIS=&ZI_VON=&ZI_BIS=" --data-urlencode "auspraegungenWaehlen=übernehmen" "$U" -o $D/z2.html
L2=$(grep -o 'name="levelid" value="[0-9]*"' $D/z2.html | head -1 | grep -o '[0-9]\{6,\}')
curl -s --retry 4 --retry-all-errors --retry-delay 5 -b $J -c $J -L -m 300 -G --data "operation=abruftabelleBearbeiten&levelindex=0&levelid=$L2&auswahloperation=abruftabelleAuspraegungAuswaehlen&auswahlverzeichnis=ordnungsstruktur&auswahlziel=werteabruf&code=41241-01-03-4&auswahltext=&werteabruf=starten" "$U" -o $D/w.html
DL=$(grep -o 'operation=ergebnistabelleDownload[^"]*option=ffcsv' $D/w.html | head -1 | sed 's/&amp;/\&/g')
if [ -z "$DL" ]; then echo "kein Ergebnis $1-$2: $(grep -o '<title>[^<]*' $D/w.html)"; exit 1; fi
curl -s --retry 4 --retry-all-errors --retry-delay 5 -b $J -c $J -L -m 300 "$U?$DL" -o "$3"; echo "$1-$2 $(wc -l < "$3") Zeilen"
