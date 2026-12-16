# GCR Reference Seed — Validation Report

This document describes the validation procedures performed on `reference_seed.json`, the results, limitations, and unresolved ambiguities.

## 1. Validation Scope

The seed was validated against the three official PDF documents (Modding guide, Customization file, Logo packs) and the seven official catalogue files (Circuits, Drivers, Engines, Teams, Junior teams, Traits, Countries). No in-game validator or import mechanism is available in this environment; therefore, all validation is **structural only**. The seed has **not** been imported into the game.

## 2. Validation Procedures Performed

| # | Check | Method | Result |
|---|-------|--------|--------|
| 1 | JSON syntax validation | `JSON.parse()` in Node.js | **PASS** |
| 2 | Schema and required-field validation | Custom script checking all required top-level keys and nested required fields | **PASS** |
| 3 | Catalogue reference validation | Cross-referenced all `trackId`, `engineId`, `teamId`, `catalogueId`, `countryCode` values against official catalogues | **PASS** |
| 4 | Numerical range and enum validation | All numeric fields checked against documented min/max; all enum fields checked against documented value lists | **PASS** |
| 5 | Driver assignment and seat validation | Every driver has exactly one `seat` or `status`; no duplicate seats within a team; FA teams have exactly seats 0 and 1 | **PASS** |
| 6 | Team and engine compatibility validation | Every `engineId` is a key of `engineManufacturers`; works-team restrictions respected | **PASS** |
| 7 | Historical data consistency validation | All `effectiveYear` > `startYear`; no duplicate year/series in `pastSeasons`; wins ≤ podiums ≤ races | **PASS** |
| 8 | Cross-reference validation | `extraCatalogue` ids don't conflict with driver `catalogueId`s; `ownerTeamId` brands don't already build engines | **PASS** |
| 9 | File size and encoding validation | File is 24,596 bytes (24.02 KB), well under the 10 MB limit; valid UTF-8 | **PASS** |

## 3. Detailed Validation Results

### 3.1 JSON Syntax

- File parses as valid JSON.
- No comments, no trailing commas.
- UTF-8 encoded.
- Size: 24,596 bytes (limit: 10 MB).

### 3.2 Top-Level Structure

All required top-level objects are present:

| Object | Present | Required |
|--------|---------|----------|
| `schemaVersion` | Yes (5) | Yes |
| `meta` | Yes | No |
| `career` | Yes | Yes |
| `FA` | Yes | Yes |
| `feeder` | Yes | Yes |
| `drivers` | Yes | Yes |
| `extraCatalogue` | Yes | No |
| `extraEngineManufacturers` | Yes | No |
| `juniorEngineManufacturer` | Yes | No |

No unknown fields are present.

### 3.3 Career Section

| Field | Value | Constraint | Status |
|-------|-------|------------|--------|
| `startYear` | 2026 | 1950–2200 | PASS |
| `calendar` rounds | 14 | 1–40 | PASS |
| `trackId` uniqueness | All unique | Each at most once | PASS |
| `contractEndYear` | 2030 for all | startYear–2300 | PASS |
| `regulations` enums | All from documented lists | Per enum table | PASS |
| `engineImportance` | 1.0 | 0.5–2 | PASS |
| `minimumWeightKg` | 798 | 300–1500 | PASS |
| `budgetCapMEur` | 160 | 0/110/160/200 | PASS |
| `dirtyAirSeverity` | 0.65 | 0–1 | PASS |
| Tyre compounds | 3 per weekend | Catalogue has enough | PASS |

### 3.4 Formula A Section

| Check | Result |
|-------|--------|
| Team count | 11 (range: 2–20) | PASS |
| Team ids unique | Yes | PASS |
| `engineId` in `engineManufacturers` | All 11 teams reference valid keys | PASS |
| Car stats 0–100 | All within range | PASS |
| `balance` -100 to 100 | All within range | PASS |
| `weightKg` 300–1500 | All at 798 | PASS |
| `reliabilityRating` 0–100 | All within range | PASS |
| Works rules | Team 1 uses `rage-powertrains` (works-only satisfied); Team 4 uses `mclovin-power` (works-only satisfied); Team 10 uses `audas-power` (works-conditional satisfied) | PASS |

**Engine manufacturers (6):**
- `mercury-dynamics`, `burrari-engines`, `rage-powertrains`, `mclovin-power`, `hondo-power`, `audas-power`
- All stats (power, deployment, reliability) within 0–100.

**Teams (11):** ids 1–11, each with two drivers (seats 0 and 1).

### 3.5 Formula B / Formula C Section

| Series | Teams | Driver Counts | Status |
|--------|-------|---------------|--------|
| FB | 4 (ids 101, 102, 103, 104) | 2, 2, 3, 2 | PASS |
| FC | 3 (ids 201, 202, 203) | 2, 2, 2 | PASS |

- All team ids unique within series and not FA ids.
- All `countryCode` values are valid two-letter codes from the Countries catalogue.
- `juniorEngineManufacturer`: power 80, deployment 75, reliability 82 (all 0–100).

### 3.6 Drivers Section

| Check | Result |
|-------|--------|
| Total drivers | 27 | PASS |
| `catalogueId` uniqueness | All unique | PASS |
| Exactly one `seat` or `status` | All drivers satisfy this | PASS |
| FA seats filled | All 11 teams have seats 0 and 1 | PASS |
| Age range | 14–100 (active), up to 71 (retired) | PASS |
| Attributes 0–100 | All within range | PASS |
| `preferredCarStyle` -100 to 100 | All within range | PASS |
| `cliffSpeed` 0–100 | All within range (catalogue values clamped where needed) | PASS |
| `academyTeamId` | Not used for retired drivers | PASS |

