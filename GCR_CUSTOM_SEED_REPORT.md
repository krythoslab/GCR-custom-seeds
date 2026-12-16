GCR CUSTOM SEED REPORT (from 3 official PDFs)

SEED JSON — schemaVersion 5 required; plain UTF-8 JSON <=10 MB; unknown fields refused; no comments/trailing commas.
Top level: meta{subtitle <=80 ch}, career(required), FA{engineManufacturers, teams}(required), feeder{FB.teams, FC.teams}(required), drivers(required), extraCatalogue, extraEngineManufacturers, juniorEngineManufacturer(optional).

career: startYear 1950-2200; calendar 1-40 rounds {trackId unique circuit id, contractEndYear startYear-2300, isSprintWeekend, hasFormulaBWeekend, hasFormulaCWeekend}; regulations {qualifyingFormat, sprintFormat, sprintScheduleMode, mainRacePointsSystem, sprintPointsSystem, driverNumberSystem, summerBreak, qualifying.polePositionPoints 0-2, engine {architecture V6/V8/V10/V12/NO_ICE, technology NATURALLY_ASPIRATED/TURBO/BI_TURBO/E_TURBO/HEAT_RECOVERY/HIGH_EFFICIENCY_COMBUSTION/ELECTRIC_DRIVE, fuel STANDARD_FUEL/SUSTAINABLE_FUEL/SYNTHETIC_FUEL/BIOFUEL/HYDROGEN_COMBUSTION/NO_FUEL, electrification COMBUSTION/HYBRID_15/25/30/40/50/60/75/FULL_ELECTRIC}, performanceModel.engineImportance 0.5-2, engineDevelopmentMode FREE/FROZEN/ADUO/OFF_SEASON, aduoPowerDeficitThreshold 0-1, aduoMetric POWER/POWER_DEPLOYMENT/DEPLOYMENT, aduoFreeUpgrade NONE/POWER/DEPLOYMENT, powerUnitComponents {engine,ers,gearbox 3/4/5/7/8/10/UNLIMITED}, car.minimumWeightKg 300-1500, budgetCapMEur 0/110/160/200, aero.dirtyAirSeverity 0-1, tyres {tyreCatalog CLASSIC_ABCD/HARD_TO_SUPERSOFT/HARD_TO_ULTRASOFT/SUPERHARD_TO_HYPERSOFT/MODERN, compoundsPerWeekend 2-4, minimumCompoundsInRace 1-2, allocationMode UNLIMITED/SOFT_ORIENTED/BALANCED, compoundWearSpread COMPACT/BALANCED/WIDE, degradationLevel LOW/STANDARD/HIGH}, race {fastestLapBonus DISABLED/POINTS/TOP10/TOP15, refuellingMode OFF/FREE/QUALI_START, fuelTankSize COMPACT/STANDARD, batteryCapacity COMPACT/STANDARD/LARGE, virtualSafetyCarMode OFF/ON, aeroOvertakeAid NONE/DRS, powerOvertakeAid NONE/KERS/PUSH_TO_PASS/OVERTAKE_MODE}}; historicalEvents, historicalAwards, catalogueCareerStats, cataloguePastSeasons, teamPastSeasons optional.

