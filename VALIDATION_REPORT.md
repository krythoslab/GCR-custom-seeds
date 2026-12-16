# Validation Report — 2026 All-Generations Seed

## Static checks

Run:

```bash
python validate_seed.py
```

The validator is scoped to `2026_all_generations.json` and checks:

- UTF-8 JSON, schema version 5 and the 10 MB file-size limit.
- 2026 career start and 23 unique known circuit IDs.
- Six sprint weekends, 14 Formula B weekends and 9 Formula C weekends.
- 11 Formula A teams, 11 Formula B teams and 10 Formula C teams.
- Complete, unique occupancy of 22 FA, 22 FB and 30 FC seats.
- Exactly 263 retired/legacy drivers and five free agents.
- Unique catalogue IDs and valid driver age ranges.
- Formula A engine references and the Rage, McLovin and Audas works-engine constraints.
- Starting summary IDs, historical award references and pre-career driver season rows.

## Executed structural audit

The committed JSON was independently re-read and checked after the final feeder-calendar correction. Results: 342 unique driver IDs; 22/22/30 occupied FA/FB/FC seats; 263 retired/legacy records; five free agents; 11/11/10 teams; 23 unique rounds; six sprint weekends; 14 FB weekends; nine FC weekends; valid engine references; and the active Rage and Audas works-engine constraints satisfied.

## Importer status

No claim is made that the game importer has accepted the file. The validator is a project-side structural check; only importing the JSON through Grand Chelem Racing can confirm the private importer accepts every field.
