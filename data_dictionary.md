# Data dictionary

All supplied datasets are aggregate tables; each crime and employment row represents a calendar month in Baltimore City, Maryland.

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

Employment fields are blank for October 2025, not zero. The original reference dataset contains the calculated rate rounded to four decimals. Data files contain no incident-level identifiers.

The optional cleaned source expected by `analyze.py` contains `CrimeDateTime` (recorded date and time), `New_District` (police district) ; the script calculates the time band from the timestamp. No source-level rows are written to repository outputs.
