import json, os, urllib.request, urllib.error
from pathlib import Path
import pytest

DATA = Path(__file__).resolve().parent.parent / "data"
LIVE = os.environ.get("F1_LIVE") == "1"

LIVE_URLS = {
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
}

def load(name):
    """Load a dataset from cache (default) or live API (F1_LIVE=1, simple endpoints only)."""
    if LIVE and name in LIVE_URLS:
        req = urllib.request.Request(LIVE_URLS[name], headers={"User-Agent": "Rahul-F1-Testing-Project/1.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read())
    payload = json.loads((DATA / f"{name}.json").read_text())
    return payload["status"], payload["data"]

@pytest.fixture(scope="session")
def session():
    return load("openf1_sessions_latest")[1][0]

@pytest.fixture(scope="session")
def drivers():
    return load("openf1_drivers_latest")[1]

@pytest.fixture(scope="session")
def laps():
    return load("openf1_laps_latest")[1]

@pytest.fixture(scope="session")
def pits():
    return load("openf1_pit_latest")[1]

@pytest.fixture(scope="session")
def stints():
    return load("openf1_stints_latest")[1]

@pytest.fixture(scope="session")
def weather():
    return load("openf1_weather_latest")[1]

@pytest.fixture(scope="session")
def race_control():
    return load("openf1_race_control_latest")[1]

@pytest.fixture(scope="session")
def positions():
    return load("openf1_position_latest")[1]

@pytest.fixture(scope="session")
def driver_standings():
    _, d = load("jolpica_2024_driverstandings")
    return d["MRData"]["StandingsTable"]["StandingsLists"][0]["DriverStandings"]

@pytest.fixture(scope="session")
def constructor_standings():
    _, d = load("jolpica_2024_constructorstandings")
    return d["MRData"]["StandingsTable"]["StandingsLists"][0]["ConstructorStandings"]

@pytest.fixture(scope="session")
def season_results():
    _, d = load("jolpica_2024_results_all")
    return d["MRData"]["RaceTable"]["Races"]

@pytest.fixture(scope="session")
def sprint_results():
    _, d = load("jolpica_2024_sprint_all")
    return d["MRData"]["RaceTable"]["Races"]
