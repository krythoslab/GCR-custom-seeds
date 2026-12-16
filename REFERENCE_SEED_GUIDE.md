# GCR Reference Seed Guide

This document explains the structure and supported features of `reference_seed.json`, a comprehensive schema-version-5 Grand Chelem Racing custom career seed.

## 1. Top-Level Objects

| Object | Required | Purpose |
|--------|----------|---------|
| `schemaVersion` | Yes | Must be `5`. Plain UTF-8 JSON; unknown fields are refused; no comments or trailing commas. |
| `meta` | No | Seed metadata shown on the starting-point card. |
| `career` | Yes | The career definition: year, calendar, rules, history. |
| `FA` | Yes | Formula A: engine manufacturers and teams. |
| `feeder` | Yes | Formula B and C: junior teams per series. |
| `drivers` | Yes | Every driver on day one, any series. |
| `extraCatalogue` | No | Custom drivers of your own (ids 900000–999999). |
| `extraEngineManufacturers` | No | Custom engine suppliers (ids prefixed `mod-`). |
| `juniorEngineManufacturer` | No | The single engine used by all FB/FC cars. |

## 2. `meta`

Only one field is allowed inside `meta`:

| Field | Type | Constraint |
|-------|------|------------|
| `subtitle` | string | Up to 80 characters. Shown on the seed's card under the start year. |

## 3. `career`

| Field | Type | Constraint |
|-------|------|------------|
| `startYear` | number | Whole number, 1950–2200. |
| `summary` | object | Starting-point card info (see below). |
| `calendar` | array | 1–40 rounds, raced in order. From season 2 onward, first 3 and last 3 rounds stay fixed; the rest are shuffled. |
| `regulations` | object | Every rule of the race weekend, engine, car, tyres, and points. |
| `historicalEvents` | array | Scripted events during the career. |
| `historicalAwards` | array | Past awards. |
| `catalogueCareerStats` | object | Career totals keyed by catalogue id. |
| `cataloguePastSeasons` | object | Past season rows keyed by catalogue id. |
| `teamPastSeasons` | object | Team history keyed by brand id. |

### 3.1 `career.summary`

| Field | Type | Constraint |
|-------|------|------------|
| `currentChampionDriverId` | number | Catalogue id of a driver in the FA pool (seat, FREE_AGENT, or RETIRED). |
| `bestDriverIds` | number[] | 1–4 catalogue ids of FA drivers. |
| `bestTeamIds` | number[] | 1–4 FA team ids. |

### 3.2 `career.calendar` entries

| Field | Type | Constraint |
|-------|------|------------|
| `trackId` | number | Circuit id from the Circuits catalogue. Each circuit at most once. |
| `contractEndYear` | number | From `startYear` to 2300. |
| `isSprintWeekend` | boolean | Sprint weekend in the first season (when sprint format is on and `sprintScheduleMode` is `FIXED_COUNT`). |
| `hasFormulaBWeekend` | boolean | Formula B races at this round. |
| `hasFormulaCWeekend` | boolean | Formula C races at this round. |

### 3.3 `career.regulations`

All enum values below are taken from the official documentation. Values outside these lists are refused.

