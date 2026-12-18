import { Mond, Sonne } from '../symbole';
import type { Thema } from '../zustand';

export function ThemaSchalter({ thema, umschalten }: { thema: Thema; umschalten: () => void }) {
  const ziel = thema === 'dunkel' ? 'hell' : 'dunkel';
  return (
    <button type="button" className="symbolknopf" onClick={umschalten} aria-label={`Auf ${ziel} umstellen`} title={`Auf ${ziel} umstellen`}>
      {thema === 'dunkel' ? <Sonne /> : <Mond />}
    </button>
  );
}
