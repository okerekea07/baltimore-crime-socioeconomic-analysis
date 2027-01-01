# Data provenance and source files

| Source | Geography / scope | Files retained |
|---|---|---|
| [Baltimore Police Department NIBRS Group A Crime Data](https://data.baltimorecity.gov/datasets/204beefe92a645d79fdf0969957bbdf8) | Original saved export, 282,916 records across multiple years; 53,893 2025 records | Original unchanged exports retained separately; all 53,893 cleaned 2025 rows published in data/incidents/ with privacy safeguards, plus monthly aggregates in data/crime_monthly.csv |
| [BLS Baltimore-Columbia-Towson labor force table](https://www.bls.gov/regions/mid-atlantic/data/xg-tables/ro3fx9517.htm) | **Baltimore City, Md.** LAUS rows, 2025, not metro-area payroll series; October unavailable | BLS_Baltimore_City_2025_LAUS_Extract.csv, reconstructed from the original coursework combined table; full publisher table linked, not bundled |
| [Census city and town population estimates, Vintage 2025](https://www.census.gov/data/tables/time-series/demo/popest/2020s-total-cities-and-towns.html) | Baltimore City, July 1, 2025, 569,997 | Original coursework Baltimore_2025_Population.csv extract; full publisher table linked, not bundled |
| [Census QuickFacts](https://www.census.gov/quickfacts/baltimorecitymaryland), [FRED population series](https://fred.stlouisfed.org/series/MDBALT5POP) | Independent source/reference links cited in coursework | Source links; not additional modeled data |

The final combined data source and final academic data dictionary are retained unchanged. The original figures and full workbook are under workbook/. This repository uses preserved coursework snapshots so results do not change when public data is revised.

The full original multi-year source is linked rather than mirrored. The public incident-level extracts include one row per 2025 crime record, with a new repository-local record ID; source IDs, victim ages and exact coordinates are excluded, and timestamps are rounded to the hour. The input count, district and time-of-day totals, and the combined reference table remain unchanged. City Code § 9-8 allows reuse of Open Baltimore datasets: https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/9-8.