| Field | Valid Values |
|-------|--------------|
| `qualifyingFormat` | `KNOCKOUT_15_10`, `OPEN_20_MIN`, `ONE_SHOT` |
| `sprintFormat` | `OFF`, `TWO_QUALIS`, `ONE_QUALI`, `ONE_QUALI_REVERSE_TOP8`, `ONE_QUALI_REVERSE_TOP10`, `ONE_QUALI_REVERSE_TOP12` |
| `sprintScheduleMode` | `FIXED_COUNT`, `ALL` |
| `mainRacePointsSystem` | `TOP6_CLASSIC`, `TOP8_CLASSIC`, `TOP10_STANDARD`, `TOP10_WINNER_HEAVY`, `TOP12_EXTENDED`, `FULL_FIELD` |
| `sprintPointsSystem` | `TOP8_STANDARD`, `TOP6_COMPACT`, `TOP10_EXTENDED` |
| `driverNumberSystem` | `DRIVER_CHOICE`, `CONSTRUCTOR_STANDINGS`, `DRIVER_STANDINGS` |
| `summerBreak` | `OFF`, `ON` |
| `qualifying.polePositionPoints` | `0`, `1`, `2` |
| `engine.architecture` | `V6`, `V8`, `V10`, `V12`, `NO_ICE` |
| `engine.technology` | `NATURALLY_ASPIRATED`, `TURBO`, `BI_TURBO`, `E_TURBO`, `HEAT_RECOVERY`, `HIGH_EFFICIENCY_COMBUSTION`, `ELECTRIC_DRIVE` |
| `engine.fuel` | `STANDARD_FUEL`, `SUSTAINABLE_FUEL`, `SYNTHETIC_FUEL`, `BIOFUEL`, `HYDROGEN_COMBUSTION`, `NO_FUEL` |
| `engine.electrification` | `COMBUSTION`, `HYBRID_15`, `HYBRID_25`, `HYBRID_30`, `HYBRID_40`, `HYBRID_50`, `HYBRID_60`, `HYBRID_75`, `FULL_ELECTRIC` |
| `performanceModel.engineImportance` | Number, 0.5–2 (1 = balanced) |
| `engineDevelopmentMode` | `FREE`, `FROZEN`, `ADUO`, `OFF_SEASON` |
| `aduoPowerDeficitThreshold` | Number, 0–1 |
| `aduoMetric` | `POWER`, `POWER_DEPLOYMENT`, `DEPLOYMENT` |
| `aduoFreeUpgrade` | `NONE`, `POWER`, `DEPLOYMENT` |
| `powerUnitComponents.engine` | `3`, `4`, `5`, `7`, `8`, `10`, `"UNLIMITED"` |
| `powerUnitComponents.ers` | `3`, `4`, `5`, `7`, `8`, `10`, `"UNLIMITED"` |
| `powerUnitComponents.gearbox` | `3`, `4`, `5`, `7`, `8`, `10`, `"UNLIMITED"` |
| `car.minimumWeightKg` | Number, 300–1500 |
| `budgetCapMEur` | `0` (no cap), `110`, `160`, `200` |
| `aero.dirtyAirSeverity` | Number, 0–1 |
| `tyres.tyreCatalog` | `CLASSIC_ABCD`, `HARD_TO_SUPERSOFT`, `HARD_TO_ULTRASOFT`, `SUPERHARD_TO_HYPERSOFT`, `MODERN` |
| `tyres.compoundsPerWeekend` | `2`, `3`, `4` |
| `tyres.minimumCompoundsInRace` | `1`, `2` |
| `tyres.allocationMode` | `UNLIMITED`, `SOFT_ORIENTED`, `BALANCED` |
| `tyres.compoundWearSpread` | `COMPACT`, `BALANCED`, `WIDE` |
| `tyres.degradationLevel` | `LOW`, `STANDARD`, `HIGH` |
| `race.fastestLapBonus` | `DISABLED`, `POINTS`, `TOP10`, `TOP15` |
| `race.refuellingMode` | `OFF`, `FREE`, `QUALI_START` |
| `race.fuelTankSize` | `COMPACT`, `STANDARD` |
| `race.batteryCapacity` | `COMPACT`, `STANDARD`, `LARGE` |
| `race.virtualSafetyCarMode` | `OFF`, `ON` |
| `race.aeroOvertakeAid` | `NONE`, `DRS` |
| `race.powerOvertakeAid` | `NONE`, `KERS`, `PUSH_TO_PASS`, `OVERTAKE_MODE` |

**Tyre rule cross-check:** the tyre catalogue must hold enough compounds for `compoundsPerWeekend`. An impossible combination fails with `career.regulations.tyres`.

