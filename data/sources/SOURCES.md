# Data provenance and source files

| Source | Geography / scope | Files retained |
|---|---|---|
| [Baltimore Police Department NIBRS Group A Crime Data](https://data.baltimorecity.gov/datasets/204beefe92a645d79fdf0969957bbdf8) | Original saved export, 282,916 records across multiple years; 53,893 2025 records | Original and cleaned incident-level CSVs in private archive; public monthly aggregates in data/crime_monthly.csv |
| [BLS Baltimore-Columbia-Towson labor force table](https://www.bls.gov/regions/mid-atlantic/data/xg-tables/ro3fx9517.htm) | **Baltimore City, Md.** LAUS rows, 2025, not metro-area payroll series; October unavailable | BLS_Baltimore_City_2025_LAUS_Extract.csv, reconstructed from the original coursework combined table; full publisher table linked, not bundled |
| [Census city and town population estimates, Vintage 2025](https://www.census.gov/data/tables/time-series/demo/popest/2020s-total-cities-and-towns.html) | Baltimore City, July 1, 2025, 569,997 | Original coursework Baltimore_2025_Population.csv extract; full publisher table linked, not bundled |
| [Census QuickFacts](https://www.census.gov/quickfacts/baltimorecitymaryland), [FRED population series](https://fred.stlouisfed.org/series/MDBALT5POP) | Independent source/reference links cited in coursework | Source links; not additional modeled data |

The final combined data source and final academic data dictionary are retained unchanged. The original figures and full workbook are under workbook/. This repository uses preserved coursework snapshots so results do not change when public data is revised.

Original incident records contain ages, exact location coordinates and other fields not required for the portfolio. They are excluded from the public-ready archive and retained separately for private verification. Review publisher and course redistribution terms before publishing.
