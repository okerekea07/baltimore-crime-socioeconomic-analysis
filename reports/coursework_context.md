# Project context and development

## Milestone A — proposal

The original research question examined relationships between geography, time, socioeconomic factors and reported crime within Baltimore City. The motivation was to practice data analysis on a public-safety problem and investigate patterns without making causal claims.

## Milestone B — data collection

The initial plan considered 2022–2024 crime, Census tract ACS income/age/population and BLS unemployment. Matching Census tracts and police districts would have required a separate geographic crosswalk. The final scope instead used Baltimore City crime data for 2025, citywide monthly labor force statistics, and a July 1 population estimate. Income, age demographics and district-level socioeconomic analysis were not completed.

## Milestone C — cleaning

- Original NIBRS export: 282,916 records; 2025 filter: 53,893 records.
- No duplicated RowIDs in the 2025 rows; a record is not necessarily a unique incident.
- Selected relevant descriptive and date, district and neighborhood columns.
- Sixteen missing neighborhoods labeled Unknown. Missing weapon information labeled Not recorded; missing ages remained blank.
- Derived month, weekday, hour, and time bands (night 00–05, morning 06–11, afternoon 12–17, evening 18–23).
- Verified raw and cleaned crime inputs against the final monthly aggregate table. All 53,893 record-level rows are included in the public monthly extracts; original unchanged source files remain separate.

## Milestone D — analysis

The Excel workbook combines monthly crime counts, nine district totals, time-of-day totals, labor-force figures and the 2025 citywide population of 569,997. October employment data is unavailable because of the federal government shutdown; October crime data is retained. Descriptive statistics and Pearson correlation are used.

Results: 53,893 records, approximately 9,455 per 100,000 residents over the year; February 3,711 and July 4,845. Central had 7,621 records and Southeast 7,440; Southwest had 4,995. Evening and night account for 61.3%. Mean monthly unemployment is 5.22% across the 11 observed months. Unemployment-rate correlation is 0.350, employed population 0.093. The same annual population denominator makes correlations with records and records per 100,000 identical.

## Milestone E — visualization

Five figures follow the final five-figure plan: district counts, time of day, monthly crime, monthly unemployment (October gap), and unemployment versus monthly records per 100,000. The latest original Excel workbook includes five charts; the final separate scatterplot workbook is included too. The Python figures reproduce the results, but are separate portfolio adaptations, not original coursework screenshots.

The 11-month comparison, one-year study period and absence of district-specific population estimates restrict interpretation. No result establishes causation. Additional years, suitable population denominators and confounding variables would improve the analysis.

## Milestone F — final report

The final report (December 18, 2026) concludes that recorded crime patterns by location and time were clearer than the relationship with employment. It describes the data cleaning and merge, five visualizations, descriptive correlations, ethical considerations, and limitations. Correlations are not evidence of individual-level relationships or causation. The academic analysis is complete.

## Original reports

The original Milestones A–F and the E five-figure planning document are included in [milestones/](milestones/). The five-figure planning and final report documents contain original screenshot placeholders; the E report has embedded figures. The [complete walkthrough](workflow_and_interpretation.md) supplies all five actual charts and interpretations, and the [presentation](../presentation/Baltimore_Crime_Project.pptx) provides the seven-slide summary.