## 4. Formula A (`FA`)

### 4.1 `FA.engineManufacturers`

Keyed by engine supplier id (from the Engines catalogue). Each entry:

| Field | Type | Constraint |
|-------|------|------------|
| `power` | number | 0–100 |
| `deployment` | number | 0–100 (electric deployment) |
| `reliability` | number | 0–100 |

**Works rules** (from the Engines catalogue):

| Supplier | Restriction |
|----------|-------------|
| `rage-powertrains` | Works-only: team 1 (Rage Bull) must be on the grid with it. |
| `mclovin-power` | Works-only: team 4 (McLovin) must be on the grid with it. |
| `voltic-systems` | Any team, but if team 20 (Voltic Racing) is on the grid, it must use this engine too. |
| `jade-dragon-power` | Any team, but if team 21 (Jade Dragon Motorsport) is on the grid, it must use this engine too. |
| `hyubabi-power` | Any team, but if team 22 (Hyubabi Motorsport) is on the grid, it must use this engine too. |
| `audas-power` | Any team, but if team 10 (Audas GP) is on the grid, it must use this engine too. |
| `alba-romea-motori` | Any team, but if team 24 (Alba Romea) is on the grid, it must use this engine too. |
| `porschia-power` | Any team, but if team 25 (Porschia Motorsport) is on the grid, it must use this engine too. |
| `renboat-power` | Any team, but if team 26 (Renboat) is on the grid, it must use this engine too. |
| `lamboressa-motori` | Any team, but if team 27 (Lamboressa Corse) is on the grid, it must use this engine too. |
| `lowtus-power` | Any team, but if team 28 (Lowtus GP) is on the grid, it must use this engine too. |
| `toyoda-power` | Any team, but if team 42 (Toyoda) is on the grid, it must use this engine too. |
| `beemer-power` | Any team, but if team 46 (Beemer Sober) is on the grid, it must use this engine too. |
| `megakrome-gp` | Junior series only (not a Formula A supplier; set via `juniorEngineManufacturer`). |
| `mercury-dynamics`, `burrari-engines`, `hondo-power`, `costworth-power` | No restrictions; any team. |

Suppliers not used by any team on day one stay out and may join later in the career.

### 4.2 `FA.teams`

| Field | Type | Constraint |
|-------|------|------------|
| `id` | number | Formula A brand id (from Teams catalogue). Each brand once. |
| `engineId` | string | Supplier id; must be a key of `engineManufacturers`. |
| `colors` | object | `primary` and `secondary` as `#rrggbb`. |
| `car` | object | Car performance (see below). |
| `reliabilityRating` | number | 0–100. Without it, the team rolls its own. |
| `careerStats` | object | Team totals before the career (optional). |

**Car fields** (all required, 0–100 unless noted):

| Field | Meaning |
|-------|---------|
| `mechanicalGrip` | Slow-corner grip and traction (0–100) |
| `aerodynamics` | Fast-corner downforce (0–100) |
| `tyreConservation` | How gently the car treats tyres (0–100) |
| `driveDifficulty` | Higher is harder to drive; punishes drivers with low adaptability (0–100) |
| `dirtyAirEfficiency` | Higher loses less time following another car (0–100) |
| `balance` | -100 (understeer) to 100 (oversteer) |
| `weightKg` | 300–1500. Weight above the minimum costs time. |

**Constraints:** 2–20 Formula A teams. Every Formula A team must have two drivers (seats 0 and 1).

## 5. Formula B and Formula C (`feeder`)

| Field | Type | Constraint |
|-------|------|------------|
| `FB.teams` | array | 2–20 teams per series. |
| `FC.teams` | array | 2–20 teams per series. |

**Junior team fields:**

