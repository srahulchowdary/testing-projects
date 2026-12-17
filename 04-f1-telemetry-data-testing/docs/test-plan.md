# Test Plan — F1 Telemetry & Race Data APIs

## 1. Objective
Verify that Formula 1 session/telemetry data (OpenF1) and historical results/standings
data (Jolpica/Ergast) are accurate, consistent and robust enough for dashboards,
analysis and fan-facing applications — combining automotive domain knowledge with
manual and automated testing.

## 2. Scope
**In scope**
- OpenF1: sessions, drivers, laps, pit, stints, weather, race control, position, intervals
- Jolpica/Ergast: 2024 races, results, sprint results, driver/constructor standings, pit stops, lap times
- Functional, data-accuracy, boundary, negative, consistency and performance-observation testing

**Out of scope**
- Live timing latency during a race (tested on completed-session snapshots)
- Car telemetry channels (throttle/brake/RPM streams) beyond lap/sector/speed data
- Load/stress testing of third-party public APIs (only single-request timing observations)

## 3. Test approach
- **Manual:** 48 test cases (`test-cases/`) executed against a cached live snapshot;
  actual results recorded honestly, including 5 failures.
- **Automated:** 36 pytest tests (`tests/`) running offline against cached fixtures
  by default; `F1_LIVE=1` re-checks simple endpoints live. Known defects are marked
  `xfail(strict=True)` so a fix is detected immediately.
- **Data quality:** profiling script (`scripts/data_quality_report.py`) producing
  missing-value, outlier and consistency analysis with charts.
- **Domain oracles:** F1 rules used as expected results — points system
  (25-18-15-12-10-8-6-4-2-1 + fastest-lap point), sprint points, stints = stops + 1,
  sector times sum to lap time, two drivers per team.

## 4. Entry / exit criteria
- Entry: APIs reachable, snapshot cached with URLs/status/response times.
- Exit: all P1 cases executed, defects logged with severity, automated suite green
  (excluding documented xfails), results reproducible offline.

## 5. Risks
- Free public APIs: rate limits, schema changes, `session_key=latest` moving target —
  mitigated by caching snapshots with provenance.
- Practice/historical data may contain sensor dropouts — treated as findings, not hidden.
- 2026 grid/session data reflects the APIs' current state at fetch time (Dec 2026).

## 6. Deliverables
Test plan, manual cases (Excel/CSV/Markdown), automated suite + HTML/JUnit reports,
data-quality report with charts, defect log, interview Q&A.
