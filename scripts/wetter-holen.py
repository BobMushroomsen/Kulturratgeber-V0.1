"""Holt Wetterdaten vom DWD (opendata.dwd.de) und schreibt kleine JSON-Dateien für die App.

Aufruf: python3 scripts/wetter-holen.py public/wetter

Läuft täglich im GitHub-Workflow vor dem Build. Die Dateien werden nicht eingecheckt (.gitignore).
Quellen (alle Deutscher Wetterdienst, Open Data):
  - Tageswerte Klima (KL, recent): Temperatur 2 m, Minimum 5 cm, Niederschlag, Schneehöhe
  - Tageswerte Erdbodentemperatur (EB, recent): Bodentemperatur in 5 cm Tiefe
  - MOSMIX_L (alle Stationen): Vorhersage Nachttiefst 2 m (TN) und 5 cm (TG)
  - Phänologie, Sofortmelder Landwirtschaft: Eintrittsdaten der Phasen in der laufenden Saison
Nur Messwerte und Meldungen werden übernommen; es werden keine eigenen Grenzwerte gesetzt.
"""
import concurrent.futures as cf
import datetime as dt
import io
import json
import math
import os
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

CDC = "https://opendata.dwd.de/climate_environment/CDC"
KL = f"{CDC}/observations_germany/climate/daily/kl/recent"
EB = f"{CDC}/observations_germany/climate/daily/soil_temperature/recent"
PH = f"{CDC}/observations_germany/phenology/immediate_reporters/crops/recent"
MOSMIX = "https://opendata.dwd.de/weather/local_forecasts/mos/MOSMIX_L/all_stations/kml/MOSMIX_L_LATEST.kmz"

TAGE = 14            # Tage Messwerte je Station
BODEN_TAGE = 7
PHAENO_TAGE = 120    # Meldungen der letzten 120 Tage
PHAENO_KM = 50       # Umkreis für phänologische Meldungen
MOSMIX_KM = 30       # Höchstabstand der Vorhersagestation

# Kultur-ID der App -> Datei der Sofortmelder
PHAENO_DATEI = {
    "winterweizen": "Winterweizen", "winterroggen": "Winterroggen", "wintergerste": "Wintergerste",
    "winterraps": "Winterraps", "sommergerste": "Sommergerste", "hafer": "Hafer",
    "mais": "Mais_ohne_Sortenangabe", "kartoffel": "Kartoffel", "zuckerruebe": "Ruebe",
}


def holen(url, versuche=4):
    for i in range(versuche):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if i == versuche - 1:
                raise
            time.sleep(2 ** i)


def text(url):
    return holen(url).decode("latin-1")


def km(a, b, c, d):
    r = math.pi / 180
    x = (d - b) * r * math.cos((a + c) / 2 * r)
    y = (c - a) * r
    return 6371 * math.hypot(x, y)


def zahl(s):
    s = s.strip()
    if s in ("", "-999", "-"):
        return None
    v = float(s)
    return None if v <= -999 else v


def datum(s):
    s = s.strip()
    return f"{s[:4]}-{s[4:6]}-{s[6:8]}"


def stationsliste(url):
    """Feste Spaltenbreiten der DWD-Stationsbeschreibung."""
    zeilen = text(url).splitlines()[2:]
    out = {}
    for z in zeilen:
        t = z.split()
        if len(t) < 8:
            continue
        sid, von, bis, hoehe, lat, lon = t[0], t[1], t[2], t[3], t[4], t[5]
        rest = t[6:]
        if rest[-1] == "Frei":
            rest = rest[:-1]
        # Bundeslandnamen sind ein Wort (mit Bindestrich); Stationsnamen können Leerzeichen enthalten.
        land, name = rest[-1], " ".join(rest[:-1])
        out[sid] = {"id": sid, "name": name, "land": land, "lat": float(lat), "lon": float(lon),
                    "hoehe": int(float(hoehe)), "bis": bis}
    return out


def dateien(url, praefix):
    html = text(url + "/")
    return {m.group(1): m.group(0) for m in re.finditer(praefix + r"(\d{5})_akt\.zip", html)}


def produkt(zipdaten):
    z = zipfile.ZipFile(io.BytesIO(zipdaten))
    name = next(n for n in z.namelist() if n.startswith("produkt_"))
    zeilen = z.read(name).decode("latin-1").splitlines()
    kopf = [k.strip() for k in zeilen[0].split(";")]
    return [dict(zip(kopf, [w.strip() for w in z.split(";")])) for z in zeilen[1:] if z.strip()]


