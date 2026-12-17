"""Generate the manual test case pack (Excel + CSV + Markdown) from one source list."""
import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "test-cases"; OUT.mkdir(exist_ok=True)
COLS = ["ID","Module","Scenario","Steps / Request","Test Data","Expected Result","Priority","Type","Actual Result","Status"]

# id, module, scenario, steps, data, expected, priority, type, actual, status
C = [
("F1-M01","OpenF1 Drivers","Latest session drivers load","GET /v1/drivers?session_key=latest","session_key=latest","200, JSON list of entered drivers","P1","Functional","200, 22 drivers (Yas Marina 2026)","Pass"),
("F1-M02","OpenF1 Drivers","Driver numbers unique","Check driver_number duplicates in response","latest session","No duplicates","P1","Data accuracy","22 unique numbers","Pass"),
("F1-M03","OpenF1 Drivers","Two drivers per team","Group drivers by team_name","latest session","Every team has exactly 2 drivers","P2","Data accuracy","11 teams x 2","Pass"),
("F1-M04","OpenF1 Drivers","Filter by driver number","GET /v1/drivers?session_key=latest&driver_number=1","driver_number=1","200, single matching driver","P1","Functional","","Not Run"),
("F1-M05","OpenF1 Drivers","Invalid driver number","GET /v1/drivers?session_key=latest&driver_number=999","driver_number=999","404 with clear error detail","P1","Negative","404 'No results found.'","Pass"),
("F1-M06","OpenF1 Drivers","Driver country code populated","Inspect country_code for all drivers","latest session","Non-null ISO country code per driver","P2","Data accuracy","Null for 22/22 drivers","Fail"),
("F1-M07","OpenF1 Sessions","Latest session metadata","GET /v1/sessions?session_key=latest","session_key=latest","200, circuit/country/year/session type present","P1","Functional","Yas Marina Circuit, UAE, 2026, Race","Pass"),
("F1-M08","OpenF1 Sessions","Invalid session key","GET /v1/drivers?session_key=99999999","session_key=99999999","404 with clear error detail","P1","Negative","404 'No results found.'","Pass"),
("F1-M09","OpenF1 Laps","Lap volume for a race","GET /v1/laps?session_key=latest and count records","latest race","Roughly grid size x race laps records","P1","Functional","1,157 lap records","Pass"),
("F1-M10","OpenF1 Laps","Lap durations plausible","Check min/median/max lap_duration","latest race","All positive, median near circuit race pace","P1","Data accuracy","87.335 / 90.446 / 131.927 s","Pass"),
("F1-M11","OpenF1 Laps","Sector times sum to lap time","Sum sector 1+2+3 vs lap_duration per lap","complete laps","Difference < 0.01s","P1","Consistency","Exact on 1,148 complete laps","Pass"),
("F1-M12","OpenF1 Laps","No duplicate driver-lap records","Check duplicate (driver_number, lap_number) keys","latest race","Zero duplicates","P1","Data accuracy","0 duplicates","Pass"),
("F1-M13","OpenF1 Laps","Lap number boundary zero","GET /v1/laps?session_key=latest&lap_number=0","lap_number=0","404, no lap 0 exists","P2","Boundary","404 'No results found.'","Pass"),
("F1-M14","OpenF1 Laps","Lap number far beyond race distance","GET /v1/laps?session_key=latest&lap_number=999","lap_number=999","404, no such lap","P2","Boundary","404 'No results found.'","Pass"),
("F1-M15","OpenF1 Laps","First lap boundary","Filter lap_number=1","lap_number=1","One record per starter, slower than median (standing start)","P2","Boundary","","Not Run"),
("F1-M16","OpenF1 Laps","Final lap boundary","Filter maximum lap_number","max lap","Only classified finishers on lead lap","P2","Boundary","","Not Run"),
("F1-M17","OpenF1 Laps","Speed trap completeness","Count null i1_speed / st_speed","latest race","<5% missing","P2","Data accuracy","i1_speed missing 244/1,157 (21.1%)","Fail"),
("F1-M18","OpenF1 Laps","Retirement laps have no duration","Inspect null lap_duration records","latest race","Null only on final lap of retired cars","P3","Data accuracy","3 nulls, all retirement laps","Pass"),
("F1-M19","OpenF1 Pit","Pit stop count matches pit-out laps","Compare /pit count vs is_pit_out_lap count","latest race","Counts equal","P1","Consistency","36 = 36","Pass"),
("F1-M20","OpenF1 Pit","Stop durations sane","Check stop_duration range","latest race","Roughly 1.5-15s for F1 stops","P1","Data accuracy","2.0-9.3s, median 2.85s","Pass"),
("F1-M21","OpenF1 Pit","Lane duration >= stop duration","Compare lane_duration vs stop_duration","latest race","Lane time always >= stationary time","P2","Consistency","True for all 36 stops","Pass"),
("F1-M22","OpenF1 Stints","Stints = stops + 1 per driver","Compare stint count vs pit count per driver","latest race","Stints = pit stops + 1","P1","Consistency","True for all 22 drivers","Pass"),
("F1-M23","OpenF1 Stints","Compound values valid","List distinct compound values","latest race","Only SOFT/MEDIUM/HARD/INTERMEDIATE/WET","P2","Data accuracy","SOFT 36, MEDIUM 21, HARD 1","Pass"),
("F1-M24","OpenF1 Stints","Stint lap spans valid","Check lap_end >= lap_start","latest race","No negative spans","P2","Boundary","No anomalies","Pass"),
("F1-M25","OpenF1 Weather","Weather value ranges","Check humidity/pressure/wind/rainfall ranges","latest race","Physically plausible ranges","P1","Data accuracy","All in range","Pass"),
("F1-M26","OpenF1 Weather","Track temperature plausible","Check track_temperature range","latest race","10-70C during a race","P1","Data accuracy","One record 0.0C (sensor dropout)","Fail"),
("F1-M27","OpenF1 Race Control","Flag messages present","Filter category=Flag, check CHEQUERED flag","latest race","Chequered flag recorded at race end","P2","Functional","163 messages, chequered flag present","Pass"),
("F1-M28","OpenF1 Position","Positions within grid size","Check min/max position","latest race","1..grid size","P2","Boundary","1..22 for 22 drivers","Pass"),
("F1-M29","OpenF1 Performance","Intervals payload size/response time","GET /v1/intervals?session_key=latest, time it","latest race","Response < 2s, manageable payload","P2","Performance","26,151 records, ~3.7MB, 4.17s observed","Fail"),
("F1-M30","OpenF1 Performance","Laps endpoint response time","GET /v1/laps?session_key=latest, time it","latest race","Response < 2s","P3","Performance","1.83s observed","Pass"),
("F1-M31","Jolpica Standings","Driver standings load","GET /ergast/f1/2024/driverstandings.json","season=2024","200, champion first","P1","Functional","200, Verstappen 437 pts first","Pass"),
("F1-M32","Jolpica Standings","Points decrease by position","Check points monotonic by position","2024 standings","Non-increasing points","P1","Consistency","Monotonic across 24 drivers","Pass"),
("F1-M33","Jolpica Standings","Championship points recalculation","Sum race + sprint points per driver vs standings","2024 season","Exact match for every driver","P1","Consistency","Exact for all 24 drivers","Pass"),
("F1-M34","Jolpica Standings","Race-only points gap explained","Sum race points only vs standings","2024 season","Gap equals sprint points","P2","Consistency","Gap = sprint points (e.g. Verstappen 38)","Pass"),
("F1-M35","Jolpica Standings","Wins match results","Count P1 finishes vs standings wins","2024 season","Exact match","P2","Consistency","Exact for all drivers","Pass"),
("F1-M36","Jolpica Standings","Constructor points recalculation","Sum race + sprint points per constructor","2024 season","Exact match for 10 teams","P1","Consistency","Exact; McLaren 666 champions","Pass"),
("F1-M37","Jolpica Results","Season structure","Count races and result rows","2024 season","24 rounds, ~480 result rows","P1","Functional","24 rounds, 479 rows","Pass"),
("F1-M38","Jolpica Results","Points values valid","Distinct points values in results","2024 season","Only F1 scoring values (+1 fastest lap)","P2","Data accuracy","All values valid","Pass"),
("F1-M39","Jolpica Results","Pagination completeness","Page results with limit/offset and merge","limit=100","Merged total equals MRData total","P1","Functional","479 merged = total 479","Pass"),
("F1-M40","Jolpica Negative","Season before F1 existed","GET /ergast/f1/1800/driverstandings.json","season=1800","Clear empty/error response","P2","Negative","200 with total=0, empty list","Pass"),
("F1-M41","Jolpica Negative","Future season","GET /ergast/f1/2099/driverstandings.json","season=2099","Clear empty/error response","P2","Negative","200 with total=0, empty list","Pass"),
("F1-M42","Jolpica Negative","Invalid driver ID","GET /ergast/f1/drivers/notadriver.json","driverId=notadriver","Clear empty/error response","P2","Negative","200 with total=0, empty list","Pass"),
("F1-M43","Jolpica Negative","Invalid round","GET /ergast/f1/2024/99/results.json","round=99","Clear empty/error response","P2","Boundary","200 with total=0, empty list","Pass"),
("F1-M44","Cross-API Consistency","Error handling consistency","Compare invalid-parameter behaviour OpenF1 vs Jolpica","invalid inputs","Consistent error contract","P3","Consistency","OpenF1 404 vs Jolpica 200-empty","Fail"),
("F1-M45","Jolpica Pit Stops","Race pit stops load","GET /ergast/f1/2024/24/pitstops.json","2024 round 24","200, stop durations present","P2","Functional","28 pit stops returned","Pass"),
("F1-M46","Jolpica Laps","Race lap times pagination","GET /ergast/f1/2024/24/laps.json?limit=100","2024 round 24","Total reflects full race lap count","P2","Functional","Total 1,033 timing rows","Pass"),
("F1-M47","Data Quality","Slow lap outliers explained","Laps >110% of median, classify cause","latest race","Outliers explained by pit/safety car/traffic","P2","Data accuracy","86 outliers, pit-out subset identified","Pass"),
("F1-M48","Data Quality","Fastest lap sanity","Minimum lap_duration vs circuit expectations","latest race","Plausible for circuit and conditions","P2","Data accuracy","87.335s, car 3, lap 36","Pass"),
]

