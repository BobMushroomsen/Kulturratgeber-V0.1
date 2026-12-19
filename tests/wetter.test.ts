import { describe, expect, it } from 'vitest';
import { fachwertZu } from '../src/daten';
import { bezugswerte, grad, grenzwert, naechsteStation, tiefster, WETTERBEZUG } from '../src/wetter';

describe('Wetter', () => {
  it('verweist nur auf vorhandene Fachwerte mit Zahl oder Spanne in °C', () => {
    for (const [kultur, b] of Object.entries(WETTERBEZUG))
      for (const id of [...b.frost, ...b.boden]) {
        const f = fachwertZu(id)?.f;
        expect(f, `${kultur}: ${id}`).toBeDefined();
        expect(grenzwert(f!), id).not.toBeNull();
        expect(f!.einheit ?? '', id).toContain('°C');
      }
    expect(bezugswerte('mais', 'frost')[0].grenze).toBe(-3);
  });

  it('findet die nächste Station und den tiefsten Wert', () => {
    const st = [
      { id: 'a', name: 'A', land: 'X', lat: 48, lon: 11, hoehe: 0, boden: true },
      { id: 'b', name: 'B', land: 'X', lat: 54, lon: 10, hoehe: 0, boden: false },
    ];
    expect(naechsteStation(st, 53.5, 10.2)?.id).toBe('b');
    expect(tiefster([{ d: '2026-12-01', v: 1 }, { d: '2026-12-02', v: -3 }, { d: '2026-12-03', v: null }], (t) => t.v)).toEqual({ d: '2026-12-02', v: -3 });
    expect(grad(-3.2)).toBe('−3,2 °C');
  });
});