| Field | Type | Constraint |
|-------|------|------------|
| `id` | number | Unique in its series; not a Formula A team id. |
| `name` | string | Any name. |
| `countryCode` | string | Two-letter country code (from Countries catalogue). |
| `colors` | object | `primary` and `secondary` as `#rrggbb`. |
| `driverCount` | number | 2 or 3 cars (1 is read as 2). |

**Constraints:** Junior teams are not limited to a catalogue list; you may invent any team. Reusing registry ids from the Junior teams catalogue keeps names and colours consistent with historical records.

### 5.1 `juniorEngineManufacturer`

| Field | Type | Constraint |
|-------|------|------------|
| `power` | number | 0–100 |
| `deployment` | number | 0–100 |
| `reliability` | number | 0–100 |

The single engine all Formula B and C cars use.

## 6. `drivers`

Every entry has exactly one of `seat` (racing on day one) or `status` (not racing on day one).

### 6.1 Required fields

| Field | Type | Constraint |
|-------|------|------------|
| `catalogueId` | number | Required. The driver, from the official catalogue or the seed's `extraCatalogue`. Each catalogue driver appears at most once. |
| `seat` / `status` | Required, one of the two | See below. |

### 6.2 `seat` fields

| Field | Type | Constraint |
|-------|------|------------|
| `series` | string | `FA`, `FB`, or `FC`. |
| `teamId` | number | A team of that series in this seed. |
| `seatIndex` | number | Formula A: 0 or 1. Formula B/C: 0, 1, or 2. |
| `salaryMEur` | number | Salary in millions of euros per season, 0–1000. |
| `yearsRemaining` | number | Seasons left, counting the first season, 0–100. |
| `startSeason` | number | Season the contract started; 1 is the first season of the career, 0 is before it. |

### 6.3 `status` values

| Value | Meaning |
|-------|---------|
| `FREE_AGENT` | Unsigned on day one. Starts in the Formula A pool as a reserve/free agent. With `academyTeamId`, they are that team's academy reserve. |
| `RETIRED` | Retired, kept for history and records pages. |

### 6.4 Optional driver fields

Everything except `catalogueId` and `seat`/`status` is optional; omitted fields keep the value from the driver's catalogue profile.

| Field | Type | Constraint |
|-------|------|------------|
| `age` | number | Age at start, 14–100 (retired drivers may be older, up to 300). |
| `pace`, `consistency`, `wheelToWheel`, `composure`, `tyreManagement`, `wetWeather`, `adaptability`, `feedback` | number | 0–100 driving attributes. |
| `growthBase` | number | 0–100. Potential: how high the driver can still grow. |
| `developmentSpeed` | number | 0–100. How fast they reach their potential. |
| `cliffSpeed` | number | 0–100. How early they decline with age (higher declines earlier; 0 turns decline off). |
| `preferredCarStyle` | number | -100 (understeer) to 100 (oversteer). |
| `ambition` | number | 0–100. Expectations; ambitious drivers get unhappy in poor cars. |
| `reputation` | number | 0–100. Market standing. |
| `happiness` | number | 0–100. Starting morale. |
| `retirementAgeBias` | number | Years added to (or taken from) retirement pressure age. |
| `wants1IfChampion` | boolean | Uses number 1 after winning the title. |
| `number` | number | Race number. |
| `traits` | text[] | Traits from the Traits catalogue; up to four counting circuit and loyalty traits. |
| `firstName`, `lastName`, `code`, `countryCode` | text | Override the name shown in careers of this seed. |
| `academyTeamId` | number | Formula A team whose academy the driver starts in. Not for retired drivers. |
| `superLicencePoints` | number | FB/FC seats only: licence points held at the start. |
| `rookie` | boolean | FB/FC seats only: first season in that series. |
| `careerStats` | object | Totals before the career, per series (`FA`, `FB`, `FC`). |
| `pastSeasons` | array | Season rows before the career (see History section). |

**Note:** Drivers in a Formula B seat lose 2 points in each driving attribute when the career is built. Write them slightly above the desired on-screen level. The game shows attributes on a 0–20 scale: 5 points in the file = 1 point on screen.

