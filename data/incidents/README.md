# 2025 Baltimore City crime records — incident-level dataset

All **53,893** cleaned NIBRS Group A records used for the project are provided as twelve compressed CSV files. A record is not necessarily a unique incident or victim. These are real coursework records, not simulated rows.

[Preview the first 100 rows as a normal CSV](incident_data_sample.csv). Download any monthly gzip file below and decompress it, or clone/download the repository and run `python combine_incident_data.py` to export the full 53,893-row CSV. For reproducibility run `python analyze.py --incident-dir data/incidents` from the repository root.

| Month | Records | Download |
|---|---:|---|
| January | 3,935 | [crime_2025_01.csv.gz](crime_2025_01.csv.gz) |
| February | 3,711 | [crime_2025_02.csv.gz](crime_2025_02.csv.gz) |
| March | 4,496 | [crime_2025_03.csv.gz](crime_2025_03.csv.gz) |
| April | 4,522 | [crime_2025_04.csv.gz](crime_2025_04.csv.gz) |
| May | 4,808 | [crime_2025_05.csv.gz](crime_2025_05.csv.gz) |
| June | 4,712 | [crime_2025_06.csv.gz](crime_2025_06.csv.gz) |
| July | 4,845 | [crime_2025_07.csv.gz](crime_2025_07.csv.gz) |
| August | 4,681 | [crime_2025_08.csv.gz](crime_2025_08.csv.gz) |
| September | 4,833 | [crime_2025_09.csv.gz](crime_2025_09.csv.gz) |
| October | 4,736 | [crime_2025_10.csv.gz](crime_2025_10.csv.gz) |
| November | 4,379 | [crime_2025_11.csv.gz](crime_2025_11.csv.gz) |
| December | 4,235 | [crime_2025_12.csv.gz](crime_2025_12.csv.gz) |
| **Total** | **53,893** | |

## Privacy and provenance

The portfolio copy preserves each record and the district/time variables used in the final analysis. It uses a new sequential record ID, rounds the recorded timestamp down to the hour, and excludes victim age, precise latitude/longitude, and the original police record identifier. Neighborhood and district data are retained, with no street address. This preserves the original study counts and avoids unnecessary republication of sensitive details. No data is fabricated and no rows are dropped.

The original multi-year NIBRS dataset contained 282,916 records. The coursework filtered it to 2025, checked duplicate RowIDs, and produced 53,893 cleaned records. The unchanged full source remains available from [Open Baltimore](https://data.baltimorecity.gov/datasets/204beefe92a645d79fdf0969957bbdf8); the publisher may update the current export, whereas these files preserve the project's snapshot. [Source inventory](../sources/SOURCES.md) and [data dictionary](../../data_dictionary.md) describe the fields and processing.
