# 2026 All-Generations Career Seed

## Deliverable

- File: `2026_all_generations.json`
- Schema: GCR custom seed version 5
- Career start: 2026
- Driver records: **342**
  - Formula A: 22 seated
  - Formula B: 22 seated
  - Formula C: 30 seated
  - Free agents: 5
  - Retired / legacy Formula A pool: 263
- Teams:
  - Formula A: 11
  - Formula B: 11
  - Formula C: 10
- Calendar: 23 rounds
  - Formula B: 14 rounds
  - Formula C: 9 rounds
  - Sprint weekends: 6
- File size: approximately 79 KB, well below the 10 MB limit.

## Grid research

- Formula A uses the complete 2026 FIA Abu Dhabi entry list (22 drivers).
- Formula B uses all 22 drivers from the official 2026 FIA Formula 2 season-opening grid.
- Formula C uses all 30 drivers from the official 2026 FIA Formula 3 season-opening grid.
- The retired/legacy pool contains 263 GCR catalogue identities selected from historical Formula A / retired appearances across the official 1990, 2005, 2012 and 2026 seed references, plus 101 additional former F1 drivers whose catalogue history otherwise placed them in feeder categories.
- Full driver-to-catalogue-ID tables are in `ROSTER_RESEARCH.md`.

## History and rules

- Complete 2025 F1 season records are recorded for all 19 members of the 2026 grid who started a Grand Prix in 2025; 2024 records are included for Sergio Perez and Valtteri Bottas, who did not race in F1 during 2025.
- All 22 2026 F1 drivers have lifetime Formula A career totals for wins, podiums, poles and world championships. Historical title totals include Max Verstappen (4), Lewis Hamilton (7), Fernando Alonso (2) and Lando Norris (1) at the start of 2026.
- 2025 constructor standings and season totals are recorded for all ten 2025 teams, with the Audi entry carrying the predecessor Sauber team's 2025 record.
- The 2025 champion, runner-up, constructors' champion, constructors' runner-up, rookie of the year and pole-position awards are included.
- The 2026 F1 driver ratings, development curves and traits have been rebalanced as a custom gameplay profile; they are not official GCR catalogue ratings or measured real-world telemetry.
- The 2026 F1 team assignments and race numbers are aligned with the confirmed 2026 grid, including Norris #1 and Verstappen #3.
- The 2026 regulations use the 768 kg minimum-weight figure, V6 turbo hybrid power unit, sustainable fuel and 50/50 electrification model; fastest-lap bonus points are disabled.
- The 2026 calendar uses the final 23-round schedule, including the Malaysia circuit for the relocated Bahrain round.
- The five active game suppliers map to the 2026 manufacturer groups: Rage/Red Bull-Ford, Burrari/Ferrari, Mercury/Mercedes, Hondo/Honda and Audas/Audi. Team and engine performance ratings are GCR gameplay-balance values. They are not claimed to be measured real-world performance data.

## Source material

- The three official GCR PDFs are included in the repository and were read directly:
  - Modding guide
  - Customization file guide
  - Logo packs guide
- All seven GCR catalogue snapshots were inspected; the Drivers catalogue contains 417 permanent IDs.
- External official sources and the research methodology are listed in `ROSTER_RESEARCH.md`.

## Validation status

- Static structural validation is implemented in `validate_seed.py`.
- The validator checks JSON validity, unique driver IDs, complete seat occupancy, team/engine references, works-engine rules, calendar counts, summary IDs and historical rows.
- **The game's own importer has not been run from this environment.** A successful in-game import remains the final acceptance test.
