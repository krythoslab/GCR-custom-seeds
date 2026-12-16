#!/usr/bin/env python3
"""Structural validator for 2026_all_generations.json (GCR schema v5)."""
import json
import sys
from pathlib import Path

def require(ok, message):
    if not ok:
        raise SystemExit("FAIL: " + message)

path = Path(sys.argv[1] if len(sys.argv) > 1 else "2026_all_generations.json")
raw = path.read_bytes()
require(len(raw) <= 10 * 1024 * 1024, "seed exceeds 10 MB")
try:
    data = json.loads(raw.decode("utf-8"))
except (UnicodeDecodeError, json.JSONDecodeError) as exc:
    raise SystemExit("FAIL: invalid UTF-8 JSON: " + str(exc))

require(data.get("schemaVersion") == 5, "schemaVersion must equal 5")
career = data["career"]
require(career["startYear"] == 2026, "startYear must be 2026")
groups = {
    "FA": data["FA"]["teams"],
    "FB": data["feeder"]["FB"]["teams"],
    "FC": data["feeder"]["FC"]["teams"],
}
require((len(groups["FA"]), len(groups["FB"]), len(groups["FC"])) == (11, 11, 10),
        "expected 11 FA, 11 FB and 10 FC teams")
require(len(career["calendar"]) == 23, "expected 23 calendar rounds")
track_ids = [r["trackId"] for r in career["calendar"]]
require(len(track_ids) == len(set(track_ids)), "duplicate calendar track")
require(all(1 <= x <= 37 for x in track_ids), "unknown circuit id")
require(sum(bool(r["isSprintWeekend"]) for r in career["calendar"]) == 6,
        "expected six sprint weekends")
require(sum(bool(r["hasFormulaBWeekend"]) for r in career["calendar"]) == 14,
        "expected fourteen Formula B weekends")
require(sum(bool(r["hasFormulaCWeekend"]) for r in career["calendar"]) == 9,
        "expected nine Formula C weekends")

drivers = data["drivers"]
ids = [d["catalogueId"] for d in drivers]
require(len(ids) == len(set(ids)), "duplicate catalogueId")
by_id = {d["catalogueId"]: d for d in drivers}
require(set(range(1, 23)) <= set(ids), "one or more 2026 FA drivers missing")
require(set(range(272, 294)) <= set(ids), "one or more 2026 F2 drivers missing")
require(set(range(294, 324)) <= set(ids), "one or more 2026 F3 drivers missing")
require(sum(d.get("status") == "RETIRED" for d in drivers) == 263,
        "expected 263 retired/legacy drivers")
require(sum(d.get("status") == "FREE_AGENT" for d in drivers) == 5,
        "expected five free agents")

occupied = {}
for d in drivers:
    seat, status = d.get("seat"), d.get("status")
    require(bool(seat) != bool(status), f"driver {d['catalogueId']} must have exactly one seat or status")
    require(14 <= d["age"] <= 300, f"invalid age for driver {d['catalogueId']}")
    if not seat:
        continue
    series = seat["series"]
    require(series in groups, "unknown series")
    team = next((t for t in groups[series] if t["id"] == seat["teamId"]), None)
    require(team is not None, f"driver {d['catalogueId']} references wrong-series team")
    cap = 2 if series == "FA" else team["driverCount"]
    require(0 <= seat["seatIndex"] < cap, f"seat index exceeds capacity for {d['catalogueId']}")
    key = (series, seat["teamId"], seat["seatIndex"])
    require(key not in occupied, "duplicate seat " + str(key))
    occupied[key] = d["catalogueId"]

for series, teams in groups.items():
    for team in teams:
        cap = 2 if series == "FA" else team["driverCount"]
        for index in range(cap):
            require((series, team["id"], index) in occupied,
                    f"unfilled seat: {series}/{team['id']}/{index}")

require(sum(d.get("seat", {}).get("series") == "FA" for d in drivers) == 22,
        "expected 22 FA seats")
require(sum(d.get("seat", {}).get("series") == "FB" for d in drivers) == 22,
        "expected 22 FB seats")
require(sum(d.get("seat", {}).get("series") == "FC" for d in drivers) == 30,
        "expected 30 FC seats")

engine_map = data["FA"]["engineManufacturers"]
for team in groups["FA"]:
    require(team["engineId"] in engine_map, f"missing engine {team['engineId']}")
for engine, team_id in (("rage-powertrains", 1), ("audas-power", 10)):
    team = next(t for t in groups["FA"] if t["id"] == team_id)
    require(team["engineId"] == engine, f"works-engine rule broken for {engine}")

for d in drivers:
    for row in d.get("pastSeasons", []):
        require(row["year"] < career["startYear"], "past season is not before career start")
        require(row["wins"] <= row["podiums"] <= row["races"], "inconsistent driver season totals")
        require("category" not in row, "omit category: the importer rejects pastSeasons[].category")

