/**
 * Zeichnungen aus dem Grafikteil der BBCH-Monografie (Meier 2018, Julius Kühn-Institut), Lizenz CC BY 4.0.
 * Ausgeschnitten mit scripts/bbch-abbildungen.py aus der vom Nutzer bereitgestellten Datei; Dateien in public/bbch/.
 */
export interface Abbildung {
  code: string;
  datei: string;
  seite: number;
}

export interface AbbildungsGruppe {
  name: string;
  abbildungen: Abbildung[];
}

export const LIZENZ = { name: 'CC BY 4.0', url: 'https://creativecommons.org/licenses/by/4.0/deed.de' };

export const GRUPPEN: Record<string, AbbildungsGruppe> = {
  "getreide": {
    "name": "Getreide (allgemeines Schema für Weizen, Gerste, Roggen und Hafer)",
    "abbildungen": [
      {
        "code": "09",
        "datei": "bbch/getreide-09.png",
        "seite": 155
      },
      {
        "code": "10",
        "datei": "bbch/getreide-10.png",
        "seite": 155
      },
      {
        "code": "11",
        "datei": "bbch/getreide-11.png",
        "seite": 155
      },
      {
        "code": "12",
        "datei": "bbch/getreide-12.png",
        "seite": 155
      },
      {
        "code": "13",
        "datei": "bbch/getreide-13.png",
        "seite": 156
      },
      {
        "code": "21",
        "datei": "bbch/getreide-21.png",
        "seite": 156
      },
      {
        "code": "23",
        "datei": "bbch/getreide-23.png",
        "seite": 156
      },
      {
        "code": "30",
        "datei": "bbch/getreide-30.png",
        "seite": 157
      },
      {
        "code": "31",
        "datei": "bbch/getreide-31.png",
        "seite": 157
      },
      {
        "code": "32",
        "datei": "bbch/getreide-32.png",
        "seite": 157
      },
      {
        "code": "37",
        "datei": "bbch/getreide-37.png",
        "seite": 157
      },
      {
        "code": "39",
        "datei": "bbch/getreide-39.png",
        "seite": 157
      },
      {
        "code": "47",
        "datei": "bbch/getreide-47.png",
        "seite": 158
      },
      {
        "code": "51",
        "datei": "bbch/getreide-51.png",
        "seite": 158
      },
      {
        "code": "59",
        "datei": "bbch/getreide-59.png",
        "seite": 158
      },
      {
        "code": "65",
        "datei": "bbch/getreide-65.png",
        "seite": 158
      },
      {
        "code": "73",
        "datei": "bbch/getreide-73.png",
        "seite": 158
      }
    ]
  },
  "mais": {
    "name": "Mais",
    "abbildungen": [
      {
        "code": "10",
        "datei": "bbch/mais-10.png",
        "seite": 164
      },
      {
        "code": "12",
        "datei": "bbch/mais-12.png",
        "seite": 164
      },
      {
        "code": "16",
        "datei": "bbch/mais-16.png",
        "seite": 164
      },
      {
        "code": "31",
        "datei": "bbch/mais-31.png",
        "seite": 164
      },
      {
        "code": "53",
        "datei": "bbch/mais-53.png",
        "seite": 164
      },
      {
        "code": "61",
        "datei": "bbch/mais-61.png",
        "seite": 164
      },
      {
        "code": "63",
        "datei": "bbch/mais-63.png",
        "seite": 164
      },
      {
        "code": "69",
        "datei": "bbch/mais-69.png",
        "seite": 164
      }
    ]
  },
  "raps": {
    "name": "Raps",
    "abbildungen": [
      {
        "code": "10",
        "datei": "bbch/raps-10.png",
        "seite": 165
      },
      {
        "code": "11",
        "datei": "bbch/raps-11.png",
        "seite": 165
      },
      {
        "code": "13",
        "datei": "bbch/raps-13.png",
        "seite": 165
      },
      {
        "code": "18",
        "datei": "bbch/raps-18.png",
        "seite": 165
      },
      {
        "code": "32",
        "datei": "bbch/raps-32.png",
        "seite": 165
      },
      {
        "code": "51",
        "datei": "bbch/raps-51.png",
        "seite": 165
      },
      {
        "code": "61",
        "datei": "bbch/raps-61.png",
        "seite": 165
      },
      {
        "code": "69",
        "datei": "bbch/raps-69.png",
        "seite": 165
      },
      {
        "code": "79",
        "datei": "bbch/raps-79.png",
        "seite": 165
      },
      {
        "code": "89",
        "datei": "bbch/raps-89.png",
        "seite": 165
      }
    ]
  },
  "faba": {
    "name": "Faba-Bohne (Ackerbohne)",
    "abbildungen": [
      {
        "code": "09",
        "datei": "bbch/faba-09.png",
        "seite": 166
      },
      {
        "code": "10",
        "datei": "bbch/faba-10.png",
        "seite": 166
      },
      {
        "code": "11",
        "datei": "bbch/faba-11.png",
        "seite": 166
      },
      {
        "code": "15",
        "datei": "bbch/faba-15.png",
        "seite": 166
      },
      {
        "code": "51",
        "datei": "bbch/faba-51.png",
        "seite": 166
      },
      {
        "code": "61",
        "datei": "bbch/faba-61.png",
        "seite": 166
      },
      {
        "code": "71",
        "datei": "bbch/faba-71.png",
        "seite": 166
      },
      {
        "code": "89",
        "datei": "bbch/faba-89.png",
        "seite": 166
      }
    ]
  },
  "beta": {
    "name": "Beta-Rübe",
    "abbildungen": [
      {
        "code": "10",
        "datei": "bbch/beta-10.png",
        "seite": 168
      },
      {
        "code": "12",
        "datei": "bbch/beta-12.png",
        "seite": 168
      },
      {
        "code": "17",
        "datei": "bbch/beta-17.png",
        "seite": 168
      }
    ]
  },
  "kartoffel": {
    "name": "Kartoffel",
    "abbildungen": [
      {
        "code": "00",
        "datei": "bbch/kartoffel-00.png",
        "seite": 169
      },
      {
        "code": "03",
        "datei": "bbch/kartoffel-03.png",
        "seite": 169
      },
      {
        "code": "05",
        "datei": "bbch/kartoffel-05.png",
        "seite": 169
      },
      {
        "code": "09",
        "datei": "bbch/kartoffel-09.png",
        "seite": 169
      },
      {
        "code": "19",
        "datei": "bbch/kartoffel-19.png",
        "seite": 169
      },
      {
        "code": "41",
        "datei": "bbch/kartoffel-41.png",
        "seite": 169
      },
      {
        "code": "51",
        "datei": "bbch/kartoffel-51.png",
        "seite": 169
      },
      {
        "code": "59",
        "datei": "bbch/kartoffel-59.png",
        "seite": 169
      },
      {
        "code": "65",
        "datei": "bbch/kartoffel-65.png",
        "seite": 169
      },
      {
        "code": "79",
        "datei": "bbch/kartoffel-79.png",
        "seite": 169
      }
    ]
  }
};

