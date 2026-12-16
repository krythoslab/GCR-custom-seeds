# GCR Reference Seed — Validation Report

## Scope

This is project-side structural and selected semantic validation against schema-v5 documentation and catalogues. It is not an in-game import test; no game client or importer is available here.

## Corrections in this revision

- Filled all nine Formula B seats across teams 101–104.
- Filled all six Formula C seats across teams 201–203.
- Added official 2026 junior drivers: FB catalogue IDs 272–280; FC IDs 294–298.
- Instantiated custom driver 900001 in an FC seat and set debutYear to 2026.
- Replaced the incorrect Audas entry event (Audas is already on the starting grid) with a 2027 entry for dormant brand 20, Voltic Racing; added its catalogue supplier voltic-systems to FA.engineManufacturers.
- Corrected the standard engine-development vote: current mode is ADUO, proposal is FROZEN, outcome is AGAINST. The proposal differs from the current rule; rejection leaves ADUO in force.

## Checks performed in the commit preparation workflow

| Check | Result |
|---|---|
| UTF-8 JSON parse and file size | PASS |
| schemaVersion 5 | PASS |
| Driver catalogue ID uniqueness | PASS |
| All 22 FA seats filled exactly once | PASS |
| All 9 FB seats filled exactly once | PASS |
| All 6 FC seats filled exactly once | PASS |
| Junior seats within declared team capacities | PASS |
| Junior metadata present | PASS |
| Custom catalogue driver 900001 instantiated | PASS |
| Custom debut year compatible with 2026 start | PASS |
| Historical event IDs unique | PASS |
| TEAM_ENTRY references dormant brand 20, not an initial FA team | PASS |
| Voltic supplier definition present | PASS |
| Regulation vote proposal differs from current rule | PASS |

A repeatable validator is included as validate_seed.py. Run with:

```bash
python3 validate_seed.py
```

It uses only the Python standard library. It has been added to the repository; running it in a local Python environment remains a separate verification step.

## Grid

| Series | Teams | Seats | Drivers seated |
|---|---:|---:|---:|
| Formula A | 11 | 22 | 22 |
| Formula B | 4 | 9 | 9 |
| Formula C | 3 | 6 | 6 |
| **Total** | **18** | **37** | **37** |

Two FA free agents and three retired drivers remain in addition to the 37 seated drivers. Total driver records: 42.

## Historical event semantics

The initial FA grid contains team IDs 1–11. The 2027 TEAM_ENTRY references dormant brand 20 (Voltic Racing), not a starting-grid team. Its catalogue supplier, voltic-systems, is defined in FA.engineManufacturers.

The starting engine-development mode is ADUO. The 2026 standard vote proposes FROZEN; winningChoice is AGAINST, so the proposal is rejected and ADUO remains in force.

## Limitations

1. No actual GCR import has been performed. Structural checks cannot prove acceptance by undocumented runtime validation.
2. The validator covers documented rules and selected semantic invariants; it is not a complete reimplementation of the game's private validator.
3. Formula B drivers receive the documented in-game two-point attribute adjustment. Catalogue values are retained in the seed rather than pre-adjusted.
4. Some historical-event nested structures remain incompletely documented.

## Files

- reference_seed.json — corrected schema-v5 reference seed.
- REFERENCE_SEED_GUIDE.md — guide with junior-grid and historical-event clarifications.
- VALIDATION_REPORT.md — this report.
- validate_seed.py — repeatable project-side structural/semantic validator.
