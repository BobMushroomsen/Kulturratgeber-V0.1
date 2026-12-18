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

/** Roggenähre: schlanke, leicht geneigte Ähre mit schmalen Körnern und langen Grannen. */
export const Roggen = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M30 62C30 46 31 34 35 24" stroke={G} strokeWidth={3} strokeLinecap="round" fill="none" />
      <path d="M30 54c-7-3-11-9-12-17 6 2 10 7 12 12z" fill={G} />
      <g transform="rotate(16 38 20)">
        {[30, 24, 18, 12].map((y) => (
          <g key={y}>
            <ellipse cx={35} cy={y} rx={2.6} ry={5.2} transform={`rotate(-22 35 ${y})`} fill={O} />
            <ellipse cx={41} cy={y} rx={2.6} ry={5.2} transform={`rotate(22 41 ${y})`} fill={O} />
            <path d={`M33 ${y - 4}l-7-9M43 ${y - 4}l7-9`} stroke={O} strokeWidth={1.2} strokeLinecap="round" />
          </g>
        ))}
        <path d="M38 8V-2" stroke={O} strokeWidth={1.2} strokeLinecap="round" />
      </g>
    </>,
  );

/** Gerstenähre: Halm mit Blatt, prall gefüllte Körner in einer Reihe, sehr lange, parallele Grannen. */
export const Gerste = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M26 62C26 48 28 38 33 30" stroke={G} strokeWidth={3} strokeLinecap="round" fill="none" />
      <path d="M27 52c7-1 12-6 14-13-7 1-11 6-14 10z" fill={G} />
      <g transform="rotate(14 36 24)">
        {[33, 26, 19, 12].map((y, i) => (
          <g key={y}>
            <ellipse cx={i % 2 ? 40 : 33} cy={y} rx={4.2} ry={5.4} fill={O} />
            <path d={`M${i % 2 ? 41 : 32} ${y - 5}V${y - 22}`} stroke={O} strokeWidth={1.5} strokeLinecap="round" />
          </g>
        ))}
      </g>
    </>,
  );

/** Sommergerste: nickende Gerstenähre an gebogenem Halm, lange Grannen. */
export const Sommergerste = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M22 62C22 44 28 30 40 22" stroke={G} strokeWidth={3} strokeLinecap="round" fill="none" />
      <path d="M23 50c-7-2-11-8-12-15 6 2 10 6 12 11z" fill={G} />
      <g transform="rotate(115 40 22)">
        {[30, 23, 16].map((y, i) => (
          <g key={y}>
            <ellipse cx={i % 2 ? 43 : 37} cy={y} rx={4.2} ry={5.4} fill={O} />
            <path d={`M${i % 2 ? 44 : 36} ${y + 5}V${y + 18}`} stroke={O} strokeWidth={1.5} strokeLinecap="round" />
          </g>
        ))}
      </g>
    </>,
  );

/** Hafer: aufrechter Halm mit lockerer Rispe, an den Rispenästen hängende Ährchen. */
export const Hafer = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M32 62V6" stroke={G} strokeWidth={3} strokeLinecap="round" />
      <path d="M32 54c-8-1-13-6-15-13 7 1 12 5 15 10z" fill={G} />
      <path d="M32 12L20 20M32 12L44 20M32 24L16 34M32 24L48 34" stroke={G} strokeWidth={2} strokeLinecap="round" fill="none" />
      {[
        [32, 9],
        [20, 24],
        [44, 24],
        [16, 38],
        [48, 38],
        [25, 34],
        [39, 34],
      ].map(([x, y]) => (
        <path key={`${x}-${y}`} d={`M${x} ${y - 4}c3 3 4 6 4 8a4 4 0 0 1-8 0c0-2 1-5 4-8z`} fill={O} />
      ))}
    </>,
  );

