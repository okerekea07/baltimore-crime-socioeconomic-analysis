# Baltimore City Crime and Socioeconomic Data Analysis

**Alexander Okereke | Completed academic data analysis project | 2025 study period**

## Project overview

This project examines reported crime patterns in Baltimore City in 2025 and explores how monthly employment and unemployment figures relate to reported crime. It combines police records, labor force data and a population estimate using Python and Excel.

The original coursework analyzed 53,893 Group A crime records. This portfolio contains all 53,893 individual cleaned records in twelve monthly compressed CSVs, the monthly aggregate tables, original milestone documents, the seven-slide presentation, Python workflow, Excel analysis, and visualizations. The public record-level copies retain each row and the analytical categories while omitting victim age, exact coordinates, and original record identifiers; timestamps are rounded down to the hour. These safeguards preserve the results without republishing details unnecessary for the analysis.

## Start here

- [Step-by-step project walkthrough and data interpretation](reports/workflow_and_interpretation.md)
- [Original seven-slide PowerPoint](presentation/Baltimore_Crime_Project.pptx) | [PDF presentation](presentation/Baltimore_Crime_Project.pdf)
- [Incident-level dataset: all 53,893 records](data/incidents/README.md) | [100-row CSV preview](data/incidents/incident_data_sample.csv)
- [Excel workbook with charts](workbook/Baltimore_2025_Analysis_with_Charts.xlsx)

## Academic milestones

| Stage | Work performed | Original document |
|---|---|---|
| A | Research question and project proposal | [Proposal](reports/milestones/A_Project_Proposal.docx) |
| B | Data collection plan and source selection | [Data collection](reports/milestones/B_Data_Collection.docx) |
| C | Filter, clean and derive new variables | [Data cleaning](reports/milestones/C_Data_Cleaning.docx) |
| D | Join, summarize and calculate associations | [Data analysis](reports/milestones/D_Data_Analysis.docx) |
| E | Visualizations and interpretation | [Visualization report](reports/milestones/E_Visualization_and_Interpretation.docx) · [Five-figure plan](reports/milestones/E_Five_Figure_Plan.docx) |
| F | Final research report and ethical discussion | [Final report](reports/milestones/F_Final_Report.docx) |

The milestone documents are preserved as coursework snapshots. The five-figure plan and final report have original figure insertion placeholders; the linked walkthrough below includes all five actual visualizations and interpretations.

## Coursework background

The original DS-101 proposal asked how geography, timing, age, income and unemployment relate to crime. During data collection and cleaning, the scope narrowed to the 2025 Group A crime records, monthly citywide labor force data and a single annual population estimate. Age and income were proposed but not analyzed in the final study.

The raw police file contained 282,916 rows across several years. Filtering to 2025 retained 53,893 rows, with no duplicate RowID values. Sixteen missing neighborhood values were labeled Unknown; missing weapon values were labeled Not recorded, and missing ages were left blank. Month, weekday, hour and time-of-day fields were derived from the recorded timestamps. See [project methodology](reports/coursework_context.md) and [source inventory](data/sources/SOURCES.md) for the complete provenance.

## Tools

- Python, pandas and Matplotlib
- Microsoft Excel
- CSV data and data dictionaries

## Methodology

1. Start with the previously cleaned 2025 police records. Convert timestamps to dates, extract month and hour, and group records by month, district and time of day.
2. Combine monthly crime summaries and Baltimore City labor force figures by year and month. October has no employment values; keep its crime records and omit October only from employment comparisons.
3. Use a citywide population estimate of 569,997 to calculate records per 100,000 residents.
4. Calculate descriptive statistics, compare district counts and time periods, and examine Pearson correlations.
5. Check that district and time-of-day totals match monthly totals, and that the Python output agrees with the original project data.

## Findings

| Measure | Result |
|---|---:|
| Total reported crime records | 53,893 |
| Citywide annual records per 100,000 residents | 9,455 |
| Lowest monthly count | February: 3,711 |
| Highest monthly count | July: 4,845 |
| District with most records | Central: 7,621 |
| Evening and night share | 61.3% |
| Mean monthly unemployment rate (11 months) | 5.22% |
| Unemployment rate and monthly crime rate correlation | r = 0.35 |

