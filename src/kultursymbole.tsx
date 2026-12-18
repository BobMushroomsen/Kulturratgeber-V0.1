/**
 * Zweifarbige, flache Kultur-Symbole für die Kacheln der Startseite.
 * Farbe 1: --ikon-1 (Akzentgrün: Stängel, Blätter), Farbe 2: --ikon-2 (Gold: Körner, Blüten, Kolben).
 * Aussparungen nutzen die Kachelfläche (--flaeche). Dekorativ, daher aria-hidden.
 */
import type { ReactElement } from 'react';

const G = 'var(--ikon-1)';
const O = 'var(--ikon-2)';
const F = 'var(--flaeche)';

interface P {
  groesse?: number | string;
}
const svg = (g: number | string, kinder: ReactElement) => (
  <svg width={g} height={g} viewBox="0 0 64 64" aria-hidden focusable="false">
    {kinder}
  </svg>
);

/** Weizenähre: grüner Halm mit Blatt, goldene Körner paarweise, kurze Grannen. */
export const Weizen = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M32 60V24" stroke={G} strokeWidth={3} strokeLinecap="round" />
      <path d="M32 52c-8-2-14-8-16-17 7 2 13 7 16 13z" fill={G} />
      <path d="M32 46c6-1 11-5 13-12-6 1-10 5-13 9z" fill={G} />
      {[34, 26, 18].map((y) => (
        <g key={y}>
          <ellipse cx={27.5} cy={y} rx={4} ry={6.5} transform={`rotate(-28 27.5 ${y})`} fill={O} />
          <ellipse cx={36.5} cy={y} rx={4} ry={6.5} transform={`rotate(28 36.5 ${y})`} fill={O} />
        </g>
      ))}
      <ellipse cx={32} cy={10} rx={3.6} ry={6} fill={O} />
      <path d="M32 4V1M24 13l-3-5M40 13l3-5" stroke={O} strokeWidth={1.6} strokeLinecap="round" />
    </>,
  );

/** Rapspflanze: grüner Stängel mit Seitentrieben und Blättern, goldene Blüten aus vier Blütenblättern. */
const bluete = (x: number, y: number, r = 3.4) => (
  <g key={`${x}-${y}`} fill={O}>
    <circle cx={x} cy={y - r} r={r} />
    <circle cx={x} cy={y + r} r={r} />
    <circle cx={x - r} cy={y} r={r} />
    <circle cx={x + r} cy={y} r={r} />
    <circle cx={x} cy={y} r={r * 0.45} fill={F} />
  </g>
);
export const Raps = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M32 60V16M32 38L19 27M32 32l13-10" stroke={G} strokeWidth={3} strokeLinecap="round" fill="none" />
      <path d="M32 56c-9 0-15-5-17-12 4-1 7 1 9 3 0-3 2-5 4-6 2 4 4 9 4 15z" fill={G} />
      <path d="M32 50c7-1 12-5 13-11-3 0-6 1-7 3-1-2-2-4-4-4-1 3-2 7-2 12z" fill={G} />
      {bluete(32, 11)}
      {bluete(17, 24, 3)}
      {bluete(47, 19, 3)}
      <circle cx={24} cy={14} r={2} fill={O} />
      <circle cx={40} cy={9} r={2} fill={O} />
    </>,
  );

/** Maiskolben: goldener Kolben mit Kornreihen, grüne Lieschblätter, Narbenfäden oben. */
export const Mais = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M30 7c-1-3 0-5 2-6M33 7c1-3 3-4 5-4M28 8c-2-2-4-2-6-1" stroke={G} strokeWidth={1.6} strokeLinecap="round" fill="none" />
      <rect x={23} y={8} width={18} height={42} rx={9} fill={O} />
      {[15, 21, 27, 33, 39, 45].map((y) => (
        <path key={y} d={`M24 ${y}h16`} stroke={F} strokeWidth={1.4} />
      ))}
      <path d="M29 9v40M35 9v40" stroke={F} strokeWidth={1.4} />
      <path d="M31 62c-12-6-17-18-13-36 3 11 7 20 14 27z" fill={G} />
      <path d="M33 62c12-6 17-18 13-36-3 11-7 20-14 27z" fill={G} />
    </>,
  );

/** Ersatzsymbol für Kulturen ohne eigenes Symbol: Keimling. */
export const Keimling = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M32 54V30" stroke={G} strokeWidth={3} strokeLinecap="round" />
      <path d="M32 34c-2-9-9-14-18-13 1 9 8 14 18 13z" fill={G} />
      <path d="M32 30c2-9 9-14 18-13-1 9-8 14-18 13z" fill={G} />
      <ellipse cx={32} cy={56} rx={14} ry={4} fill={O} />
    </>,
  );

const SYMBOLE: Record<string, (p: P) => ReactElement> = {
  winterweizen: Weizen,
  winterraps: Raps,
  mais: Mais,
};

/** Symbol zur Kultur-ID; unbekannte Kulturen bekommen den Keimling. */
export function KulturSymbol({ id, groesse }: { id: string; groesse?: number | string }) {
  const S = SYMBOLE[id] ?? Keimling;
  return <S groesse={groesse} />;
}
