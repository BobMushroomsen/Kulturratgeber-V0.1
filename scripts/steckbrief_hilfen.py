"""Gemeinsame Hilfen für die Generatoren der Kulturdateien (Winterraps, Mais).

Alle Werte werden als "ungeprüft" erzeugt; nur die Nutzerin/der Nutzer setzt "geprüft".
"""
import json

ABRUF = "2026-12"  # Abrufdatum für Webseiten ohne eigenes Datum
HW_ABRUF = "Stand = Abrufdatum; die Seite nennt kein eigenes Datum."

T = lambda s: {"typ": "text", "text": s}
Z = lambda z: {"typ": "zahl", "zahl": z}
S = lambda a, b: {"typ": "spanne", "von": a, "bis": b}
KA = lambda g: {"typ": "keineAngabe", "grund": g}


class Kultur:
    def __init__(self, quellen_datei, praefix, stand):
        self.Q = {q["id"]: q for q in json.load(open(quellen_datei, encoding="utf-8"))}
        self.P = praefix
        self.STAND = stand

    def fw(self, id, bez, wert, quelle, fund, einheit=None, region="DE", hinweis=None, url=None, stand=None):
        st = stand or self.STAND.get(quelle, ABRUF)
        d = {"id": f"{self.P}.{id}", "bezeichnung": bez, "wert": wert, "einheit": einheit, "region": region,
             "quelle": quelle, "fundstelle": fund, "url": url or self.Q[quelle]["url"], "stand": st,
             "status": "ungeprüft"}
        h = hinweis
        if st == ABRUF and not stand:
            h = (h + " " if h else "") + HW_ABRUF
        if h:
            d["hinweis"] = h
        return d

    def ang(self, id, thema, *werte):
        return {"id": f"{self.P}.{id}", "thema": thema, "werte": list(werte)}

    def eppo(self, code, name, ks_id):
        return self.fw(f"ks.{ks_id}.erreger", "Erreger (wissenschaftlicher Name)", T(name), "eppo-gd",
                       f"Taxon {code}", region="INT", url=f"https://gd.eppo.int/taxon/{code}")

    def dwd(self, quelle, kultur, id, phase, bbch, med, q1, q3):
        ende = "" if str(q3).endswith(".") else "."
        text = (f"{phase} (BBCH {bbch}): Median {med}; mittlere Hälfte der Meldungen {q1}–{q3}{ende}" if bbch
                else f"{phase}: Median {med}; mittlere Hälfte der Meldungen {q1}–{q3}{ende}")
        return self.fw(f"bbch.{id}.zeitraum", f"Beobachteter Zeitraum: {phase}", T(text), quelle,
                       f"Jahresmelder {kultur}, Phase {phase}",
                       hinweis="Deutschlandweite DWD-Meldungen 2015–2024, eigene Auswertung. Regional und je Jahr verschieden.")

    def keinz(self, quelle, kultur, id, grund):
        return self.fw(f"bbch.{id}.zeitraum", "Beobachteter Zeitraum", KA(grund), quelle, f"Jahresmelder {kultur}")

    def ks(self, id, name, art, erreger, quelle, fund, erkennung, zeitraum, vorbeugung, region="BY"):
        """vorbeugung: Liste aus Texten oder fertigen Fachwerten."""
        vb = []
        for i, v in enumerate(vorbeugung):
            vb.append(v if isinstance(v, dict) else
                      self.fw(f"ks.{id}.vorbeugung.{i+1}", "Vorbeugung", T(v), quelle, fund, region=region))
        return {"id": id, "name": name, "art": art, "erreger": erreger,
                "erkennung": self.fw(f"ks.{id}.erkennung", "Erkennungsmerkmale", T(erkennung), quelle, fund, region=region),
                "zeitraum": self.fw(f"ks.{id}.zeitraum", "Zeitraum und Befallsbedingungen", T(zeitraum), quelle, fund, region=region),
                "vorbeugung": vb}

    def schreiben(self, kultur, ziel):
        with open(ziel, "w", encoding="utf-8") as f:
            json.dump(kultur, f, ensure_ascii=False, indent=2)
            f.write("\n")
