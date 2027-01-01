# Project walkthrough: Baltimore City crime and socioeconomic analysis

**Alexander Okereke | DS-101 | Capitol Technology University | Completed December 2026**

This is the step-by-step portfolio companion to the original [Milestones A–F](milestones/) and [seven-slide presentation](../presentation/Baltimore_Crime_Project.pdf). It documents the research process, actual data, calculations, charts and interpretation. The original coursework used Python and Excel; the reproducible Python scripts in this repository are portfolio adaptations of that work.

## 1. Milestone A — Research question and proposal

[Original proposal](milestones/A_Project_Proposal.docx)

The initial question was how location, time, age demographics, income and unemployment relate to crime patterns in Baltimore City. The goal was to examine relationships using public data, not establish that a particular factor caused crime. Studying a specific city allowed the project to apply data preparation, statistical analysis and visualization to a real public-safety problem.

The scope ultimately narrowed to 2025, police districts, time of day, citywide employment and unemployment, and a city population estimate. Income and age were not included in the final model. The city-level population was available, but population totals matching police district boundaries were not; therefore district counts are not population-adjusted district rates.

## 2. Milestone B — Collecting the data

[Original data collection report](milestones/B_Data_Collection.docx) · [Source inventory](../data/sources/SOURCES.md)

Three public sources were used:

| Dataset | Purpose | Project input |
|---|---|---|
| Baltimore Police Department, NIBRS Group A Crime Data via Open Baltimore | Reported crime categories, dates, police districts and time of day | [53,893 cleaned 2025 individual records](../data/incidents/README.md) |
| U.S. Bureau of Labor Statistics, Baltimore City local area unemployment statistics (LAUS) | Monthly labor force, employed, unemployed and unemployment rate | [Employment CSV](../data/employment_monthly.csv) |
| U.S. Census Bureau, Baltimore City 2025 population estimate | Denominator for monthly and annual reported-record rates | [Population CSV](../data/population.csv) |

The original BPD export contained 282,916 records spanning several years. The analysis uses the 53,893 records filtered to 2025. The labor force data is for Baltimore City rather than the entire Baltimore-Columbia-Towson metropolitan area. A single annual population estimate of 569,997 is used; it is not a monthly or district-specific population.

## 3. Milestone C — Cleaning and preparing the records

[Original data cleaning report](milestones/C_Data_Cleaning.docx) · [Record-level CSV preview](../data/incidents/incident_data_sample.csv) · [Data dictionary](../data_dictionary.md)

The workflow in Python/Pandas was:

1. Load the source CSV into a dataframe and inspect fields, row count, data types and missing values.
2. Convert the recorded crime datetime to a consistent datetime type.
3. Filter to January 1 through December 31, 2025. Retain all 53,893 matching records.
4. Check for duplicate RowID values. No duplicate RowIDs were found.
5. Choose relevant fields such as crime description, district, neighborhood and datetime. Label 16 missing neighborhoods as Unknown rather than dropping them. Mark missing weapon information as Not recorded, without treating blanks as no weapon. Leave missing victim ages blank.
6. Derive month, day of week, hour and time band from the crime datetime.
7. Group the 2025 records by month, district and time of day for the later analysis, while preserving the individual records.

Time bands:

| Period | Hours included |
|---|---|
| Morning | 06:00–11:59 |
| Afternoon | 12:00–17:59 |
| Evening | 18:00–23:59 |
| Night | 00:00–05:59 |

The public data folder retains all 53,893 rows across twelve monthly CSV.gz files. For the portfolio copy, the source row identifier, victim age and precise coordinates were omitted and timestamps were rounded down to the hour. These adjustments do not affect the project counts or calculations.

### Recreate the incident-level workflow

From the repository root:

```bash
python -m pip install -r requirements.txt
python combine_incident_data.py
python analyze.py --incident-dir data/incidents
```

The first project script creates one uncompressed 53,893-row CSV from the monthly files. The second recomputes the full monthly analysis directly from those records. The following simple Pandas inspection illustrates the coursework approach:

```python
import pandas as pd

df = pd.read_csv("Baltimore_2025_Group_A_Crime_Cleaned_Portfolio.csv")
print(df.head())
df.info()
print(df.isna().sum())
print(df.describe())
print(df["Record_ID"].duplicated().sum())
```

The portfolio Record_ID is a sequential local identifier; the original duplicate check used the police source RowID. The original untouched source export is linked in the source inventory.

## 4. Milestone D — Combining and analyzing the data

[Original analysis report](milestones/D_Data_Analysis.docx) · [Combined dataset](../data/monthly_combined.csv) · [Excel workbook](../workbook/Baltimore_2025_Analysis_with_Charts.xlsx)

The incident rows were grouped by calendar month into a twelve-row crime-summary table. The grouped counts include the nine police districts and four time bands. Labor force and unemployment figures were joined using year and month, and the annual city population was added to each monthly row.

October's employment fields are missing in the original coursework snapshot because of the federal government shutdown. The October crime count remains in all crime summaries; only comparisons requiring employment data exclude October. There are eleven paired observations.

### Calculations

