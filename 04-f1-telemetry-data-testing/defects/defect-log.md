# Defect & Observation Log — F1 Telemetry & Race Data

All findings are from real API responses cached in `data/` (OpenF1 latest race:
Yas Marina Circuit, 6 Dec 2026, session 11436; Jolpica 2024 season).
Automated regression tests for F1-001 to F1-003 are marked `xfail(strict=True)`.

---

## F1-001 — Track temperature sensor dropout (0.0°C)
- **Severity:** Major (data quality) · **Priority:** P2 · **Status:** Open
- **Where:** OpenF1 `GET /v1/weather?session_key=latest`
- **Steps:** Fetch weather for the session; inspect `track_temperature` range.
- **Expected:** Plausible track temperature (roughly 10–70°C during a race).
- **Actual:** One of 151 samples (2026-12-06T14:29:08Z) reports `track_temperature: 0.0`
  while air temperature is 25.5°C and neighbouring samples are ~32°C.
- **Impact:** Any average/minimum track-temperature calculation is corrupted unless
  consumers filter dropouts. A null would be safer than a false 0.0.

## F1-002 — Driver country_code always null
- **Severity:** Minor · **Priority:** P3 · **Status:** Open
- **Where:** OpenF1 `GET /v1/drivers?session_key=latest`
- **Expected:** ISO country code per driver (field exists in schema).
- **Actual:** `country_code` is null for all 22 drivers. One driver
  (Rafael Camara) also has a null `headshot_url`.
- **Impact:** Nationality flags/grouping impossible from this endpoint alone.

## F1-003 — i1_speed missing on 21% of laps
- **Severity:** Major (data completeness) · **Priority:** P2 · **Status:** Open
- **Where:** OpenF1 `GET /v1/laps?session_key=latest`
- **Expected:** Speed-trap values on nearly every completed lap.
- **Actual:** `i1_speed` null on 244/1,157 laps (21.1%), spread across all drivers;
  `i2_speed` null on only 2 and `st_speed` on 1.
- **Impact:** Sector-1 speed analysis is biased/incomplete; pattern suggests a
  timing-loop feed issue rather than individual car sensors.

## F1-004 — Inconsistent error contract between APIs (observation)
- **Severity:** Minor · **Priority:** P3 · **Status:** Observation
- **Actual:** OpenF1 returns **404** `{"detail": "No results found."}` for invalid
  driver/session/lap, while Jolpica returns **200** with `total: "0"` and an empty
  list for invalid season/driver/round.
- **Impact:** Clients integrating both must handle two error styles; a 200-empty
  response can silently mask typos in season/driver parameters.

## F1-005 — Intervals endpoint payload/performance (observation)
- **Severity:** Minor · **Priority:** P3 · **Status:** Observation
- **Where:** OpenF1 `GET /v1/intervals?session_key=latest`
- **Actual:** 26,151 records, ~3.7 MB, 4.17s response observed — far heavier than
  sibling endpoints (0.8–1.8s). No pagination parameters used by default.
- **Impact:** Dashboards should filter by driver/date or cache aggressively;
  full-session polling would be wasteful.

## F1-006 — Duplicate pit duration fields (observation)
- **Severity:** Minor · **Priority:** P3 · **Status:** Observation
- **Where:** OpenF1 `GET /v1/pit?session_key=latest`
- **Actual:** `pit_duration` equals `lane_duration` exactly on all 36 stops,
  while `stop_duration` (stationary time, 2.0–9.3s) differs.
- **Impact:** Consumers may double-count or mislabel pit-lane time vs stop time;
  field semantics need documentation.

## Positive findings (verified correct)
- Sector times sum to lap duration exactly on all 1,148 complete laps.
- Pit stops (36) = pit-out laps (36); every driver's stints = stops + 1.
- 2024 championship points reconcile **exactly** for all 24 drivers and 10
  constructors once sprint points are included; wins match race results.
- No duplicate (driver, lap) records; positions span exactly 1–22.