/** Triticale: aufrechte, kräftige Ähre mit Kornpaaren und kurzen, schräg abstehenden Grannen. */
export const Triticale = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M32 62V30" stroke={G} strokeWidth={3} strokeLinecap="round" />
      <path d="M32 50c-8-1-13-6-15-13 7 1 12 5 15 10z" fill={G} />
      {[34, 27, 20, 13].map((y) => (
        <g key={y}>
          <ellipse cx={27.5} cy={y} rx={3.6} ry={5} transform={`rotate(-22 27.5 ${y})`} fill={O} />
          <ellipse cx={36.5} cy={y} rx={3.6} ry={5} transform={`rotate(22 36.5 ${y})`} fill={O} />
          <path d={`M25 ${y - 4}l-7 -8M39 ${y - 4}l7 -8`} stroke={O} strokeWidth={1.4} strokeLinecap="round" />
        </g>
      ))}
      <ellipse cx={32} cy={7} rx={3.2} ry={4.6} fill={O} />
    </>,
  );

/** Ackerbohne: grüner Stängel mit Fiederblättern, goldene Hülse mit drei Bohnen. */
export const Ackerbohne = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M22 60V8" stroke={G} strokeWidth={3} strokeLinecap="round" />
      <path d="M22 18c-6-1-10-5-11-11 6 1 10 5 11 11z" fill={G} />
      <path d="M22 18c5-2 8-6 8-12-5 2-8 6-8 12z" fill={G} />
      <path d="M22 50c-6 0-11-3-13-9 6 0 11 3 13 9z" fill={G} />
      <path d="M22 30c6 2 10 6 12 10" stroke={G} strokeWidth={2.5} strokeLinecap="round" fill="none" />
      <path d="M33 37c9-3 19 2 22 12 1 5-2 8-6 7-8-1-15-7-17-14-.5-2 0-4 1-5z" fill={O} />
      {[[38, 42], [44, 46], [50, 51]].map(([x, y]) => (
        <ellipse key={x} cx={x} cy={y} rx={2.6} ry={3.4} transform={`rotate(-50 ${x} ${y})`} fill={F} />
      ))}
    </>,
  );

/** Kartoffel: goldene Knolle mit Augen, darüber grünes Kraut. */
export const Kartoffel = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M32 30V12M32 22l-10-8M32 18l10-8" stroke={G} strokeWidth={2.6} strokeLinecap="round" fill="none" />
      <ellipse cx={20} cy={12} rx={6} ry={4} transform="rotate(-30 20 12)" fill={G} />
      <ellipse cx={44} cy={8} rx={6} ry={4} transform="rotate(30 44 8)" fill={G} />
      <ellipse cx={32} cy={8} rx={4} ry={6} fill={G} />
      <path d="M10 44c0-11 9-17 22-17s22 5 22 15-8 17-22 17S10 54 10 44z" fill={O} />
      {[
        [20, 40],
        [33, 36],
        [44, 45],
        [27, 50],
      ].map(([x, y]) => (
        <path key={`${x}-${y}`} d={`M${x - 2.4} ${y}q2.4 -2.6 4.8 0`} stroke={F} strokeWidth={1.6} strokeLinecap="round" fill="none" />
      ))}
    </>,
  );

/** Zuckerrübe: heller, kegelförmiger Rübenkörper mit grüner Blattrosette. */
export const Zuckerruebe = ({ groesse = 72 }: P) =>
  svg(
    groesse,
    <>
      <path d="M31 24c-6-6-14-8-20-6 2 8 10 11 18 10z" fill={G} />
      <path d="M33 24c6-6 14-8 20-6-2 8-10 11-18 10z" fill={G} />
      <path d="M30 24c-3-8-2-16 2-21 4 5 5 13 2 21z" fill={G} />
      <path d="M18 28h28c0 12-6 24-14 34-8-10-14-22-14-34z" fill={O} />
      <path d="M24 36h8M27 44h6M30 52h4" stroke={F} strokeWidth={1.6} strokeLinecap="round" />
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
  winterroggen: Roggen,
  wintergerste: Gerste,
  sommergerste: Sommergerste,
  hafer: Hafer,
  wintertriticale: Triticale,
  ackerbohne: Ackerbohne,
  kartoffel: Kartoffel,
  zuckerruebe: Zuckerruebe,
};

/** Symbol zur Kultur-ID; unbekannte Kulturen bekommen den Keimling. */
export function KulturSymbol({ id, groesse }: { id: string; groesse?: number | string }) {
  const S = SYMBOLE[id] ?? Keimling;
  return <S groesse={groesse} />;
}
