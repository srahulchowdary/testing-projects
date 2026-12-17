"""Fetch and cache F1 API snapshots used by the tests (polite rate, stdlib only).

Usage: python scripts/fetch_data.py
Writes data/<name>.json with {url, status, response_time_s, data}.
"""
import json, time, urllib.request, urllib.error
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
ENDPOINTS = {
    "openf1_sessions_latest": "https://api.openf1.org/v1/sessions?session_key=latest",
    "openf1_drivers_latest": "https://api.openf1.org/v1/drivers?session_key=latest",
    "openf1_laps_latest": "https://api.openf1.org/v1/laps?session_key=latest",
    "openf1_pit_latest": "https://api.openf1.org/v1/pit?session_key=latest",
    "openf1_stints_latest": "https://api.openf1.org/v1/stints?session_key=latest",
    "openf1_weather_latest": "https://api.openf1.org/v1/weather?session_key=latest",
    "openf1_race_control_latest": "https://api.openf1.org/v1/race_control?session_key=latest",
    "openf1_position_latest": "https://api.openf1.org/v1/position?session_key=latest",
    "jolpica_2024_driverstandings": "https://api.jolpi.ca/ergast/f1/2024/driverstandings.json",
    "jolpica_2024_constructorstandings": "https://api.jolpi.ca/ergast/f1/2024/constructorstandings.json",
    "jolpica_2024_races": "https://api.jolpi.ca/ergast/f1/2024.json?limit=100",
    "jolpica_2024_r24_pitstops": "https://api.jolpi.ca/ergast/f1/2024/24/pitstops.json?limit=100",
    "jolpica_2024_r24_laps": "https://api.jolpi.ca/ergast/f1/2024/24/laps.json?limit=100",
    "jolpica_2024_r24_results": "https://api.jolpi.ca/ergast/f1/2024/24/results.json",
    "probe_openf1_invalid_driver": "https://api.openf1.org/v1/drivers?session_key=latest&driver_number=999",
    "probe_openf1_invalid_session": "https://api.openf1.org/v1/drivers?session_key=99999999",
    "probe_openf1_invalid_endpoint": "https://api.openf1.org/v1/nonexistent?session_key=latest",
    "probe_openf1_lap_zero": "https://api.openf1.org/v1/laps?session_key=latest&lap_number=0",
    "probe_openf1_lap_999": "https://api.openf1.org/v1/laps?session_key=latest&lap_number=999",
    "probe_jolpica_invalid_season": "https://api.jolpi.ca/ergast/f1/1800/driverstandings.json",
    "probe_jolpica_future_season": "https://api.jolpi.ca/ergast/f1/2099/driverstandings.json",
    "probe_jolpica_invalid_driver": "https://api.jolpi.ca/ergast/f1/drivers/notadriver.json",
    "probe_jolpica_invalid_round": "https://api.jolpi.ca/ergast/f1/2024/99/results.json",
}

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Rahul-F1-Testing-Project/1.0"})
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read()), round(time.time()-start, 3)
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read()), round(time.time()-start, 3)

def fetch_paginated(name, base_url, table, list_key, merge_key):
    merged, total = {}, None
    for offset in range(0, 600, 100):
        status, data, _ = get(f"{base_url}?limit=100&offset={offset}")
        total = int(data["MRData"]["total"])
        for race in data["MRData"][table]["Races"]:
            k = race["round"]
            if k not in merged:
                merged[k] = {**race, list_key: list(race[list_key])}
            else:
                merged[k][list_key] += race[list_key]
        time.sleep(0.4)
        if sum(len(r[list_key]) for r in merged.values()) >= total:
            break
    races = [merged[k] for k in sorted(merged, key=int)]
    payload = {"url": f"{base_url}?limit=100 (paginated, merged)", "status": 200,
               "data": {"MRData": {"total": str(total), table: {"season": "2024", "Races": races}}}}
    (DATA/f"{name}.json").write_text(json.dumps(payload, indent=1))
    print(name, "races", len(races), "rows", sum(len(r[list_key]) for r in races))

if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    for name, url in ENDPOINTS.items():
        status, data, dt = get(url)
        (DATA/f"{name}.json").write_text(json.dumps(
            {"url": url, "status": status, "response_time_s": dt, "data": data}, indent=1))
        print(name, status, f"{dt}s")
        time.sleep(0.4)  # be polite to free public APIs
    fetch_paginated("jolpica_2024_results_all", "https://api.jolpi.ca/ergast/f1/2024/results.json",
                    "RaceTable", "Results", "round")
    fetch_paginated("jolpica_2024_sprint_all", "https://api.jolpi.ca/ergast/f1/2024/sprint.json",
                    "RaceTable", "SprintResults", "round")
