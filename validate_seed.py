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
require(sum(d.get("status") == "RETIRED" for d in drivers) == 189,
        "expected 189 retired/legacy drivers")
require(sum(d.get("status") == "FREE_AGENT" for d in drivers) == 2,
        "expected two free agents")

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
for engine, team_id in (("rage-powertrains", 1), ("mclovin-power", 4), ("audas-power", 10)):
    team = next(t for t in groups["FA"] if t["id"] == team_id)
    require(team["engineId"] == engine, f"works-engine rule broken for {engine}")

for d in drivers:
    for row in d.get("pastSeasons", []):
        require(row["year"] < career["startYear"], "past season is not before career start")
        require(row["wins"] <= row["podiums"] <= row["races"], "inconsistent driver season totals")
        require(row["category"] in ("FA", "FB", "FC"), "invalid past-season category")

summary = career["summary"]
fa_pool = {d["catalogueId"] for d in drivers
           if d.get("status") in ("FREE_AGENT", "RETIRED") or d.get("seat", {}).get("series") == "FA"}
require(summary["currentChampionDriverId"] in fa_pool, "summary champion is not in FA pool")
require(all(x in fa_pool for x in summary["bestDriverIds"]), "invalid summary bestDriverIds")
require(all(x in {t["id"] for t in groups["FA"]} for x in summary["bestTeamIds"]),
        "invalid summary bestTeamIds")

for award in career.get("historicalAwards", []):
    require(award["year"] < career["startYear"], "historical award is not pre-career")
    require(award["category"] in ("FA", "FB", "FC"), "invalid award category")
    require(award["teamId"] in {t["id"] for t in groups["FA"]}, "award references unknown FA team")

print("PASS: UTF-8 JSON and 10 MB limit")
print("PASS: schemaVersion 5, 2026 start, 23-round calendar")
print("PASS: six sprint, fourteen FB and nine FC weekends")
print("PASS: 22 FA, 22 FB and 30 FC seats filled exactly once")
print("PASS: 189 retired/legacy drivers and two free agents")
print("PASS: engine references and works-engine constraints")
print("PASS: summary, historical awards and past-season consistency")
print(f"PASS: {len(drivers)} total driver records")