FA.teams: 2-20; id brand id once; engineId key of engineManufacturers; colors {primary,secondary #rrggbb}; car {mechanicalGrip,aerodynamics,tyreConservation,driveDifficulty,dirtyAirEfficiency,balance -100..100,weightKg 300-1500}; reliabilityRating 0-100; careerStats. engineManufacturers {power,deployment,reliability 0-100}; works rules: works-only suppliers (Rage Powertrains, McLovin) need their own team on grid running it; suppliers with own team must have that team run their engine. feeder FB/FC: 2-20/series; id unique not FA id; name; countryCode; colors #rrggbb; driverCount 2 or 3 (1 read as 2). juniorEngineManufacturer {power,deployment,reliability 0-100}.

drivers: catalogueId required (official catalogue or extraCatalogue); exactly one of seat {series FA/FB/FC, teamId, seatIndex FA 0-1/FB-FC 0-2, salaryMEur 0-1000, yearsRemaining 0-100, startSeason 0-1000} or status FREE_AGENT/RETIRED; age 14-100 (retired to 300); attributes 0-100: pace, consistency, wheelToWheel, composure, tyreManagement, wetWeather, adaptability, feedback, growthBase, developmentSpeed, cliffSpeed, preferredCarStyle -100..100, ambition, reputation, happiness, retirementAgeBias, wants1IfChampion, number, traits; firstName/lastName/code/countryCode; academyTeamId (FA team, not retired); superLicencePoints/rookie (FB/FC only); careerStats per series; pastSeasons [{year,category FA/FB/FC,teamId or teamName,races,position,points,wins,podiums,poles,fastestLaps}] (rows >=startYear, wins>podiums, podiums>races, duplicate year/series dropped).

extraCatalogue: id 900000-999999 once; lastName non-empty; code 2-4 letters; countryCode (CATALOG.md); birthYear 1900-2200; referenceAge 14-60; attributes + growthBase/developmentSpeed/cliffSpeed 0-100; preferredCarStyle -100..100 (def 0); ambition 0-100 (def 75); retirementAgeBias -20..20 (def 0); wants1IfChampion (def true); debutYear 14-60 yrs after birth. extraEngineManufacturers: <=40; id "mod-" + 2-40 lowercase letters/digits/dashes once; name 1-40 ch; color #rrggbb; ownerTeamId (brand with no game engine, one supplier per brand); affinities {architecture,technology,fuel,electrification} 0-1 each.

HISTORY: teamPastSeasons {brandId:[{year,races,position,points,wins,podiums,poles,fastestLaps}]}; catalogueCareerStats/cataloguePastSeasons keyed by catalogue id; historicalAwards {year,type WORLD_CHAMPION/RUNNER_UP/ROOKIE_OF_THE_YEAR/POLE_POSITION/FASTEST_LAP/SPRINT_MASTER/DRIVER_OF_THE_YEAR/TEAM_CHAMPION/TEAM_RUNNER_UP/FASTEST_PIT_STOP,winnerId,teamId,value,category}; historicalEvents {id unique <=120 ch, effectiveYear >startYear <=2300; TEAM_EXIT/TEAM_ENTRY/TEAM_TAKEOVER/ENGINE_ORDER/REGULATION_VOTE; votes max 2 standard/yr, 1 engine/yr, never same rule twice/yr, vote must change rule}.

VALIDATION: first failing field names its path; schemaVersion!=5 fails; duplicate/unknown trackId; tyre catalogue too few compounds; drivers catalogueId unknown/duplicated, seat+status both or neither, duplicate seat, wrong-series teamId, salary/years out of range; FA.teams engineId missing or works-rule breach; extraCatalogue id outside 900000-999999 or repeated; extraEngineManufacturers id missing mod- prefix/caps/spaces/repeated, ownerTeamId brand already has engine.

CUSTOMIZATION FILE — overrides only; invalid values silently skipped; never change ids; driverIdSystem "catalogue". drivers {id: firstName,lastName,code 3 letters,countryCode 2-letter,number 1-99}; teams {id:name,countryCode,colors.primary/secondary #rrggbb}; engineManufacturers {id:name,color #rrggbb}; tracks {id:name,gpName,code 3 letters}; series FA/FB/FC {name,abbreviation 1-4 letters/digits,color}; ima {name<=8 ch,fullName<=60 ch}; logoDataUrl base64 PNG/JPEG/WebP <=72,000 ch; logoWidthPercent/logoHeightPercent 50-150; colours 6 digits (#fff skipped).

LOGO PACK — ZIP/RAR; exactly one manifest.json <=256 KB; format "gcr-logo-pack", version 1; teams/engines/series/ima map ids to relative paths (/ separator, no leading /, no ..); ids must exist in career (unknown id rejects whole pack); PNG/JPEG/WebP (.png/.jpg/.jpeg/.webp), each <=10 MB, archive <=100 MB; game trims transparent margins, caps longest side at 128 px, 90% display for wide logos (>=1.5:1) else 80%; at least one image must match (case-insensitive).

MOST IMPORTANT RULES: schemaVersion 5; plain JSON no comments; only known exact field names/case; startYear 1950-2200; calendar 1-40 unique trackIds; FA 2-20 teams with two seats 0-1 each; engineId in engineManufacturers + works rules; extraCatalogue ids 900000-999999; extraEngineManufacturers ids mod-*; each driver catalogueId once, exactly one seat or status; age 14-100, attributes 0-100; all ids must exist in catalogue/career.


## Importer feedback correction — Max Vroomstappen (catalogue ID 1)

A real GCR import attempt rejected the original flat object at
`career.catalogueCareerStats.1.races`. The seed's existing driver-level
`careerStats` records are grouped by series (`FA`, `FB`, `FC`), so the
catalogue-level record has been changed to the same per-series shape:

```json
"catalogueCareerStats": {
  "1": {
    "FA": {
      "races": 233,
      "wins": 71,
      "poles": 48,
      "podiums": 127,
      "fastestLaps": 36,
      "points": 3444.5,
      "championships": 4
    }
  }
}
```

The seed starts in 2026, so these are Max Verstappen's Formula 1 career totals
through the end of 2025, not totals including the 2026 season. Catalogue ID 1
is Max Vroomstappen, the GCR catalogue's fictionalised Max Verstappen entry.

Research cross-checks:
- F1 official driver profile (career totals as currently published):
  https://www.formula1.com/en/drivers/max-verstappen
- 2025 career totals through the end of 2025 (233 starts, 71 wins, 127 podiums,
  48 poles, 36 fastest laps, 3,444.5 points, four titles):
  https://gpracingstats.com/drivers/max-verstappen/
- 2025 sprint record (13 sprint wins through 2025):
  https://gpracingstats.com/drivers/max-verstappen/sprint/
- F1 official 2025 classification:
  https://www.fia.com/events/fia-formula-one-world-championship/season-2025/2025-classifications

Schema interpretation: the importer error establishes that the old flat
`races` property was invalid at the catalogue-ID level. The per-series
nesting is inferred from the accepted driver-level `careerStats` structure
already present in this seed. It still requires confirmation by a fresh GCR
import. The validator now checks this inferred nesting and non-negative
numeric values; it is not a substitute for the GCR importer.


## Follow-up importer result — catalogueCareerStats schema unresolved

A second real GCR import rejected the inferred per-series structure at
`career.catalogueCareerStats.1.FA`. This demonstrates that nesting the
catalogue-ID entry under `FA` is also invalid. The earlier flat structure was
rejected at `.1.races`.

The previous implementation's per-series schema was an inference from
`drivers[].careerStats`, not a documented fact. It has been withdrawn rather
than repeatedly guessing field names. `career.catalogueCareerStats` is
optional according to the extracted modding-guide summary, so the entire
optional field has now been omitted from the reference seed. The existing
`career.cataloguePastSeasons` record for catalogue ID 1 (2025 FA season)
is retained.

The researched lifetime figures are preserved in this report only, not
misrepresented as accepted seed fields. Reintroduce catalogue career totals
only after the exact field schema is confirmed from the official guide or a
known-good seed/export.


## Follow-up importer result — cataloguePastSeasons

The next GCR import rejected
`career.cataloguePastSeasons.1[].category`. The report's earlier
documentation described the cataloguePastSeasons map only as keyed by
catalogue ID; it did not establish its row schema. The `category` field was
copied from the documented driver-level `pastSeasons` shape without proof
that catalogue-level rows share that schema.

To avoid another unsupported field-name guess, the optional
`career.cataloguePastSeasons` property has been removed from the reference
seed. The Max Vroomstappen 2025 season record that was removed is preserved
below for later restoration once the catalogue-level schema is established:

```json
{
  "year": 2025,
  "category": "FA",
  "teamId": 1,
  "races": 22,
  "position": 1,
  "points": 452,
  "wins": 9,
  "podiums": 15,
  "poles": 11,
  "fastestLaps": 6
}
```

The lifetime statistics and this 2025 season record remain research/reference
data in this report; they are not currently serialized into unsupported seed
fields. The next import should establish whether the importer progresses past
this optional section.
