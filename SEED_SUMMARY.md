# GCR Reference Seed — Research and Implementation Record

## Deliverable

- `reference_seed.json`
- Schema version: 5
- Career start: 2026
- File size: 43,755 bytes
- Driver records: 43
- Formula A: 11 teams / 22 seated drivers
- Formula B: 4 teams / 9 seated drivers
- Formula C: 3 teams / 6 seated drivers
- Additional Formula A pool: 2 free agents, 4 retired drivers

## Source material reviewed

The seven repository catalogue captures were read and parsed:

1. Circuits — 37 circuit IDs
2. Countries — 131 country codes
3. Drivers — 417 driver IDs and their names, nationalities, birth years, availability, attributes, traits and seed appearances
4. Engines — 18 engine supplier IDs and works-team restrictions
5. Junior teams — 60 junior team records
6. Teams — 48 Formula A brands, including active and dormant brands
7. Traits — 72 traits plus parameterized traits

The repository's `REFERENCE_SEED_GUIDE.md` and `GCR_CUSTOM_SEED_REPORT.md` were also reviewed for the schema and documented importer rules.

**PDF access note:** the three original PDF files are present in the repository, but the available GitHub file-reading interface did not expose their binary PDF text for direct inspection in this session. The schema decisions below therefore use the repository's extracted guide/report, which identify themselves as based on the official Modding Guide. This record does not claim a fresh, direct binary-level reading of those PDFs.

## Driver identity research

The GCR catalogue uses fictionalised names. The following mappings were checked against the catalogue's name, nationality, birth year and 2026 availability, then cross-referenced against official championship entry/driver information where applicable.

### Formula A

| Catalogue ID | GCR catalogue name | Real-world counterpart |
|---:|---|---|
| 1 | Max Vroomstappen | Max Verstappen |
| 2 | Sergio Purr-ess | Sergio Pérez |
| 3 | Charles LeCharles | Charles Leclerc |
| 4 | Carlos Spains | Carlos Sainz |
| 5 | Lewis Hamcheese | Lewis Hamilton |
| 6 | George Bustle | George Russell |
| 7 | Lando Norisn't | Lando Norris |
| 8 | Oscar Pias-tri | Oscar Piastri |
| 9 | Fernando Alonshow | Fernando Alonso |
| 10 | Lance Strolled | Lance Stroll |
| 11 | Esteban Conscript | Esteban Ocon |
| 12 | Pierre Gas-lee | Pierre Gasly |
| 13 | Liam Lawsuit | Liam Lawson |
| 14 | Arvid Windblad | Arvid Lindblad |
| 15 | Alex Alburst | Alexander Albon |
| 16 | Franco Colchapinto | Franco Colapinto |
| 17 | Oliver Bearmint | Oliver Bearman |
| 18 | Nico HulaKebab | Nico Hülkenberg |
| 19 | Valtteri Bottles | Valtteri Bottas |
| 20 | Gabriel Bordolito | Gabriel Bortoleto |
| 21 | Kimi Antenelli | Andrea Kimi Antonelli |
| 22 | Isack Hadrush | Isack Hadjar |

Free agents:
- ID 23, Leandro Fornarolo — Leonardo Fornaroli.
- ID 24, Luke Brownie — Luke Browning.

Retired catalogue entries:
- ID 25, Adrian Sootil — Adrian Sutil.
- ID 27, Alain Toast — Alain Prost.
- ID 28, Alessandro Panini — Alessandro Nannini.
- ID 37, Andrea de Crasharis — Andrea de Cesaris.

### Formula B — selected 2026 F2 field

The nine selected drivers are the leading group from the 2026 FIA Formula 2 final classification, matched to their GCR catalogue IDs:

| Catalogue ID | GCR catalogue name | Real-world counterpart |
|---:|---|---|
| 285 | Alex Dunnell | Alexander Dunne |
| 277 | Nikola Tsolari | Nikola Tsolov |
| 272 | Rafael Camber | Rafael Câmara |
| 280 | Gabriele Minardi | Gabriele Minì |
| 276 | Noel Leonard | Noel León |
| 278 | Dino Beganov | Dino Beganovic |
| 284 | Martinius Stenshorn | Martinius Stenshorne |
| 292 | Laurens Van Hoppen | Laurens van Hoepen |
| 273 | Joshua Durkson | Joshua Dürksen |

Grid distribution: team 101 (2), team 102 (2), team 103 (3), team 104 (2). Team 103's declared `driverCount` is therefore 3.

### Formula C — selected 2026 F3 field

The six selected drivers are the top six of the 2026 FIA Formula 3 final classification, including the tie on points resolved by the official classification:

| Catalogue ID | GCR catalogue name | Real-world counterpart |
|---:|---|---|
| 295 | Ugo Ugochill | Ugo Ugochukwu |
| 298 | Freddie Slaterly | Freddie Slater |
| 301 | Tuukka Taponir | Tuukka Taponen |
| 303 | Taito Katano | Taito Kato |
| 294 | Theo Naelon | Théophile Naël |
| 309 | Pedro Cleront | Pedro Clerot |

