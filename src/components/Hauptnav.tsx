import { link } from '../route';
import { Dokument, Ertrag, Haus, Wolke } from '../symbole';

export function Hauptnav({ aktiv }: { aktiv: 'start' | 'ertrag' | 'wetter' | 'quellen' | 'info' }) {
  const eintraege = [
    { id: 'start', href: link.start(), text: 'Kulturen', Symbol: Haus },
    { id: 'ertrag', href: link.ertrag(), text: 'Ertrag', Symbol: Ertrag },
    { id: 'wetter', href: link.wetter(), text: 'Wetter', Symbol: Wolke },
    { id: 'quellen', href: link.quellen(), text: 'Quellen', Symbol: Dokument },
  ] as const;
  return (
    <nav className="hauptnav" aria-label="Hauptnavigation">
      {eintraege.map(({ id, href, text, Symbol }) => (
        <a key={id} href={href} aria-current={aktiv === id ? 'page' : undefined}>
          <span className="pille"><Symbol /></span>
          {text}
        </a>
      ))}
    </nav>
  );
}