summary = career["summary"]
fa_pool = {d["catalogueId"] for d in drivers
           if d.get("status") in ("FREE_AGENT", "RETIRED") or d.get("seat", {}).get("series") == "FA"}
require(summary["currentChampionDriverId"] in fa_pool, "summary champion is not in FA pool")
require(all(x in fa_pool for x in summary["bestDriverIds"]), "invalid summary bestDriverIds")
require(all(x in {t["id"] for t in groups["FA"]} for x in summary["bestTeamIds"]),
        "invalid summary bestTeamIds")

# The 2026 Formula A grid must match the confirmed 2026 team allocation and numbers.
f1_team_by_driver = {
    1: 1, 22: 1, 3: 2, 5: 2, 6: 3, 21: 3, 7: 4, 8: 4,
    9: 5, 10: 5, 12: 6, 16: 6, 13: 7, 14: 7, 15: 8, 4: 8,
    11: 9, 17: 9, 18: 10, 20: 10, 2: 11, 19: 11,
}
f1_numbers = {
    1: 3, 2: 11, 3: 16, 4: 55, 5: 44, 6: 63, 7: 1, 8: 81,
    9: 14, 10: 18, 11: 31, 12: 10, 13: 30, 14: 41, 15: 23,
    16: 43, 17: 87, 18: 27, 19: 77, 20: 5, 21: 12, 22: 6,
}
valid_f1_traits = {
    "RACER", "RAINMASTER", "ICE_COLD", "TYRE_WHISPERER", "METRONOME",
    "ONE_LAP_WONDER", "INTENSE", "CAR_CHAMELEON", "SETUP_SPECIALIST",
    "QUALIFIER", "RESTART_GOD", "RECKLESS", "COLD_TYRES",
    "COMEBACK_KING", "IMMOVABLE_OBJECT",
}
for driver_id, team_id in f1_team_by_driver.items():
    driver = by_id[driver_id]
    require(driver.get("seat", {}).get("series") == "FA",
            f"2026 F1 driver {driver_id} is not seated in FA")
    require(driver["seat"]["teamId"] == team_id,
            f"incorrect 2026 team assignment for F1 driver {driver_id}")
    require(driver.get("number") == f1_numbers[driver_id],
            f"incorrect 2026 race number for F1 driver {driver_id}")
    stats = driver.get("careerStats", {}).get("FA")
    require(isinstance(stats, dict), f"missing FA career history for driver {driver_id}")
    for field in ("wins", "podiums", "poles", "championships"):
        require(isinstance(stats.get(field), int) and stats[field] >= 0,
                f"invalid careerStats.{field} for driver {driver_id}")
    require(stats["wins"] <= stats["podiums"],
            f"career wins exceed podiums for driver {driver_id}")
    for field in ("pace", "consistency", "wheelToWheel", "composure",
                  "tyreManagement", "wetWeather", "adaptability", "feedback",
                  "growthBase", "developmentSpeed", "cliffSpeed"):
        require(isinstance(driver.get(field), int) and 0 <= driver[field] <= 100,
                f"invalid {field} rating for F1 driver {driver_id}")
    require(all(trait in valid_f1_traits for trait in driver.get("traits", [])),
            f"unknown trait for F1 driver {driver_id}")

expected_2025_f1_history = {
    1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 20, 21, 22
}
for driver_id in expected_2025_f1_history:
    require(any(row["year"] == 2025 for row in by_id[driver_id].get("pastSeasons", [])),
            f"missing 2025 F1 season history for driver {driver_id}")
for driver_id in (2, 19):
    require(any(row["year"] == 2024 for row in by_id[driver_id].get("pastSeasons", [])),
            f"missing last F1 season history for driver {driver_id}")

team_history = career.get("teamPastSeasons", {})
require(set(team_history) == {str(x) for x in range(1, 11)},
        "expected 2025 constructor history for the ten 2025 F1 teams")
for team_id, rows in team_history.items():
    row = next((x for x in rows if x["year"] == 2025), None)
    require(row is not None, f"missing 2025 team history for team {team_id}")
    require(row["wins"] <= row["podiums"] <= 2 * row["races"],
            f"inconsistent 2025 team totals for team {team_id}")

for award in career.get("historicalAwards", []):
    require(award["year"] < career["startYear"], "historical award is not pre-career")
    require(award["category"] in ("FA", "FB", "FC"), "invalid award category")
    require(award["teamId"] in {t["id"] for t in groups["FA"]}, "award references unknown FA team")

print("PASS: UTF-8 JSON and 10 MB limit")
print("PASS: schemaVersion 5, 2026 start, 23-round calendar")
print("PASS: six sprint, fourteen FB and nine FC weekends")
print("PASS: 22 FA, 22 FB and 30 FC seats filled exactly once")
print("PASS: 263 retired/legacy drivers and five free agents")
print("PASS: engine references and works-engine constraints")
print("PASS: summary, historical awards and past-season consistency")
print(f"PASS: {len(drivers)} total driver records")
