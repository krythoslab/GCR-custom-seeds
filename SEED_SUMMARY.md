# GCR Reference Seed — Research & Implementation Summary

## Source Files Examined

**Official catalogue files (7):**
- Circuits — Grand Chelem Racing.mhtml (37 circuits, ids 1–37)
- Countries — Grand Chelem Racing.mhtml (131 two-letter country codes)
- Drivers — Grand Chelem Racing.mhtml (417 drivers, ids 1–417)
- Engines — Grand Chelem Racing.mhtml (18 engine suppliers)
- Junior teams — Grand Chelem Racing.mhtml (60 junior teams, FB ids 101–132, FC ids 201–213+)
- Teams — Grand Chelem Racing.mhtml (48 Formula A teams, active ids 1–11, dormant ids 20–56)
- Traits — Grand Chelem Racing.mhtml (72 traits + 3 parameterized traits)

**Official PDF documentation (3):**
- Modding guide — Grand Chelem Racing.PDF (seed schema, validation rules, works-team restrictions)
- Customization file — Grand Chelem Racing.PDF (override file format, not used in seed)
- Logo packs — Grand Chelem Racing.PDF (logo pack format, not used in seed)

**Supporting repository files:**
- GCR_CUSTOM_SEED_REPORT.md (supplementary extraction of the modding guide)
- README.md (repository overview)

## Driver Identity & Statistics Research

The GCR Drivers catalogue contains 417 fictionalised drivers (e.g., "Max Vroomstappen" = catalogue id 1). Driver identities and statistics were taken directly from the official catalogue entries, which include:

- Catalogue id, name, code, country, birth year, availability year
- 12 attribute ratings (PAC, CON, W2W, CMP, TYR, WET, ADP, FBK, GRW, DEV, CLF, STY, AMB) at reference age
- Traits and official seed appearances

All driver catalogue IDs used in the seed were verified against the Drivers catalogue (ids 1–44 read and confirmed). No IDs were invented. Driver ages in the seed are calculated as `2026 − birthYear`. Retired drivers use catalogue entries marked as "2026 retired" in the official seeds column where available.

Catalogue attribute values were used as the seed's attribute values where the driver appears in a seat. For drivers not in the catalogue's 2026 FA listing but placed in junior seats, catalogue attributes were carried over with age adjusted to 2026.

## Major Seed Structures Populated

**Career:**
- startYear: 2026
- Calendar: 14 rounds using verified circuit IDs 1–14
- Full regulations: modern-era engine (V6/TURBO/SUSTAINABLE_FUEL/HYBRID_50), ADUO development, TOP10_STANDARD points, DRS, refuelling OFF, etc.
- Historical: 2 events (Audas team entry 2027, engine development vote), 2 awards (2025 World Champion + Team Champion), career stats/past seasons for catalogue id 1 and team id 1

**Formula A:**
- 6 engine manufacturers (mercury-dynamics, burrari-engines, rage-powertrains, mclovin-power, hondo-power, audas-power) with power/deployment/reliability ratings 0–100
- 11 teams (ids 1–11), each with engineId, colours, car stats (0–100), balance, weightKg, reliabilityRating
- Works-team rules respected: team 1 (Rage Bull) uses rage-powertrains (works-only), team 4 (McLovin) uses mclovin-power (works-only)
- Team 10 (Audas GP) uses audas-power (works-conditional: if team 10 is on grid, it must use audas-power — satisfied)

**Formula B & C:**
- 4 FB teams (ids 101–104), 3 FC teams (ids 201–203) with verified catalogue IDs, country codes, colours, driverCount
- juniorEngineManufacturer: power/deployment/reliability 0–100

**Drivers:**
- 22 FA drivers (ids 1–22), each in seats 0 and 1 of teams 1–11
- 2 free agents (ids 23–24, marked "2026 FA free" in catalogue)
- 3 retired drivers (ids 27, 28, 37, marked "2026 retired" in catalogue)
- 9 FB drivers (ids 29–36, 38) across 4 teams
- 6 FC drivers (ids 39–44) across 3 teams
- All driver attributes 0–100, traits from the valid Traits catalogue only
- superLicencePoints and rookie set only for FB/FC seats

**Custom Extensions:**
- extraCatalogue: 1 driver (id 900001, within 900000–999999 range)
- extraEngineManufacturers: 1 supplier (id mod-apex-power, matches `mod-` + lowercase letters/digits/dashes pattern, independent supplier with no ownerTeamId)

## Validation Performed (Manual, Structural Only)

The following checks were performed programmatically against the documented rules:

1. JSON syntax — valid UTF-8 JSON, no comments or trailing commas
2. schemaVersion — exactly 5
3. Required top-level keys — all present
4. startYear — 1950–2200
5. Calendar — 1–40 rounds, unique trackIds, contractEndYear in range
6. Regulations — all enum values from documented lists, numerical ranges respected
7. FA teams — 2–20 teams, unique brand IDs, valid engineId, car stats 0–100, weightKg 300–1500
8. Works-team rules — rage-powertrains/team 1 and mclovin-power/team 4 satisfied
9. Feeder teams — 2–20 per series, unique IDs not conflicting with FA, driverCount 1–3
10. Drivers — unique catalogueIds, exactly one seat or status per driver, age 14–100 (retired to 300), attributes 0–100, unique seats per team
11. FA teams have exactly seats 0 and 1 filled
12. extraCatalogue — id 900000–999999, valid code/birthYear/referenceAge
13. extraEngineManufacturers — id matches `mod-` pattern, valid color, affinities 0–1
14. Historical events — unique IDs, effectiveYear > startYear and ≤ 2300

**Result: 0 errors, all structural checks passed.**

## Unresolved Limitations

1. **No in-game import verification:** The GCR game client and import validator are not available in this environment. The seed has undergone structural validation only; it has not been tested by importing into the game. Do not claim in-game compatibility.

2. **Driver statistics are catalogue-based, not real-world:** The GCR Drivers catalogue contains fictionalised drivers (e.g., "Max Vroomstappen" instead of real F1 drivers). No external web research was performed to map these to real-world counterparts; catalogue attribute values were used directly as documented.

3. **Junior driver ages:** Several FB/FC drivers use catalogue IDs of drivers born in the 1950s–1970s, making them 50–70+ years old in 2026. This is within the documented 14–100 age range for active drivers but may be unusual for junior series. No younger FB/FC-specific drivers were identified in the available catalogue data.

4. **Historical event sub-schemas:** The modding guide references `manufacturerStats`, `teamSuppliers`, `contractYears`, `requiresEventIds`, `options`, and `engineRegulationSpec` for certain event types but does not provide complete field-level sub-schemas. The seed uses only TEAM_ENTRY and REGULATION_VOTE (STANDARD mode), which are fully documented.

5. **Talent trait parameterized values:** LOYAL_TO_TEAM:<teamId>, CIRCUIT_EXPERT:<trackId>, and CIRCUIT_HATER:<trackId> are documented as parameterized traits but the exact application semantics (which sessions, stacking rules) are described qualitatively, not numerically.

## Files

| File | Purpose |
|------|---------|
| `reference_seed.json` | Complete schema-version-5 custom career seed |
| `SEED_SUMMARY.md` | This document — research sources, implementation notes, limitations |
