import { useEffect, useState } from 'react';

export type Route =
  | { seite: 'start'; suche: string }
  | { seite: 'kultur'; id: string; abschnitt: string | null; variante: string | null }
  | { seite: 'quellen' }
  | { seite: 'info' }
  | { seite: 'wetter' }
  | { seite: 'ertrag' };

/** Hash-Routing: funktioniert ohne Server und unter jedem Pfad (GitHub Pages). */
export function parseHash(hash: string): Route {
  const [pfad, abfrage = ''] = hash.replace(/^#/, '').split('?');
  const teile = pfad.split('/').filter(Boolean);
  if (teile[0] === 'kultur' && teile[1]) {
    return {
      seite: 'kultur',
      id: decodeURIComponent(teile[1]),
      abschnitt: teile[2] ? decodeURIComponent(teile[2]) : null,
      variante: teile[3] ? decodeURIComponent(teile[3]) : null,
    };
  }
  if (teile[0] === 'quellen') return { seite: 'quellen' };
  if (teile[0] === 'info') return { seite: 'info' };
  if (teile[0] === 'wetter') return { seite: 'wetter' };
  if (teile[0] === 'ertrag') return { seite: 'ertrag' };
  return { seite: 'start', suche: new URLSearchParams(abfrage).get('q') ?? '' };
}

export const link = {
  start: () => '#/',
  kultur: (id: string, abschnitt?: string) => `#/kultur/${encodeURIComponent(id)}${abschnitt ? `/${abschnitt}` : ''}`,
  quellen: () => '#/quellen',
  info: () => '#/info',
  wetter: () => '#/wetter',
  ertrag: () => '#/ertrag',
  /** Steckbrief einer Kultur, Schritt 00 (Übersicht und aktueller Zustand). */
  uebersicht: (id: string) => `#/kultur/${encodeURIComponent(id)}/uebersicht`,
  /** Ertragsprognose einer Kultur (nur wenn ein Modell vorliegt). */
  kulturErtrag: (id: string, variante?: string | null) =>
    `#/kultur/${encodeURIComponent(id)}/ertrag${variante ? `/${encodeURIComponent(variante)}` : ''}`,
};

export function useRoute(): Route {
  const [route, setRoute] = useState(() => parseHash(window.location.hash));
  useEffect(() => {
    const neu = () => {
      setRoute(parseHash(window.location.hash));
      window.scrollTo(0, 0);
    };
    window.addEventListener('hashchange', neu);
    return () => window.removeEventListener('hashchange', neu);
  }, []);
  return route;
}
