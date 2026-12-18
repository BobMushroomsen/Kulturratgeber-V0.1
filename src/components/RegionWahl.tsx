import { REGIONEN } from '../schema';
import { Runter } from '../symbole';
import { LAENDER, type RegionFilter } from '../zustand';

export function RegionWahl({ region, setRegion }: { region: RegionFilter; setRegion: (r: RegionFilter) => void }) {
  return (
    <div className="wahlzeile">
      <label htmlFor="region" className="marke gedaempft">Region</label>
      <span className="wahl">
        <select id="region" value={region} onChange={(e) => setRegion(e.target.value as RegionFilter)}>
          <option value="alle">Alle Bundesländer</option>
          {LAENDER.map((l) => (
            <option key={l} value={l}>{REGIONEN[l]}</option>
          ))}
        </select>
        <Runter groesse={14} />
      </span>
    </div>
  );
}