wb = Workbook(); ws = wb.active; ws.title = "Test Cases"
header_fill = PatternFill("solid", fgColor="1E3A5F"); header_font = Font(color="FFFFFF", bold=True)
ws.append(COLS)
for cell in ws[1]:
    cell.fill = header_fill; cell.font = header_font; cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
for row in C:
    ws.append(list(row))
widths = [9,20,34,44,20,40,9,15,38,10]
for i,w in enumerate(widths,1):
    ws.column_dimensions[get_column_letter(i)].width = w
for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(vertical="top", wrap_text=True)
    status = row[9].value
    row[9].fill = PatternFill("solid", fgColor={"Pass":"C6EFCE","Fail":"FFC7CE","Not Run":"FFEB9C"}.get(status,"FFFFFF"))
ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
summary = wb.create_sheet("Summary")
from collections import Counter
summary.append(["Metric","Count"])
for k,v in [("Total cases",len(C))]+sorted(Counter(r[9] for r in C).items())+sorted(Counter(r[6] for r in C).items())+sorted(Counter(r[7] for r in C).items()):
    summary.append([k,v])
summary.column_dimensions["A"].width=28; summary.column_dimensions["B"].width=12
wb.save(OUT/"f1-manual-test-cases.xlsx")

with open(OUT/"f1-manual-test-cases.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(COLS); w.writerows(C)

md=["# Manual Test Cases — F1 Telemetry & Race Data APIs\n",
    f"{len(C)} cases. Actual results recorded from the cached live snapshot in `data/` (December 2026 session + 2024 season).\n",
    "| "+" | ".join(COLS)+" |","|"+"|".join(["---"]*len(COLS))+"|"]
for r in C:
    md.append("| "+" | ".join(str(x).replace("|","/") for x in r)+" |")
(OUT/"f1-manual-test-cases.md").write_text("\n".join(md)+"\n")
print(len(C),"cases;",Counter(r[9] for r in C))
