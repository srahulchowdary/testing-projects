# Interview Q&A — F1 Telemetry & Race Data Testing

**1. Why test F1 data?**
It combines my automobile engineering background with testing: lap times, tyre
stints, pit stops and championship points all have domain rules I can use as test
oracles — expected results derived from how the sport works, not just schema checks.

**2. Give an example of a domain oracle.**
Championship points: summing every driver's 2024 race points gave a gap versus the
standings (e.g. Verstappen 399 vs 437). Knowing F1 has sprint races, I added sprint
points and the totals reconciled exactly for all 24 drivers. The "failure" taught me
the data model — a good tester investigates before logging a defect.

**3. What defects did you find?**
A track-temperature sensor dropout (0.0°C mid-race), `country_code` null for all
22 drivers, and `i1_speed` missing on 21% of laps. Each has a severity, evidence
from cached responses, and an automated xfail test so a fix is caught immediately.

**4. Manual vs automated — what went where?**
Manual cases (48) cover exploration, boundary and negative probing and cross-API
consistency. Automation (36 pytest tests) covers repeatable regression: schema,
ranges, uniqueness, sector-sum, stints = stops + 1, points recalculation.

**5. How do you make API tests reproducible?**
Cache snapshots with URL, status and response time; tests run offline against
fixtures by default, with `F1_LIVE=1` to re-verify against the live APIs. That
avoids flakiness from rate limits and from `session_key=latest` changing.

**6. Boundary values in this domain?**
Lap 0 and lap 999 (both 404), season 1800 and 2099 (200 with empty results),
position range 1–22 matching grid size, pit stop durations 2.0–9.3s.

**7. How did you judge lap-time outliers?**
86 laps were >110% of the 90.446s median. Instead of calling them defects, I
classified them: pit-out laps, traffic and safety-car running explain slow laps.
Outlier ≠ error — context from race control and pit data decides.

**8. What about performance testing?**
Single-request timing observations only — load testing someone else's free API
would be irresponsible. The intervals endpoint returned 26k records / ~3.7MB in
4.17s, which I logged as an observation with a caching recommendation.

**9. Severity vs priority, with an example?**
The 0.0°C track temperature is Major severity for data consumers (it corrupts
averages) but P2 priority for the API provider. The null country codes are Minor/P3.

**10. What would you test next?**
Live-session polling behaviour, telemetry channels (throttle/brake), cross-checking
OpenF1 results against Jolpica for the same race, and contract tests for schema drift.