![Monthly crime records](charts/monthly_crime.png)

![Crime records by district](charts/district_counts.png)

![Crime records by time of day](charts/time_of_day.png)

![Monthly unemployment rate](charts/monthly_unemployment.png)

![Unemployment versus crime rate](charts/unemployment_vs_crime.png)

The unemployment rate has a weak positive correlation with the monthly crime record rate (r = 0.35), while the employed population has a weak correlation (r = 0.09). Only 11 paired months are available. These descriptive correlations do not establish causation.

## How to run

Install Python 3.10 or newer, open a terminal in the project directory, and run:

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The script recreates `data/monthly_combined.csv`, prints the findings, and saves five charts in `charts/`.

To recreate the results from every individual record instead of the aggregate input, run:

```bash
python analyze.py --incident-dir data/incidents
```

The script reads all twelve monthly CSV.gz files, groups crime records by month, district and time of day, computes the same combined table, and checks it against the coursework reference. You can also create one uncompressed CSV from the twelve files:

```bash
python combine_incident_data.py
```

If you have the original locally cleaned incident dataset, the script accepts it as an alternative:

```bash
python analyze.py --crime-file /path/to/Baltimore_2025_Group_A_Crime_Cleaned.csv
```

The unchanged, multi-year source export and original cleaned CSV containing exact coordinates and ages remain outside the repository. The [Open Baltimore source](https://data.baltimorecity.gov/datasets/204beefe92a645d79fdf0969957bbdf8) provides original public records. The bundled monthly record-level copies preserve all 2025 records in the analysis. The default analysis starts from the supplied aggregate summaries; the incident directory option recomputes them directly.

## Project files

- `analyze.py` — aggregation, joining, validation, statistics and chart generation.
- `combine_incident_data.py` — combine the supplied 12 record-level datasets into one CSV.
- `data/incidents/` — all 53,893 cleaned records, organized by month, and a CSV preview.
- `presentation/` — original short presentation in PPTX and PDF.
- `reports/milestones/` — original proposal through final report.
- `reports/workflow_and_interpretation.md` — readable walkthrough with methodology and interpretation of every chart.
- `data/` — monthly crime, employment and population snapshots; reference and regenerated combined tables.
- `data_dictionary.md` — field definitions and units.
- `workbook/` — latest eight-tab Excel analysis with charts (December 12, 2026), the matching earlier workbook and the final unemployment scatterplot workbook.
- `charts/` — five figures generated from Python.
- `reports/coursework_context.md` — summary of Milestones A–F and final interpretation.
- `data/sources/` — source inventory, original population extract, final combined CSV and source data dictionary; the BLS rows are a saved extract, not the full original BLS table.
- `results.txt` — sample console results.

## Limitations

- Crime records are not necessarily unique incidents or victims.
- Only one year of data and 11 paired employment months are available.
- Citywide employment data cannot establish employment status for people in crime records.
- The same annual population estimate is used for every month. District populations and exposure measures are unavailable; district counts are not district crime rates.
- Seasonality and other socioeconomic variables may affect observed patterns; income, education and age are not modeled in this version.
- Source datasets may be revised after the coursework snapshot.

## Data sources

- Baltimore Police Department, [NIBRS Group A Crime Data](https://data.baltimorecity.gov/datasets/204beefe92a645d79fdf0969957bbdf8).
- U.S. Bureau of Labor Statistics, [Baltimore-Columbia-Towson labor force table](https://www.bls.gov/regions/mid-atlantic/data/xg-tables/ro3fx9517.htm) (Baltimore City, Md. LAUS rows; not the metropolitan totals).
- U.S. Census Bureau, [Baltimore city, Maryland QuickFacts](https://www.census.gov/quickfacts/fact/table/baltimorecitymaryland) (July 1, 2025 population estimate, Vintage 2025).

The data files are coursework snapshots and derived tables. Baltimore City makes data published on Open Baltimore reusable under [City Code § 9-8](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/9-8). The source agencies are credited; the portfolio does not imply endorsement.

## Portfolio edition

The original workbook and results are retained. This edition adds a reproducible, documented Python workflow, validation and exported figures. It is a portfolio adaptation of introductory data science coursework, not an advanced predictive model.
