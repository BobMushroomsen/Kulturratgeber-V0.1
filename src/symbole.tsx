/** Linien-Symbole (dekorativ, daher aria-hidden). */
interface P {
  groesse?: number;
}
const basis = (g: number) => ({
  width: g,
  height: g,
  viewBox: '0 0 24 24',
  fill: 'none',
  stroke: 'currentColor',
  strokeWidth: 1.75,
  strokeLinecap: 'round' as const,
  strokeLinejoin: 'round' as const,
  'aria-hidden': true,
});

export const Logo = ({ groesse = 28 }: P) => (
  <svg width={groesse} height={groesse} viewBox="0 0 28 28" fill="none" stroke="var(--akzent)" strokeWidth={1.5} aria-hidden>
    <circle cx="14" cy="14" r="13" />
    <path d="M14 23V8M14 13l-4-3M14 13l4-3M14 18l-4-3M14 18l4-3" />
  </svg>
);
export const Lupe = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <circle cx="11" cy="11" r="7" />
    <path d="M20 20l-4-4" />
  </svg>
);
export const Pfeil = ({ groesse = 18 }: P) => (
  <svg {...basis(groesse)} strokeWidth={2}>
    <path d="M5 12h14M13 6l6 6-6 6" />
  </svg>
);
export const Zurueck = ({ groesse = 18 }: P) => (
  <svg {...basis(groesse)}>
    <path d="M15 5l-7 7 7 7" />
  </svg>
);
export const Runter = ({ groesse = 16 }: P) => (
  <svg {...basis(groesse)} strokeWidth={2}>
    <path d="M6 9l6 6 6-6" />
  </svg>
);
export const Haus = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <path d="M3 10l9-7 9 7v10H3z" />
  </svg>
);
export const Dokument = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <path d="M6 3h9l4 4v14H6z" />
    <path d="M14 3v5h5" />
  </svg>
);
export const Info = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <circle cx="12" cy="12" r="9" />
    <path d="M12 11v6M12 7.5v.5" />
  </svg>
);
export const Aehre = ({ groesse = 26 }: P) => (
  <svg {...basis(groesse)} strokeWidth={1.5}>
    <path d="M12 22V9M12 9c0-3 2-5 2-5s2 2 0 5M12 13c-2-1-4-1-5-3M12 13c2-1 4-1 5-3M12 17c-2-1-4-1-5-3M12 17c2-1 4-1 5-3" />
  </svg>
);
export const Sonne = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <circle cx="12" cy="12" r="4" />
    <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
  </svg>
);
export const Mond = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" />
  </svg>
);
/** Ähre über Balken: Ertragsberechnung */
export const Ertrag = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <path d="M4 21h16M7 21v-4M12 21v-7M17 21v-10" />
    <path d="M17 8V3M17 5l-2-1.5M17 5l2-1.5M17 7.5l-2-1.5M17 7.5l2-1.5" />
  </svg>
);
export const Wolke = ({ groesse = 20 }: P) => (
  <svg {...basis(groesse)}>
    <path d="M7 18h10a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.2 11.1 3.5 3.5 0 0 0 7 18z" />
  </svg>
);
