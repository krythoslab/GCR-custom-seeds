#!/usr/bin/env python3
"""Structural and selected semantic checks for the GCR schema-v5 reference seed."""
import json, sys
from pathlib import Path

def require(ok, message):
    if not ok:
        raise SystemExit("FAIL: " + message)

raw = Path(sys.argv[1] if len(sys.argv) > 1 else "reference_seed.json").read_bytes()
require(len(raw) <= 10 * 1024 * 1024, "seed exceeds 10 MB")
try:
    data = json.loads(raw.decode("utf-8"))
except (UnicodeDecodeError, json.JSONDecodeError) as exc:
    raise SystemExit("FAIL: invalid UTF-8 JSON: " + str(exc))
require(data.get("schemaVersion") == 5, "schemaVersion must equal 5")
career = data["career"]
# Catalogue career statistics follow the same per-series shape as driver careerStats.
for catalogue_id, series_stats in career.get("catalogueCareerStats", {}).items():
    require(isinstance(series_stats, dict), "catalogueCareerStats entry must be an object")
    require(set(series_stats) <= {"FA", "FB", "FC"}, "catalogueCareerStats must be grouped by series")
    for series, stats in series_stats.items():
        require(isinstance(stats, dict), "catalogueCareerStats series entry must be an object")
        require("races" in stats, "catalogueCareerStats series entry missing races")
        for field in ("races", "wins", "poles", "podiums", "fastestLaps", "points", "championships"):
            if field in stats:
                require(isinstance(stats[field], (int, float)) and stats[field] >= 0, "invalid catalogueCareerStats field " + field)
groups = {"FA": data["FA"]["teams"], "FB": data["feeder"]["FB"]["teams"], "FC": data["feeder"]["FC"]["teams"]}
fa_ids = {t["id"] for t in groups["FA"]}
drivers = data["drivers"]
ids = [d["catalogueId"] for d in drivers]
require(len(ids) == len(set(ids)), "duplicate catalogueId")
require({x["id"] for x in data.get("extraCatalogue", [])} <= set(ids), "custom catalogue driver not instantiated")
occupied = {}
for d in drivers:
    seat, status = d.get("seat"), d.get("status")
    require(bool(seat) != bool(status), "driver must have exactly one seat or status")
    if not seat:
        continue
    series = seat["series"]
    require(series in groups, "unknown series")
    team = next((t for t in groups[series] if t["id"] == seat["teamId"]), None)
    require(team is not None, "driver references wrong-series team")
    cap = 2 if series == "FA" else team["driverCount"]
    require(0 <= seat["seatIndex"] < cap, "seat index exceeds capacity")
    key = (series, seat["teamId"], seat["seatIndex"])
    require(key not in occupied, "duplicate seat " + str(key))
    occupied[key] = d["catalogueId"]
for series, teams in groups.items():
    for team in teams:
        cap = 2 if series == "FA" else team["driverCount"]
        for idx in range(cap):
            require((series, team["id"], idx) in occupied, "unfilled seat")
for d in drivers:
    if d.get("seat", {}).get("series") in ("FB", "FC"):
        require("superLicencePoints" in d and "rookie" in d, "junior metadata missing")
events = career.get("historicalEvents", [])
event_ids = [e["id"] for e in events]
require(len(event_ids) == len(set(event_ids)), "duplicate historical event id")
for e in events:
    if e["type"] == "TEAM_ENTRY":
        require(e["teamId"] not in fa_ids, "TEAM_ENTRY references an active initial team")
    if e["type"] == "REGULATION_VOTE":
        rule = {"ENGINE_DEVELOPMENT_MODE": "engineDevelopmentMode"}.get(e["kind"], e["kind"])
        proposal = e.get("regulationChanges", {}).get(rule)
        require(proposal is not None, "vote proposal missing")
        require(proposal != career["regulations"].get(rule), "vote proposes current rule")
        require(e["winningChoice"] in ("FOR", "AGAINST"), "invalid vote outcome")
require(any(d["catalogueId"] == 900001 and d.get("seat", {}).get("series") == "FC" for d in drivers), "custom driver not seated in FC")
require(any(e["type"] == "TEAM_ENTRY" and e["teamId"] == 20 for e in events), "Voltic entry event missing")
print("PASS: UTF-8 JSON and file-size limit")
print("PASS: schemaVersion 5 and unique driver IDs")
print("PASS: every FA/FB/FC seat filled exactly once")
print("PASS: junior metadata and custom driver instantiation")
print("PASS: historical event IDs and dormant-team entry")
print("PASS: regulation vote proposes a change away from current rule")
print("PASS: " + str(len(drivers)) + " driver records")
