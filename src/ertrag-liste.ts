/**
 * Kulturen mit Ertragsprognose. Für jede steht nach der Kulturwahl eine Auswahl Steckbrief / Ertragsprognose.
 * Eine Kultur kann mehrere Prognosen haben (Mais: Silomais und Körnermais). Nicht verfügbare Prognosen erscheinen als
 * gesperrte Kachel mit Begründung.
 * Bewusst ohne Modelldaten, damit die Startseite klein bleibt; die Daten lädt erst die Ertragsseite.
 * status und gebiet müssen zu den Modelldateien passen (Test in tests/ertrag.test.ts).
 */
export type ModellId = 'winterweizen' | 'winterroggen' | 'silomais' | 'zuckerruebe';

export interface Prognose {
  /** Teil des Links #/kultur/<id>/ertrag/<variante>; null = ohne Variante */
  variante: string | null;
  titel: string;
  /** Modelldatei (data/ertragsmodelle/<modell>-deutschland.json); null = keine Prognose verfügbar */
  modell: ModellId | null;
  gebiet: string;
  beschreibung: string;
  status: 'ungeprüft' | 'geprüft';
}

export const ERTRAGSPROGNOSEN: Record<string, Prognose[]> = {
  winterweizen: [
    {
      variante: null,
      titel: 'Ertragsprognose',
      modell: 'winterweizen',
      gebiet: '346 Kreise in 13 Bundesländern',
      beschreibung: 'Erwarteter Ertrag je Kreis und Erntejahr, mit Unsicherheitsband. Modell aus amtlichen Kreiserträgen und DWD-Wetter.',
      status: 'ungeprüft',
    },
  ],
  winterroggen: [
    {
      variante: null,
      titel: 'Ertragsprognose',
      modell: 'winterroggen',
      gebiet: '280 Kreise in 13 Bundesländern',
      beschreibung: 'Erwarteter Kornertrag je Kreis und Erntejahr, mit Unsicherheitsband. Modell aus amtlichen Kreiserträgen und DWD-Wetter.',
      status: 'ungeprüft',
    },
  ],
  mais: [
    {
      variante: 'silomais',
      titel: 'Ertragsprognose Silomais',
      modell: 'silomais',
      gebiet: '318 Kreise in 13 Bundesländern',
      beschreibung: 'Erwarteter Frischmasseertrag je Kreis und Erntejahr. Hitzetage und Regen im Sommer gehen ein.',
      status: 'ungeprüft',
    },
    {
      variante: 'koernermais',
      titel: 'Ertragsprognose Körnermais',
      modell: null,
      gebiet: 'Keine Kreisdaten',
      beschreibung: 'Die Regionalstatistik veröffentlicht keine Körnermais-Erträge je Kreis. Deshalb noch keine Prognose.',
      status: 'ungeprüft',
    },
  ],
  zuckerruebe: [
    {
      variante: null,
      titel: 'Ertragsprognose',
      modell: 'zuckerruebe',
      gebiet: '242 Kreise in 12 Bundesländern',
      beschreibung: 'Erwarteter Rübenertrag je Kreis und Erntejahr. Temperatur und Regen im Sommer gehen ein.',
      status: 'ungeprüft',
    },
  ],
};

/** Mindestens eine verfügbare Prognose → Auswahlseite nach der Kulturwahl. */
export const hatErtragsprognose = (kulturId: string) => (ERTRAGSPROGNOSEN[kulturId] ?? []).some((p) => p.modell !== null);

/** Verfügbare Prognose zu Kultur und Variante (ohne Variante: die erste verfügbare). */
export const prognoseFuer = (kulturId: string, variante: string | null) => {
  const liste = (ERTRAGSPROGNOSEN[kulturId] ?? []).filter((p) => p.modell !== null);
  return variante ? liste.find((p) => p.variante === variante) : liste[0];
};