The catalogue's driving attributes, development values, preferred-car-style values and traits were used as the game-specific ratings. They are not presented as real-world statistical measurements. Ages are calculated from the catalogue birth year at the 2026 career start.

## External championship research

- The 2026 Formula 1 official final standings were used as a cross-check of the real-world identities of the catalogue's active Formula A drivers. These 2026 results were not written as pre-career history because this seed starts in 2026.\n- The 2025 Formula 1 championship concluded with Lando Norris as Drivers' Champion and McLaren as Constructors' Champion.
- 2025 F1 top-three season records used in driver history:
  - Max Verstappen: 24 starts, P2, 421 points, 8 wins, 15 podiums, 8 poles, 3 fastest laps.
  - Lando Norris: 24 starts, P1, 423 points, 7 wins, 18 podiums, 7 poles, 6 fastest laps.
  - Oscar Piastri: 24 starts, P3, 410 points, 7 wins, 16 podiums, 6 poles, 6 fastest laps.
- The 2026 FIA Formula 2 and Formula 3 final classifications were used to select the feeder drivers listed above.

## Seed corrections

1. Corrected the 2025 Drivers' Champion to catalogue ID 7 (Lando Norris), not ID 1.
2. Corrected the 2025 Team Champion to Formula A brand ID 4 (McLovin / McLaren).
3. Updated the starting summary's leading drivers and teams to reflect the 2025 championship results.
4. Replaced the previous junior driver selection with the researched 2026 F2/F3 cohort and catalogue IDs.
5. Corrected Formula B seat capacity to 2 / 2 / 3 / 2, matching its nine assigned seats.
6. Removed `career.catalogueCareerStats` and `career.cataloguePastSeasons`. Those career-level structures were rejected by prior real importer attempts. Historical rows for the three researched F1 leaders now use the documented driver-level `pastSeasons` field.
7. Removed stale `teamPastSeasons` data rather than preserving inaccurate constructor totals.
8. Corrected the future team-entry event to dormant brand 20 (Voltic Racing), and added its catalogue supplier `voltic-systems` to the engine-manufacturer map.
9. Corrected the regulation vote to propose `FROZEN` against the current `ADUO` setting, with `winningChoice: AGAINST`. The proposal now differs from the rule in force.
10. Removed the unused custom catalogue driver. All six Formula C seats now use official catalogue drivers.

## Manual structural review

- JSON parses as a single object; schemaVersion is 5.
- File size is far below the 10 MB limit.
- All 43 driver catalogue IDs are unique.
- Driver distribution is 22 FA seated, 2 free agents, 4 retired, 9 FB seated and 6 FC seated.
- All 22 Formula A seats are filled exactly once.
- All 9 Formula B seats are filled exactly once.
- All 6 Formula C seats are filled exactly once.
- All junior driver IDs exist in the Drivers catalogue.
- Every driver has exactly one of `seat` or `status`.
- Historical 2025 driver records use the documented driver-level `pastSeasons` row structure.
- The Voltic entry references dormant team ID 20 and its engine supplier is defined.
- The regulation vote proposes FROZEN while ADUO is the current rule and records an AGAINST outcome.

This is a manual structural review, not an execution of the game's private importer.

## Known limitations

- No in-game import has been performed. Actual game acceptance remains unconfirmed.
- The official PDF binaries could not be directly text-extracted in this session; schema interpretation relies on the repository's extracted guide and report.
- Only the three researched F1 leaders have explicit 2025 driver-level past-season rows. Other drivers retain their catalogue-based attributes and do not receive invented historical totals.
- Junior team assignments are custom seed assignments; the selected drivers' real-world 2026 championship teams are not being represented as the custom junior teams' identities.

## Research references

- [Formula 1 — 2026 Drivers' Standings](https://www.formula1.com/en/results/2026/drivers)\n- [Formula 1 — 2025 Drivers' Standings](https://www.formula1.com/en/results/2025/drivers)
- [2025 F1 season statistics](https://f1pitwall.com/2025/drivers)
- [Max Verstappen — 2025 season record](https://www.planetf1.com/driver/max-verstappen/standings/2025)
- [Max Verstappen — career statistics through 2025](https://gpracingstats.com/drivers/max-verstappen/)
- [FIA — 2026 Formula 2 final standings](https://www.fia.com/events/formula-2-championship/season-2026/standings)
- [FIA Formula 2 — 2026 final season summary](https://www.fiaformula2.com/en/latest/article/feature-race-ugochukwu-earns-maiden-f2-win-as-dunne-becomes-2026-champion.3X5cfhK7Y6fkQEV2WOEeu8)
- [FIA Formula 3 — 2026 final championship standings](https://www.fiaformula3.com/en/latest/article/feature-race-2-taponen-wins-as-ugochukwu-seals-2026-drivers-title.jm4Hry2loJFe2zvcLFPWK)
- [FIA Formula 3 — 2026 driver line-up](https://www.fiaformula3.com/en/drivers)
- [FIA Formula 2 — 2026 driver line-up](https://www.fiaformula2.com/en/drivers)
