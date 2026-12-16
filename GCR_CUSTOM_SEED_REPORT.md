# GCR Custom Seed — Official Schema and Implementation Notes

## Authoritative GCR source

The schema and importer constraints are taken from the repository's official `Modding guide - Grand Chelem Racing.PDF` (schema version 5). The separate Customization and Logo Packs PDFs describe different import systems and are not part of the seed JSON.

Key schema points applied to `2026_all_generations.json`:

- Required top-level objects: `schemaVersion`, `career`, `FA`, `feeder`, and `drivers`.
- Unknown fields are rejected. The JSON is plain UTF-8, schema version 5, and must remain under 10 MB.
- Every driver has exactly one `seat` or `status`.
- `drivers[].pastSeasons` is the documented location for season history belonging to drivers instantiated in `drivers`.
- `career.catalogueCareerStats` and `career.cataloguePastSeasons` are reserved for catalogue drivers not instantiated in `drivers`; they are not used here.
- Formula A has two seats per team. Formula B/C capacities are declared by each junior team's `driverCount`.
- Engine suppliers must be listed in `FA.engineManufacturers`; the active Rage Bull and Audas works-engine constraints are respected. The McLovin works supplier is not declared; the McLovin team uses Mercury, matching the 2026 Mercedes-powered McLaren entry.

## Seed design

The seed starts in 2026 and contains the complete 2026 Formula A grid, the full 2026 F2 and F3 season-opening grids, five free agents, and 263 retired/legacy drivers. The calendar contains 23 rounds and assigns the 14 F2 and 9 F3 weekends according to their 2026 schedules.

The 2025 past-season rows are limited to the top three F1 drivers, whose season results were cross-checked. No lifetime totals or season results are invented for the remaining historical drivers.

Formula A chassis and engine ratings are gameplay-balancing values. They are not real-world telemetry or manufacturer power figures.

## Previous importer feedback and correction

Earlier work incorrectly treated driver-level `pastSeasons` as unsupported after career-level catalogue history fields were rejected. The official Modding Guide explicitly documents `drivers[].pastSeasons`; the current seed uses that documented field only for drivers present in `drivers`. The two career-level catalogue history maps are omitted.

## Verification boundary

`validate_seed.py` checks the documented structure and cross-references. It cannot reproduce the game's private importer. A successful in-game import has not yet been confirmed.