def kl_station(sid, datei):
    zeilen = produkt(holen(f"{KL}/{datei}"))[-TAGE:]
    return [{"d": datum(z["MESS_DATUM"]), "tn": zahl(z["TNK"]), "tm": zahl(z["TMK"]), "tx": zahl(z["TXK"]),
             "tg": zahl(z["TGK"]), "rr": zahl(z["RSK"]), "sh": zahl(z["SHK_TAG"])} for z in zeilen]


def eb_station(sid, datei):
    zeilen = produkt(holen(f"{EB}/{datei}"))[-BODEN_TAGE:]
    return [{"d": datum(z["MESS_DATUM"]), "t5": zahl(z["V_TE005M"])} for z in zeilen]


def mosmix():
    """Nachttiefst (TN, 2 m) und Tiefst 5 cm (TG) je Vorhersagestation; Werte um 06 UTC gelten für die Nacht davor."""
    daten = holen(MOSMIX)
    z = zipfile.ZipFile(io.BytesIO(daten))
    f = z.open(z.namelist()[0])
    K = "{http://www.opengis.net/kml/2.2}"
    D = "{https://opendata.dwd.de/weather/lib/pointforecast_dwd_extension_V1_0.xsd}"
    schritte, stationen, ausgabe = [], [], None
    for _, el in ET.iterparse(f, events=("end",)):
        if el.tag == D + "TimeStep":
            schritte.append(el.text)
        elif el.tag == D + "IssueTime":
            ausgabe = el.text
        elif el.tag == K + "Placemark":
            lon, lat, _h = map(float, el.findtext(f"{K}Point/{K}coordinates").split(","))
            if 47.0 < lat < 55.2 and 5.5 < lon < 15.5:
                werte = {}
                for fc in el.iter(D + "Forecast"):
                    n = fc.get(D + "elementName")
                    if n in ("TN", "TG"):
                        werte[n] = fc.findtext(D + "value").split()
                naechte = []
                for i, t in enumerate(schritte):
                    if t[11:13] != "06":
                        continue
                    tn = werte.get("TN", ["-"] * len(schritte))[i]
                    tg = werte.get("TG", ["-"] * len(schritte))[i]
                    if tn == "-" and tg == "-":
                        continue
                    k = lambda v: None if v == "-" else round(float(v) - 273.15, 1)
                    naechte.append({"d": t[:10], "tn": k(tn), "tg": k(tg)})
                stationen.append({"id": el.findtext(K + "name"), "name": el.findtext(K + "description"),
                                  "lat": lat, "lon": lon, "naechte": naechte[:6]})
            el.clear()
    return ausgabe, stationen


def phaenologie(heute):
    """Meldungen der letzten PHAENO_TAGE Tage je Kultur, mit Stationskoordinaten."""
    st = {}
    for z in text(f"{CDC}/help/PH_Beschreibung_Phaenologie_Stationen_Sofortmelder.txt").splitlines()[1:]:
        t = [w.strip() for w in z.split(";")]
        if len(t) > 4 and t[0].isdigit():
            st[t[0].lstrip("0")] = (float(t[2]), float(t[3]))
    phasen = {}
    for z in text(f"{PH}/PH_Beschreibung_Phasendefinition_Sofortmelder_Landwirtschaft_Kulturpflanze.txt").splitlines()[1:]:
        t = [w.strip() for w in z.split(";")]
        if len(t) > 5 and t[0].isdigit():
            phasen[(t[0], t[2])] = (t[3], t[5] or None)
    allg = {}
    for z in text(f"{CDC}/help/PH_Beschreibung_Phase.txt").splitlines()[1:]:
        t = [w.strip() for w in z.split(";")]
        if len(t) > 1 and t[0].isdigit():
            allg[t[0]] = t[1]
    grenze = (heute - dt.timedelta(days=PHAENO_TAGE)).strftime("%Y%m%d")
    out = {}
    for kid, datei in PHAENO_DATEI.items():
        meld = []
        for z in text(f"{PH}/PH_Sofortmelder_Landwirtschaft_Kulturpflanze_{datei}_akt.txt").splitlines()[1:]:
            t = [w.strip() for w in z.split(";")]
            if len(t) < 6 or not t[0].isdigit() or t[5] < grenze:
                continue
            ort = st.get(t[0].lstrip("0"))
            if not ort:
                continue
            name, bbch = phasen.get((t[3], t[4]), (allg.get(t[4], f"Phase {t[4]}"), None))
            meld.append({"lat": ort[0], "lon": ort[1], "phase": t[4], "name": name, "bbch": bbch, "d": datum(t[5])})
        out[kid] = meld
    return out


