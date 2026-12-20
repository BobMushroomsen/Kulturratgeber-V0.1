/**
 * Kulturen mit Ertragsprognose. Für jede steht nach der Kulturwahl eine Auswahl Steckbrief / Ertragsprognose.
 * Bewusst ohne Modelldaten, damit die Startseite klein bleibt; die Daten lädt erst die Ertragsseite (src/ertrag.ts).
 * status muss zu den Modelldateien passen (Test in tests/ertrag.test.ts).
 */
export const ERTRAGSPROGNOSEN: Record<string, { gebiet: string; beschreibung: string; status: 'ungeprüft' | 'geprüft' }> = {
  winterweizen: {
    gebiet: '346 Kreise in 13 Bundesländern',
    beschreibung: 'Erwarteter Ertrag je Kreis und Erntejahr, mit Unsicherheitsband. Modell aus amtlichen Kreiserträgen und DWD-Wetter.',
    status: 'ungeprüft',
  },
};
export const hatErtragsprognose = (kulturId: string) => kulturId in ERTRAGSPROGNOSEN;
