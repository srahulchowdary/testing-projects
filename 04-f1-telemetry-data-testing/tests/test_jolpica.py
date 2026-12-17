from collections import defaultdict
import pytest
from conftest import load

def test_standings_positions_sequential(driver_standings):
    assert [int(d["position"]) for d in driver_standings] == list(range(1, len(driver_standings) + 1))

def test_standings_points_monotonic(driver_standings):
    points = [float(d["points"]) for d in driver_standings]
    assert all(points[i] >= points[i + 1] for i in range(len(points) - 1))

def test_championship_points_recalculation(driver_standings, season_results, sprint_results):
    """Standings points must equal race points + sprint points summed over the season."""
    calc = defaultdict(float)
    for race in season_results:
        for r in race["Results"]:
            calc[r["Driver"]["driverId"]] += float(r["points"])
    for race in sprint_results:
        for r in race["SprintResults"]:
            calc[r["Driver"]["driverId"]] += float(r["points"])
    for d in driver_standings:
        assert float(d["points"]) == calc[d["Driver"]["driverId"]], d["Driver"]["driverId"]

def test_wins_match_race_results(driver_standings, season_results):
    wins = defaultdict(int)
    for race in season_results:
        for r in race["Results"]:
            if r["position"] == "1":
                wins[r["Driver"]["driverId"]] += 1
    for d in driver_standings:
        assert int(d["wins"]) == wins[d["Driver"]["driverId"]]

def test_constructor_points_recalculation(constructor_standings, season_results, sprint_results):
    calc = defaultdict(float)
    for race in season_results:
        for r in race["Results"]:
            calc[r["Constructor"]["constructorId"]] += float(r["points"])
    for race in sprint_results:
        for r in race["SprintResults"]:
            calc[r["Constructor"]["constructorId"]] += float(r["points"])
    for c in constructor_standings:
        assert float(c["points"]) == calc[c["Constructor"]["constructorId"]]

def test_season_structure(season_results):
    assert len(season_results) == 24
    assert sum(len(r["Results"]) for r in season_results) == 479
    assert [int(r["round"]) for r in season_results] == list(range(1, 25))

def test_points_values_are_valid_f1_scores(season_results):
    valid = {0, 1, 2, 4, 6, 8, 10, 12, 15, 18, 25}  # base race points
    for race in season_results:
        for r in race["Results"]:
            pts = float(r["points"])
            # +1 fastest-lap point can apply to top-10 finishers
            assert pts in valid or (pts - 1) in valid, (race["round"], r["Driver"]["driverId"], pts)

def test_every_race_has_a_winner(season_results):
    for race in season_results:
        assert sum(1 for r in race["Results"] if r["position"] == "1") == 1

@pytest.mark.parametrize("probe", [
    "probe_jolpica_invalid_season",
    "probe_jolpica_future_season",
    "probe_jolpica_invalid_driver",
    "probe_jolpica_invalid_round",
])
def test_jolpica_invalid_parameters_return_empty_200(probe):
    """Documented behaviour (observation F1-004): Jolpica returns 200 + empty, unlike OpenF1's 404."""
    status, data = load(probe)
    assert status == 200
    assert data["MRData"]["total"] == "0"
