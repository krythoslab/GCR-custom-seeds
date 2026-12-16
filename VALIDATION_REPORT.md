# Validation Report — 2026 All-Generations Seed

## Deliverable

- Import file: `2026_all_generations.json`
- Schema version: 5
- Career start year: 2026
- File size: 693,649 bytes (well below the 10 MB limit)
- All historical data is integrated into this single seed JSON. Temporary research JSON extracts were removed from the repository.

## Current grids

- Formula A: 11 teams, 22 drivers.
- Formula B: 11 teams, 22 drivers.
- Formula C: 10 teams, 30 drivers.
- Driver catalogue: 342 records, with 263 retired/legacy records and five free agents.
- The custom Formula B and Formula C team names and lineups are retained.
- Formula A lineups retain the corrected 2026 allocation, including Gasly/Colapinto at Alpine, Ocon/Bearman at Haas, and Hülkenberg/Bortoleto at Audi.

## Historical coverage

### Formula A

- 1,329 season-history rows on active driver records, covering mapped F1 drivers from 1950 through 2025.
- Career statistics through the end of 2025 for drivers instantiated in the seed, including starts, wins, podiums, poles, fastest laps, points, sprint wins, Grand Chelems and titles where available.
- 553 team-season history rows across 48 known GCR team/brand IDs. Constructor history begins in 1958, when the Constructors' Championship began.
- Historical awards:
  - 76 World Champion awards and 76 Runner-up awards (1950–2025).
  - 68 Team Champion awards and 68 Team Runner-up awards (1958–2025).
  - 75 Pole Position awards.
  - 74 Fastest Lap awards.
  - Five Sprint Master awards (2021–2025).

### Formula B and Formula C

- The custom 2026 grids are retained.
- Career championship totals and historical awards are included for catalogue drivers whose identities are represented in the game catalogue and whose historical team can be represented by a known junior team ID.
- This currently covers 20 GP2/Formula 2 title holders and 12 GP3/Formula 3 title holders in career statistics, with 12 Formula B and nine Formula C champion award entries.
- Full season-by-season F2/GP2 and F3/GP3 classifications are not included. Several historical champions are absent from the supplied driver catalogue, and several historical teams are not present in the current junior team registries. Those records were not fabricated or assigned to unrelated teams.

## Structural audit

The JSON was read back from the working GitHub branch and checked independently. The audit passed with zero errors:

- 342 unique driver IDs.
- Exactly 22/22/30 occupied Formula A/B/C seats.
- Exactly 263 retired/legacy drivers and five free agents.
- All driver and team history rows have numeric positions, starts, wins, podiums and points; no unsupported `category` property is present in driver past-season rows.
- Wins do not exceed podiums, and podiums do not exceed starts.
- All 19 expected 2025 F1 grid drivers have 2025 season rows; Pérez and Bottas have 2024 rows.
- All 22 Formula A drivers have career-stat records.
- All historical award team IDs resolve to known Formula A brands or current Formula B/C teams.
- No duplicate historical awards or duplicate driver-season rows.
- The F1 2025 awards retain Norris as World Champion and McLaren as Team Champion.

The Python validator was updated so historical awards can reference known historical brand IDs, rather than only the 11 teams on the 2026 Formula A grid. The equivalent structural audit was executed against the GitHub read-back JSON; the Python script itself was not run in a local Python runtime.

## Source and import status

Formula A historical season statistics and driver/constructor records were compiled from the F1DB CSV dataset and season standings. Junior championship history was cross-checked against available championship records and the GCR driver/team catalogues.

No claim is made that Grand Chelem Racing's private importer has accepted the file. Only importing the JSON in the game can confirm importer compatibility.

## Importer compatibility correction

The first in-game import rejected `career.catalogueCareerStats.32.FA`. The project-side structural audit had accepted that node, but it did not accurately predict the game's importer. The optional catalogue-level career-statistics and past-season maps have therefore been removed. Season histories and career totals attached directly to drivers instantiated in `drivers` remain in place. This correction removes history for catalogue-only drivers who are not instantiated in the seed; it does not alter the 2026 grids or the 1,329 active-driver history rows. A successful re-import is still required to confirm compatibility.