### 6.5 Reference-seed junior grid

The reference seed fills every Formula B and Formula C seat on day one. Formula B has nine seats across teams 101–104 (capacities 2, 2, 3, 2); Formula C has six seats across teams 201–203 (capacity 2 each). Official junior drivers are drawn from the 2026 entries in the Drivers catalogue. Custom catalogue driver 900001 is instantiated in an FC seat; defining a driver in extraCatalogue alone does not place that driver in the career roster.

The standalone validate_seed.py checks seat coverage, unique driver identities, custom-driver instantiation, and selected historical-event invariants. It is a project-side validator, not a substitute for GCR's importer.

## 7. History

All history is optional. It fills statistics, records, and award pages from day one.

### 7.1 Driver `pastSeasons`

| Field | Type | Constraint |
|-------|------|------------|
| `year` | number | Season year. |
| `category` | string | `FA` (default), `FB`, or `FC`. |
| `teamId` | number | Formula A brand id or junior registry id. |
| `teamName` | string | For a team the game does not know; used instead of `teamId`. |
| `races`, `position`, `points`, `wins`, `podiums`, `poles`, `fastestLaps` | number | Season totals. |

**Validation:** Rows from the start year or later, rows with more wins than podiums, more podiums than races, and repeated year/series rows are dropped.

### 7.2 `career.teamPastSeasons`

Keyed by brand id: `{ "<brand id>": [ { "year", "races", "position", "points", "wins", "podiums", "poles", "fastestLaps" } ] }`.

### 7.3 `career.catalogueCareerStats` / `career.cataloguePastSeasons`

Same structure as a driver's `careerStats`/`pastSeasons`, keyed by catalogue id, for catalogue drivers who are not in `drivers` (e.g. newcomers who join later).

### 7.4 `career.historicalAwards`

| Field | Type | Constraint |
|-------|------|------------|
| `year` | number | Award year. |
| `type` | string | Driver awards: `WORLD_CHAMPION`, `RUNNER_UP`, `ROOKIE_OF_THE_YEAR`, `POLE_POSITION`, `FASTEST_LAP`, `SPRINT_MASTER`, `DRIVER_OF_THE_YEAR` (winnerId is a catalogue id). Team awards: `TEAM_CHAMPION`, `TEAM_RUNNER_UP`, `FASTEST_PIT_STOP` (winnerId is a brand id, or `winnerName` for unknown teams). |
| `winnerId` | number | Catalogue id (driver awards) or brand id (team awards). |
| `teamId` | number | Team/brand id. |
| `value` | number | Count behind the award (e.g., poles). |
| `category` | string | `FA`, `FB`, or `FC`. |

### 7.5 `career.historicalEvents`

Scripted events during the career. Each needs a unique id (text, up to 120 characters).

| Field | Constraint |
|-------|------------|
| `effectiveYear` | After `startYear`, at most 2300. |

**Event types:**

| Type | Fields | Description |
|------|--------|-------------|
| `TEAM_EXIT` | `announcementYear`, `announcementRound`, `effectiveYear`, `teamId` | A team leaves at end of a season. |
| `TEAM_ENTRY` | `announcementYear`, `announcementRound`, `effectiveYear`, `teamId` | A dormant brand enters. |
| `TEAM_TAKEOVER` | `incomingTeamId`, `outgoingTeamId`, `effectiveYear` | One brand buys another. Two different brands required. |
| `ENGINE_ORDER` | `effectiveYear`, `title`, `description`, `manufacturerStats`, `teamSuppliers`, `requiresEventIds`, `titleManufacturerId`, `titleTeamId` | Sets supplier performance and which team uses which supplier from a year on. |
| `REGULATION_VOTE` | `voteYear`, `voteRound`, `effectiveYear`, `mode`, `kind`, `title`, `description`, `beforeLabel`, `afterLabel`, `winningChoice`, `regulationChanges` or `options` | A rule vote with a historical winner. |