| Calculation | Method |
|---|---|
| Total records | SUM of the monthly crime counts = 53,893 |
| Mean monthly count | AVERAGE of 12 monthly counts = 4,491.08 |
| Monthly record rate | Monthly crime record count divided by 569,997, multiplied by 100,000 |
| Annual record rate | 53,893 / 569,997 × 100,000 = 9,454.96 |
| District totals | SUM of the twelve monthly counts for each district |
| Time-band totals | SUM of the twelve monthly counts for each time band |
| Mean unemployment rate | AVERAGE of 11 available monthly rates = 5.22% |
| Relationships | Pearson correlation using Excel CORREL or Pandas corr() on 11 paired months |

For example, February's 3,711 records correspond to about 651.06 per 100,000 residents. July's 4,845 records correspond to approximately 850.00 per 100,000. Because both rates use the same population denominator, the correlations with monthly counts and rates are identical.

The Python workflow verifies that every month's district totals and time-band totals match the overall counts, then compares the combined table with the reference coursework data. No predictive model or causal test is implied; the final project uses descriptive statistics and correlations.

## 5. Milestone E — Visualizing and interpreting the findings

[Original visualization report](milestones/E_Visualization_and_Interpretation.docx) · [Original five-figure plan](milestones/E_Five_Figure_Plan.docx) · [Excel charts](../workbook/Baltimore_2025_Analysis_with_Charts.xlsx)

The five charts below are reproducible Python versions of the final visual plan. They use the actual coursework data. The Excel workbook preserves the final workbook visualizations, and the earlier milestone documents are retained as historical coursework.

### Figure 1 — Crime records by district

![Crime record totals by police district](../charts/district_counts.png)

Central had the highest count, 7,621 (approximately 14.1% of all records), followed by Southeast with 7,440. Southwest was lowest, with 4,995. The chart shows where the most records were reported, not which district is most dangerous. Different populations, exposure and reporting practices could affect the counts; comparable district populations were unavailable.

### Figure 2 — Crime records by time of day

![Crime records by time band](../charts/time_of_day.png)

| Period | Records |
|---|---:|
| Morning | 7,543 |
| Afternoon | 13,325 |
| Evening | 17,149 |
| Night | 15,876 |

Evening had the most records and morning the fewest. Taken together, evening and night account for 33,025 out of 53,893, or 61.3%. This identifies when crime was more commonly recorded, which may guide further investigation. It does not measure an individual's risk at those times.

### Figure 3 — Monthly crime records

![Month-by-month crime records](../charts/monthly_crime.png)

February recorded 3,711 records, the lowest monthly total, and July reached 4,845, the highest. Counts generally declined toward the end of the year. The chart indicates that reported crime changed over the year, but a single year cannot establish recurring seasonal patterns.

### Figure 4 — Monthly unemployment rate

![Monthly unemployment rates with an October gap](../charts/monthly_unemployment.png)

April had the lowest observed unemployment rate (4.4%) and August the highest (6.0%). The mean was 5.22% across eleven observed months. October is missing, not zero. This is citywide labor-force data, not the employment status of individual people in the crime dataset.

### Figure 5 — Monthly unemployment versus crime rate

![Scatterplot of unemployment and crime records per 100,000](../charts/unemployment_vs_crime.png)

Each point represents one month with both measurements. Pearson r = 0.35 (weak positive association) for unemployment rate versus crime rate, and r = 0.09 (very weak positive association) for employed population versus crime rate. The positive direction indicates that higher unemployment tended to accompany higher crime rates in this short window, but the observations are scattered and the sample is small. The findings do not establish that unemployment caused crime or that people associated with the incidents were unemployed.

## 6. Milestone F — Final interpretation, limitations and conclusion

[Original final report](milestones/F_Final_Report.docx) · [Seven-slide presentation](../presentation/Baltimore_Crime_Project.pptx)

The strongest descriptive patterns were associated with geography and time of day rather than employment. The data showed differences among reported crime counts by district and month, and 61.3% of records occurred in the evening or night. The employment-related correlations were not strong enough to establish employment as a major explanation for the crime patterns.

### Limitations and ethics

- A crime record is not necessarily a unique incident or victim; unreported crime is not reflected.
- The study covers just one year and eleven paired employment observations.
- Citywide unemployment cannot establish the employment status of an individual associated with a crime record.
- Police district and census boundaries differ; comparing raw district counts without population denominators can be misleading.
- Income, age demographics and other socioeconomic factors were not included in the final analysis. Seasonal changes, reporting practices and other confounders were not controlled.
- Retain record-level granularity for reproducibility without republishing unnecessary exact locations or victim demographics.

The next logical steps would be to add several years of comparable data, obtain population estimates aligned to police districts, evaluate reporting patterns and examine additional socioeconomic variables. Those extensions would allow a more complete analysis; they are not claimed as work completed.

This academic project demonstrates collecting data from multiple sources, using Python/Pandas to clean and organize records, merging datasets, using Excel to analyze and visualize results, validating counts, interpreting correlations cautiously and documenting the process.

## References

- [Baltimore Police Department, NIBRS Group A Crime Data, Open Baltimore](https://data.baltimorecity.gov/datasets/204beefe92a645d79fdf0969957bbdf8)
- [U.S. Bureau of Labor Statistics, Baltimore-Columbia-Towson labor force table](https://www.bls.gov/regions/mid-atlantic/data/xg-tables/ro3fx9517.htm) (Baltimore City rows)
- [U.S. Census Bureau, Baltimore city, Maryland QuickFacts](https://www.census.gov/quickfacts/fact/table/baltimorecitymaryland)