def zusammenfassen(meldungen, lat, lon):
    je = {}
    for m in meldungen:
        e = km(lat, lon, m["lat"], m["lon"])
        if e > PHAENO_KM:
            continue
        je.setdefault(m["phase"], {"name": m["name"], "bbch": m["bbch"], "daten": []})["daten"].append(m["d"])
    out = []
    for p in je.values():
        d = sorted(p["daten"])
        out.append({"phase": p["name"], "bbch": p["bbch"], "anzahl": len(d), "erste": d[0], "median": d[len(d) // 2], "letzte": d[-1]})
    return sorted(out, key=lambda x: x["median"])


def main(ziel):
    heute = dt.date.today()
    os.makedirs(f"{ziel}/s", exist_ok=True)
    fehler = []
    kl_meta = stationsliste(f"{KL}/KL_Tageswerte_Beschreibung_Stationen.txt")
    kl_dat = dateien(KL, "tageswerte_KL_")
    try:
        eb_dat = dateien(EB, "tageswerte_EB_")
    except Exception as e:
        eb_dat, _ = {}, fehler.append(f"Erdbodentemperatur: {e}")
    grenze = (heute - dt.timedelta(days=10)).strftime("%Y%m%d")
    aktiv = [s for sid, s in kl_meta.items() if sid in kl_dat and s["bis"] >= grenze]

    def je_station(s):
        r = {"kl": kl_station(s["id"], kl_dat[s["id"]])}
        if s["id"] in eb_dat:
            try:
                r["eb"] = eb_station(s["id"], eb_dat[s["id"]])
            except Exception:
                pass
        return s["id"], r

    werte = {}
    with cf.ThreadPoolExecutor(8) as ex:
        for fut in cf.as_completed([ex.submit(je_station, s) for s in aktiv]):
            try:
                sid, r = fut.result()
                werte[sid] = r
            except Exception as e:
                fehler.append(f"Station: {e}")

    try:
        mos_zeit, mos = mosmix()
    except Exception as e:
        mos_zeit, mos = None, []
        fehler.append(f"MOSMIX: {e}")
    try:
        ph = phaenologie(heute)
    except Exception as e:
        ph = {}
        fehler.append(f"Phänologie: {e}")

    index = []
    for s in sorted(aktiv, key=lambda s: (s["land"], s["name"])):
        if s["id"] not in werte:
            continue
        w = werte[s["id"]]
        nah = min(mos, key=lambda m: km(s["lat"], s["lon"], m["lat"], m["lon"]), default=None)
        vorhersage = None
        if nah and km(s["lat"], s["lon"], nah["lat"], nah["lon"]) <= MOSMIX_KM:
            vorhersage = {"station": nah["name"], "km": round(km(s["lat"], s["lon"], nah["lat"], nah["lon"]), 1),
                          "ausgabe": mos_zeit, "naechte": nah["naechte"]}
        datei = {"id": s["id"], "name": s["name"], "land": s["land"], "hoehe": s["hoehe"],
                 "tage": w["kl"], "boden": w.get("eb"), "vorhersage": vorhersage,
                 "phaenologie": {k: zusammenfassen(v, s["lat"], s["lon"]) for k, v in ph.items()}}
        with open(f"{ziel}/s/{s['id']}.json", "w") as f:
            json.dump(datei, f, ensure_ascii=False, separators=(",", ":"))
        index.append({"id": s["id"], "name": s["name"], "land": s["land"], "lat": s["lat"], "lon": s["lon"],
                      "hoehe": s["hoehe"], "boden": bool(w.get("eb"))})
    meta = {"abgerufen": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
            "phaenoTage": PHAENO_TAGE, "phaenoKm": PHAENO_KM, "mosmixKm": MOSMIX_KM,
            "stationen": index, "fehler": fehler[:20]}
    with open(f"{ziel}/index.json", "w") as f:
        json.dump(meta, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(index)} Stationen, {sum(1 for s in index if s['boden'])} mit Bodentemperatur, "
          f"{len(mos)} Vorhersagestationen, {len(fehler)} Fehler")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "public/wetter")