**TEAM event timing rules:**
- `announcementYear`: from `startYear` to the year before `effectiveYear`.
- `announcementRound`: 1–40 (a round past the end of the calendar counts as the last).

**REGULATION_VOTE rules:**
- `voteYear`: from `startYear` to the year before `effectiveYear`.
- `voteRound`: 1–40.
- `title`, `description`, `beforeLabel`, `afterLabel`: text.
- `mode`: `STANDARD` or `ENGINE_REGULATION`.
- `winningChoice`: `FOR` (change comes in) or `AGAINST` (it does not).
- The proposal in `regulationChanges` must differ from the rule currently in force. `winningChoice: FOR` adopts the proposal; `AGAINST` rejects it and leaves the current rule unchanged.

**Vote frequency rules:**
- At most two standard votes a year, or one in a year with an engine formula vote.
- At most one engine formula vote a year, and none while a formula already voted has not come in yet.
- Never two votes on the same rule in the same year.

**Votes the game never holds (cannot be written):** `MINIMUM_WEIGHT`, `ADUO_POWER_THRESHOLD`, `ADUO_METRIC`, `SPRINT_WEEKEND_TOGGLE`, `FASTEST_LAP_POINTS`, `FASTEST_LAP_ELIGIBILITY`, `AERO_RESET`, `ADUO_EMERGENCY`.

## 8. Custom Catalogue Extensions

### 8.1 `extraCatalogue`

Drivers of your own that only exist in careers started with this seed. They behave exactly like official catalogue drivers.

| Field | Required | Constraint |
|-------|----------|------------|
| `id` | Yes | 900000 to 999999, each once. Official catalogue numbers count up from 1, so these never clash. |
| `firstName` | Yes | — |
| `lastName` | Yes | Cannot be empty. |
| `code` | No | 2 to 4 letters. Default: from the surname. |
| `countryCode` | No | Country code (from Countries catalogue). |
| `birthYear` | Yes | 1900 to 2200. |
| `referenceAge` | Yes | 14 to 60: the age the attributes describe, usually the driver's prime. |
| `attributes` | Yes | The eight driving attributes at the reference age, 0–100. |
| `growthBase`, `developmentSpeed`, `cliffSpeed` | Yes | 0–100, as in Driver fields. |
| `preferredCarStyle` | No | -100 to 100, default 0. |
| `ambition` | No | 0–100, default 75. |
| `traits` | No | Default none. |
| `retirementAgeBias` | No | -20 to 20, default 0. |
| `wants1IfChampion` | No | Default true. |
| `debutYear` | No | First racing year, from 14 to 60 years after birth. Default: 16–18 years after birth, varying per career. |

### 8.2 `extraEngineManufacturers`

| Field | Required | Constraint |
|-------|----------|------------|
| `id` | Yes | `mod-` followed by 2–40 lowercase letters, digits, or dashes, each once. |
| `name` | Yes | Up to 40 characters. |
| `color` | Yes | `#rrggbb`. |
| `ownerTeamId` | No | A Formula A brand with no engine of its own in the game, one supplier per brand. Without it, the supplier is independent. |
| `affinities` | No | How well the supplier copes with each engine formula, 0 to 1 (below). Groups: `architecture`, `technology`, `fuel`, `electrification`. Values 0–1 each. Anything left out is generated from the supplier's id. |

## 9. Validation Rules

The game checks the whole file. If something is wrong, it shows the **first field that failed** (e.g. `Invalid seed field: drivers[3].pace`) and nothing is imported.

