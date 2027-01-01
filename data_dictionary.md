# Data dictionary

The monthly aggregate tables contain one row per calendar month in Baltimore City, Maryland. Individual cleaned records are supplied separately in `data/incidents/`.

| Field | Definition | Unit / source |
|---|---|---|
| Year | Calendar year | Integer; derived from date |
| Month_Number | Month index (January = 1) | Integer 1–12 |
| Month | Calendar month name | Text |
| Crime_Record_Count | Number of Group A records in the month | Records, BPD |
| Crime_Central, Crime_Eastern, Crime_Northeast, Crime_Northern, Crime_Northwest, Crime_Southeast, Crime_Southern, Crime_Southwest, Crime_Western | Monthly record counts for named police districts | Records, aggregated BPD |
| Crime_Morning | Records from 06:00 through 11:59 | Records |
| Crime_Afternoon | Records from 12:00 through 17:59 | Records |
| Crime_Evening | Records from 18:00 through 23:59 | Records |
| Crime_Night | Records from 00:00 through 05:59 | Records |
| Labor_Force | Civilian residents employed or unemployed | People, BLS LAUS |
| Employed | Employed residents | People, BLS LAUS |
| Unemployed | Unemployed residents | People, BLS LAUS |
| Unemployment_Rate | Unemployed as a share of civilian labor force | Percent, BLS LAUS |
| Population_Estimate | Citywide estimated resident population | People, Census Vintage 2025 |
| Crime_Records_Per_100k | Monthly crime record count divided by the annual citywide population estimate times 100,000 | Records per 100,000 residents |
| Estimate_Date | Date to which the estimate applies | ISO date |
| Geography | Geographic area of the estimate | Text |

Employment fields are blank for October 2025, not zero. The original reference dataset contains the calculated rate rounded to four decimals. The aggregate tables contain no individual record identifiers.

## Incident-level dataset

| Field | Definition |
|---|---|
| Record_ID | Sequential project-local row identifier (not a police case or source ID). |
| CrimeDateTime | Recorded incident date and hour; minutes/seconds suppressed. |
| Description | Reported offense category. |
| Neighborhood | Reported neighborhood; missing source entries marked Unknown. |
| New_District | Police district used in the coursework. |
| Weapon | Reported weapon category; Not recorded does not mean none. |
| Shooting | Shooting indicator as present in source, blank if unavailable. |
| Inside_Outside | Reported indoor/outdoor classification, possibly blank. |
| PremiseType | Reported premise category, possibly blank. |
| Month | Calendar month. |
| Day_of_Week | Day of week from recorded date. |
| Hour | Hour of day (0–23). |
| Time_of_Day | Night 00–05, Morning 06–11, Afternoon 12–17, Evening 18–23. |

Victim age, exact coordinates, and police source IDs were omitted from this portfolio copy. The original academic data dictionary in `data/sources/` documents the original fields and combined table. `analyze.py` uses only CrimeDateTime and New_District for the record-level aggregation.
