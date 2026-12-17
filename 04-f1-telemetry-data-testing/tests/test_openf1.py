import statistics
from collections import Counter
import pytest
from conftest import load

def test_session_schema(session):
    for field in ["session_key", "session_type", "circuit_short_name", "country_name", "year", "date_start"]:
        assert field in session
    assert session["session_type"] == "Race"
    assert isinstance(session["session_key"], int)

def test_drivers_count_and_unique_numbers(drivers):
    assert len(drivers) >= 20
    numbers = [d["driver_number"] for d in drivers]
    assert len(numbers) == len(set(numbers)), "driver numbers must be unique in a session"

def test_driver_acronyms_unique_and_three_letters(drivers):
    acronyms = [d["name_acronym"] for d in drivers]
    assert len(acronyms) == len(set(acronyms))
    assert all(len(a) == 3 and a.isalpha() for a in acronyms)

def test_two_drivers_per_team(drivers):
    counts = Counter(d["team_name"] for d in drivers)
    assert all(v == 2 for v in counts.values()), counts

@pytest.mark.xfail(reason="Defect F1-002: country_code is null for every driver in the cached session", strict=True)
def test_driver_country_code_populated(drivers):
    assert all(d["country_code"] for d in drivers)

def test_laps_volume(laps):
    assert len(laps) > 1000

def test_lap_durations_positive_and_plausible(laps):
    durations = [l["lap_duration"] for l in laps if l["lap_duration"] is not None]
    assert all(60 < d < 180 for d in durations)
    assert 80 < statistics.median(durations) < 100

def test_no_duplicate_driver_lap_records(laps):
    keys = [(l["driver_number"], l["lap_number"]) for l in laps]
    assert len(keys) == len(set(keys))

def test_sector_times_sum_to_lap_duration(laps):
    checked = 0
    for l in laps:
        parts = [l["duration_sector_1"], l["duration_sector_2"], l["duration_sector_3"]]
        if all(p is not None for p in parts) and l["lap_duration"] is not None:
            assert abs(sum(parts) - l["lap_duration"]) < 0.01
            checked += 1
    assert checked > 1000

def test_fastest_lap_belongs_to_entered_driver(laps, drivers):
    fastest = min((l for l in laps if l["lap_duration"]), key=lambda l: l["lap_duration"])
    assert fastest["driver_number"] in {d["driver_number"] for d in drivers}
    assert fastest["lap_duration"] < 90  # Yas Marina race pace sanity bound

def test_speed_trap_values_plausible(laps):
    speeds = [l["st_speed"] for l in laps if l["st_speed"] is not None]
    # Slow laps (traffic, incidents, safety car) legitimately record low trap speeds;
    # the bound catches unit errors / sensor garbage, and the median checks race pace.
    assert all(100 < s < 370 for s in speeds)
    assert 290 < statistics.median(speeds) < 340

@pytest.mark.xfail(reason="Defect F1-003: i1_speed missing on >20% of laps", strict=True)
def test_i1_speed_completeness(laps):
    missing = sum(1 for l in laps if l["i1_speed"] is None)
    assert missing / len(laps) < 0.05

def test_pit_stop_count_matches_pit_out_laps(pits, laps):
    assert len(pits) == sum(1 for l in laps if l["is_pit_out_lap"])

def test_pit_stop_durations_sane(pits):
    for p in pits:
        assert 1.5 <= p["stop_duration"] <= 15
        assert p["lane_duration"] >= p["stop_duration"]
        assert p["lap_number"] >= 1

def test_stints_equal_pit_stops_plus_one(stints, pits):
    stint_counts = Counter(s["driver_number"] for s in stints)
    pit_counts = Counter(p["driver_number"] for p in pits)
    for driver, count in stint_counts.items():
        assert count == pit_counts.get(driver, 0) + 1

def test_stint_compounds_and_spans_valid(stints):
    assert {s["compound"] for s in stints} <= {"SOFT", "MEDIUM", "HARD", "INTERMEDIATE", "WET"}
    for s in stints:
        assert s["lap_end"] >= s["lap_start"] >= 1
        assert s["tyre_age_at_start"] >= 0

def test_weather_ranges(weather):
    for w in weather:
        assert 0 <= w["humidity"] <= 100
        assert 900 <= w["pressure"] <= 1100
        assert 0 <= w["wind_direction"] <= 360
        assert -10 <= w["air_temperature"] <= 50
        assert w["rainfall"] in (0, 1)

@pytest.mark.xfail(reason="Defect F1-001: one weather record has track_temperature 0.0 (sensor dropout)", strict=True)
def test_track_temperature_plausible(weather):
    assert all(10 <= w["track_temperature"] <= 70 for w in weather)

def test_race_control_categories(race_control):
    assert {r["category"] for r in race_control} <= {"Flag", "SafetyCar", "SessionStatus", "Other", "CarEvent", "Drs"}
    assert any(r["flag"] == "CHEQUERED" for r in race_control)

def test_positions_within_grid_size(positions, drivers):
    assert min(p["position"] for p in positions) == 1
    assert max(p["position"] for p in positions) == len(drivers)

@pytest.mark.parametrize("probe", [
    "probe_openf1_invalid_driver",
    "probe_openf1_invalid_session",
    "probe_openf1_lap_zero",
    "probe_openf1_lap_999",
])
def test_openf1_invalid_parameters_return_404(probe):
    status, data = load(probe)
    assert status == 404
    assert data.get("detail") == "No results found."