| Check | Rule |
|-------|------|
| File | UTF-8 JSON, 10 MB max; plain JSON object; `schemaVersion` is 5. |
| Fields | Only known field names, each with the right type. Texts up to 10,000 chars; lists up to 10,000 items; numbers must be finite. |
| `meta` | Only `subtitle`, up to 80 chars. |
| `career.startYear` | 1950–2200, whole number. |
| `career.calendar` | 1–40 rounds; known `trackId`, each once; `contractEndYear` from `startYear` to 2300; weekend flags are boolean. |
| `career.regulations` | Every value from the documented lists; tyre rules fit together; `engineImportance` 0.5–2; `aduoPowerDeficitThreshold` and `dirtyAirSeverity` 0–1; `minimumWeightKg` 300–1500. |
| `career.summary` | Champion and best drivers are FA pool drivers; best teams are FA team ids; 1–4 of each. |
| `FA.teams` | 2–20 teams; known brand ids, each once; `engineId` listed in `engineManufacturers`; car stats 0–100; `balance` -100 to 100; `weightKg` 300–1500; `reliabilityRating` 0–100. Works rules respected. |
| `feeder` | 2–20 teams per series; ids unique and not FA ids; name text; `driverCount` 1–3; colours `#rrggbb`. |
| `drivers` | `catalogueId` from official catalogue or `extraCatalogue`, each once. Exactly one of `seat` and `status`. Seat: series `FA`/`FB`/`FC`; team of that series; seat 0–1 (FA) or 0–2 (FB/FC), each seat once; salary 0–1000; years 0–100; start season 0–1000. Age 14–100 (retired up to 300); attributes 0–100; `preferredCarStyle` -100 to 100. `superLicencePoints`/`rookie` only with FB/FC seat. `academyTeamId` is an FA team, not for retired drivers. |
| `extraCatalogue` | id 900000–999999, each once; non-empty `lastName`; `code` 2–4 letters; `birthYear` 1900–2200; `referenceAge` 14–60; attributes + `growthBase`/`developmentSpeed`/`cliffSpeed` 0–100; `debutYear` 14–60 years after birth. |
| `extraEngineManufacturers` | At most 40; id `mod-` + 2–40 lowercase letters/digits/dashes, each once; name 1–40 chars; `color` `#rrggbb`; `ownerTeamId` a brand with no engine in the game, one supplier per brand; affinities only the four groups with values 0–1. |

## 10. Most Important Rules for Creating Valid Seeds

1. `schemaVersion` must be exactly `5`.
2. Plain JSON only — no comments, no trailing commas.
3. Only known exact field names and case (e.g. `wetWeather`, not `wetweather`).
4. `startYear` must be 1950–2200.
5. Calendar must have 1–40 rounds with unique `trackId`s from the Circuits catalogue.
6. Formula A: 2–20 teams, each with two drivers (seats 0 and 1).
7. Every `engineId` must be a key of `engineManufacturers`; works-team restrictions must be respected.
8. `extraCatalogue` ids must be 900000–999999.
9. `extraEngineManufacturers` ids must be `mod-` prefixed.
10. Each driver `catalogueId` appears once, with exactly one `seat` or `status`.
11. Driver age 14–100 (retired up to 300); attributes 0–100.
12. All ids (teams, engines, circuits, drivers) must exist in the catalogue or career.

## 11. Documented Behaviour vs. Assumptions

**Documented (from official PDFs):** All field names, types, ranges, enums, validation rules, works-team restrictions, catalogue ID requirements, and cross-references listed above.

**Assumptions / unresolved ambiguities:**
- The exact display scale conversion (5 file points = 1 screen point) is documented but the precise rounding is not specified.
- The `debutYear` default ("16 to 18 years after birth, varying per career") has no deterministic formula documented.
- Historical event `manufacturerStats` and `teamSuppliers` structures are referenced in the modding guide but not fully enumerated with field-level constraints.
- The exact behaviour of `CIRCUIT_EXPERT:<trackId>` and `CIRCUIT_HATER:<trackId>` trait application (which sessions, stacking rules) is described qualitatively but not numerically beyond the stated bonuses/penalties.
- No in-game validator or import mechanism is available in this environment, so the seed has undergone structural validation only, not in-game import verification.