/** Welche Abbildungsgruppe zu welcher Kultur passt. Die Getreide-Tafel gilt als allgemeines Schema. */
export const GRUPPE_DER_KULTUR: Record<string, string> = {
  winterweizen: 'getreide',
  winterroggen: 'getreide',
  wintergerste: 'getreide',
  sommergerste: 'getreide',
  hafer: 'getreide',
  wintertriticale: 'getreide',
  mais: 'mais',
  winterraps: 'raps',
  ackerbohne: 'faba',
  zuckerruebe: 'beta',
  kartoffel: 'kartoffel',
};

/** Abbildungen einer Kultur, deren BBCH-Code im Bereich „10“ oder „10–29“ liegt. */
export function abbildungenFuer(kulturId: string, bereich: string): { gruppe: AbbildungsGruppe; abbildungen: Abbildung[] } | null {
  const g = GRUPPEN[GRUPPE_DER_KULTUR[kulturId]];
  if (!g) return null;
  const [von, bis = von] = bereich.split('–').map((x) => parseInt(x, 10));
  const abbildungen = g.abbildungen.filter((a) => +a.code >= von && +a.code <= bis);
  return { gruppe: g, abbildungen };
}

/**
 * Hat die Monografie für einen Bereich keine Zeichnung, die zeitlich nächstliegende Zeichnung derselben Tafel
 * (bei Gleichstand die frühere). Sie wird in der App ausdrücklich als Ersatz gekennzeichnet.
 */
export function ersatzFuer(kulturId: string, bereich: string): { gruppe: AbbildungsGruppe; abbildung: Abbildung } | null {
  const g = GRUPPEN[GRUPPE_DER_KULTUR[kulturId]];
  if (!g || g.abbildungen.length === 0) return null;
  const [von, bis = von] = bereich.split('–').map((x) => parseInt(x, 10));
  const abstand = (a: Abbildung) => (+a.code < von ? von - +a.code : +a.code > bis ? +a.code - bis : 0);
  const abbildung = [...g.abbildungen].sort((a, b) => abstand(a) - abstand(b) || +a.code - +b.code)[0];
  return { gruppe: g, abbildung };
}
