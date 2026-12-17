# F1 Telemetry & Race Data Testing

Manual + automated testing of Formula 1 data APIs, combining an automobile
engineering background with software testing. Two live public APIs were tested:

- **OpenF1** (`api.openf1.org`) — session telemetry: drivers, laps, pit stops,
  tyre stints, weather, race control, positions
- **Jolpica / Ergast** (`api.jolpi.ca`) — historical results, sprint results,
  driver & constructor championship standings

Snapshot under test: **Yas Marina Circuit race, 6 December 2026** (OpenF1 session
11436, 22 drivers, 1,157 laps) and the full **2024 season** (24 rounds, 479 race
results, 120 sprint results). Responses are cached in `data/` with URL, status
code and response time, so every result below is reproducible offline.

## Headline results

| Check | Result |
|---|---|
| Automated tests (pytest) | **36 tests: 33 passed, 3 xfailed** (known defects, strict) |
| Manual test cases | **48 cases: 40 pass, 5 fail, 3 not run** |
| Championship points recalculation (2024) | **Exact match** for all 24 drivers & 10 constructors (race + sprint points) |
| Sector times sum to lap duration | Exact on all 1,148 complete laps |
| Pit stops vs pit-out laps / stints | 36 = 36; every driver's stints = stops + 1 |
| Fastest lap in session | 87.335s (car 3, lap 36); median lap 90.446s |
| Defects found | 3 data-quality defects + 3 observations (see `defects/defect-log.md`) |

## Top findings

1. **Track-temperature sensor dropout** — one weather sample reports 0.0°C
   mid-race while air temperature is 25.5°C (F1-001, Major).
2. **`i1_speed` missing on 21.1% of laps** (244/1,157), across all drivers —
   a timing-feed completeness problem (F1-003, Major).
3. **`country_code` null for all 22 drivers** (F1-002, Minor).
4. **Inconsistent error contracts** — OpenF1 returns 404 for invalid parameters,
   Jolpica returns 200 with an empty result (F1-004, observation).
5. **Points only reconcile with sprint points included** — race-only sums fall
   short by exactly each driver's sprint points (e.g. Verstappen by 38).

![Lap time distribution](assets/lap_time_distribution.png)
![Missing values by field](assets/missing_values.png)

## What's inside

```
docs/test-plan.md            Test plan: scope, approach, domain oracles, risks
test-cases/                  48 manual cases (Excel + CSV + Markdown)
tests/                       36 automated pytest tests (cached fixtures, live mode optional)
scripts/fetch_data.py        Re-fetch and cache API snapshots (polite rate)
scripts/data_quality_report.py  Profiling: missing values, outliers, consistency, charts
scripts/build_manual_cases.py   Regenerate the manual case pack
reports/                     pytest HTML/JUnit reports, test output, data-quality report
defects/defect-log.md        3 defects + 3 observations with severity and evidence
docs/interview-qa.md         Interview talking points
data/                        Cached API snapshots with provenance
assets/                      Charts
```

## How to run

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# Automated tests (offline, against cached fixtures)
.venv/bin/python -m pytest --html=reports/report.html --self-contained-html

# Re-check simple endpoints against the live APIs
F1_LIVE=1 .venv/bin/python -m pytest

# Refresh the cached snapshots, then rebuild reports/cases
.venv/bin/python scripts/fetch_data.py
.venv/bin/python scripts/data_quality_report.py
.venv/bin/python scripts/build_manual_cases.py
```

## Testing approach

- **Domain oracles:** F1 rules as expected results — points system
  (25-18-15-12-10-8-6-4-2-1 + fastest-lap point), sprint points, two drivers per
  team, stints = pit stops + 1, sector times sum to lap time.
- **Boundary & negative testing:** lap 0 / lap 999, invalid driver/session,
  seasons 1800 and 2099, invalid round — with both APIs' error behaviour recorded.
- **Honest defect handling:** known defects are `xfail(strict=True)` tests, so the
  suite goes red the moment a defect is fixed or changes character.
- **Outlier judgement:** 86 slow laps (>110% of median) classified by cause
  (pit-out, traffic, safety car) instead of being blindly flagged as errors.

## Interview talking points

- Why championship points "failed" until sprint points were included — and why
  investigating before logging a defect matters.
- How cached fixtures make API tests deterministic and CI-friendly.
- Severity vs priority using the sensor-dropout defect.
- Full Q&A in `docs/interview-qa.md`.

## Limitations

- Free public APIs: rate limits and schema may change; `session_key=latest`
  moves on, which is why snapshots are cached with provenance.
- Performance figures are single-request observations, not load tests.
- Session data reflects the APIs' state at fetch time (December 2026).