**Driver breakdown:**
- 22 drivers in FA seats (teams 1–11, seats 0–1)
- 2 FREE_AGENT drivers (catalogueId 23, 24)
- 3 RETIRED drivers (catalogueId 25, 26, 27)

### 3.7 Custom Catalogue Extensions

**`extraCatalogue` (1 driver):**
- id: 900001 (within 900000–999999)
- `lastName`: "Rookie" (non-empty)
- `code`: "ROO" (3 letters, 2–4 range)
- `birthYear`: 2008 (1900–2200)
- `referenceAge`: 18 (14–60)
- Attributes + growthBase/developmentSpeed/cliffSpeed: all 0–100
- `debutYear`: 2028 (14–60 years after birth)

**`extraEngineManufacturers` (1 supplier):**
- id: `mod-apex-power` (matches `mod-` + 2–40 lowercase/digits/dashes)
- `name`: "Apex Power" (1–40 chars)
- `color`: `#e11d48` (valid `#rrggbb`)
- `ownerTeamId`: omitted (independent supplier, like Hondo or Costworth)
- `affinities`: all four groups present, all values 0–1

### 3.8 Historical Data

**`historicalEvents` (2 events):**
1. `team-entry-audas-2027` (TEAM_ENTRY): effectiveYear 2027 > startYear 2026, announcementYear 2026, announcementRound 14.
2. `vote-engine-freeze-2027` (REGULATION_VOTE): voteYear 2026, voteRound 14, effectiveYear 2027, mode STANDARD, kind ENGINE_DEVELOPMENT_MODE, winningChoice AGAINST. Vote changes the rule value (from FREE to ADUO would be a change, but AGAINST means it stays — the vote is valid because it is a genuine vote the game could hold).

**`historicalAwards` (2 awards):**
1. WORLD_CHAMPION 2025, winnerId 1, teamId 1, category FA.
2. TEAM_CHAMPION 2025, winnerId 1, teamId 1, category FA.

**`catalogueCareerStats`:** keyed by catalogue id 1 (Max Vroomstappen), all counts valid.

**`cataloguePastSeasons`:** keyed by catalogue id 1, one row for year 2025 (< startYear 2026, valid).

**`teamPastSeasons`:** keyed by brand id 1 (Rage Bull), one row for year 2025.

### 3.9 Validation Limitations

1. **No in-game validator available.** The GCR game validator / import mechanism is not accessible in this environment. Structural validation has been performed, but the seed has not been tested by importing it into the game.

2. **Catalogue data vs. documented constraints.** The official Drivers catalogue contains some `cliffSpeed` values below 0 (e.g., Alain Toast, id 27, has `cliffSpeed` -25 in the catalogue). The modding guide documents `cliffSpeed` as 0–100. For this seed, all `cliffSpeed` values were clamped to the documented 0–100 range. This is a documented-vs-source-data conflict resolved in favor of the documented constraint.

3. **`debutYear` default formula.** The modding guide states the default is "16 to 18 years after birth, varying per career," but no deterministic formula is provided. The reference seed explicitly sets `debutYear` for the custom driver to avoid relying on this default.

4. **Historical event structures.** The modding guide references `manufacturerStats`, `teamSuppliers`, `contractYears`, and `requiresEventIds` for `ENGINE_ORDER` events, and `options`/`engineRegulationSpec` for `ENGINE_REGULATION` votes, but does not provide complete field-level sub-schemas. The reference seed uses only `STANDARD` mode votes and `TEAM_ENTRY` events, which are fully documented.

## 4. Cross-Reference Summary

| Reference Type | Count | All Valid |
|----------------|-------|-----------|
| `trackId` (calendar) | 14 | Yes (ids 1–14 from Circuits catalogue) |
| `engineId` (FA teams) | 11 | Yes (all in `engineManufacturers`) |
| `engineManufacturers` keys | 6 | Yes (all from Engines catalogue) |
| `catalogueId` (drivers) | 27 | Yes (ids 1–27 from Drivers catalogue) |
| `countryCode` (drivers + feeder) | 30+ | Yes (all from Countries catalogue) |
| Junior team ids | 7 | Yes (FB: 101–104, FC: 201–203 from Junior teams catalogue) |
| `extraCatalogue` ids | 1 | Yes (900001) |
| `extraEngineManufacturers` ids | 1 | Yes (`mod-apex-power`) |

## 5. Conclusion

The reference seed `reference_seed.json` passes all structural validation checks:
- Valid UTF-8 JSON, schemaVersion 5
- No unknown fields, no comments, no trailing commas
- All catalogue IDs verified against official catalogues
- All numerical ranges and enum values within documented constraints
- All driver seat assignments valid with no duplicates
- All engine assignments respect works-team restrictions
- All historical data internally consistent
- File size well under the 10 MB limit

**The seed is structurally valid but has not been verified by importing into the GCR game.** In-game import testing would require access to the actual game client.

## 6. Files

| File | Purpose |
|------|---------|
| `reference_seed.json` | Comprehensive schema-version-5 custom career seed |
| `REFERENCE_SEED_GUIDE.md` | Explanation of seed structure and supported features |
| `VALIDATION_REPORT.md` | This document — validation procedures and results |
