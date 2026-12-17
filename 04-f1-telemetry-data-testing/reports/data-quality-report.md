# Data Quality Report — Yas Marina Circuit 2026 (Race)

Session 11436, 2026-12-06T13:00:00+00:00 to 2026-12-06T15:00:00+00:00, Yas Marina, United Arab Emirates. Source: OpenF1 API (cached snapshot in `data/`).

## Volume

| Dataset | Records |
|---|---|
| Drivers | 22 |
| Laps | 1157 |
| Pit stops | 36 |
| Stints | 58 |
| Weather samples | 151 |
| Race control messages | 163 |

## Lap times

- Fastest lap: **87.335s** by VER (car 3, lap 36)
- Median lap: **90.446s**; slowest recorded: 131.927s
- Slow outliers (>110% of median): **86 laps**, of which 36 are pit-out laps — the rest align with traffic/safety-car running, so they are explainable outliers, not data errors.
- Laps with no duration: 3 (retirement laps — expected).

![Lap time distribution](../assets/lap_time_distribution.png)

## Missing values (laps)

| Field | Missing | % |
|---|---|---|
| lap_duration | 3 | 0.3% |
| duration_sector_1 | 8 | 0.7% |
| duration_sector_2 | 2 | 0.2% |
| duration_sector_3 | 3 | 0.3% |
| i1_speed | 244 | 21.1% |
| i2_speed | 2 | 0.2% |
| st_speed | 1 | 0.1% |

![Missing values](../assets/missing_values.png)

The standout is `i1_speed`: missing on about a fifth of laps across all drivers, which points to a timing-loop/feed issue rather than one car's sensor (defect F1-003).

## Consistency checks

- Duplicate (driver, lap) records: **0**
- Sector times sum to lap duration within 0.01s on all 1148 complete laps
- Pit stops (36) exactly match pit-out laps (36)
- Every driver's stints = pit stops + 1: **True**
- Compounds used: {'SOFT': 36, 'MEDIUM': 21, 'HARD': 1}

## Pit stops

- Stop duration: min 2.0s, median 2.85s, max 9.3s

![Slowest pit stops](../assets/slowest_pit_stops.png)

## Weather

- Air 25.4–26.8°C, humidity 64.1–71.2%, pressure 1014.0–1014.8 mbar, rainfall 0
- Track temperature 0.0°C records: **1** at 2026-12-06T14:29:08.675000+00:00 while air temperature was 25.5°C — sensor dropout (defect F1-001).

## Driver reference data

- `country_code` null for 22/22 drivers (defect F1-002)
- Missing headshot: ['Rafael CAMARA']
