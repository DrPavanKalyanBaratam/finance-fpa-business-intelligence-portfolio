# 19. Enterprise KPI and Performance Scorecard

![Enterprise KPI and Performance Scorecard preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (ragtable + gauges), schema and DAX are tailored to this dashboard.

**Domain:** D. Enterprise Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (1,152 fact rows)

## Business question
Are we winning on the balanced scorecard — financial, customer, process, people — this quarter?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Overall score | 82.4 |
| KPIs on track | 75.0% |
| Red KPIs | 2 |
| Score change QoQ | +3.2 pp |

## Data model
- **Fact:** `FactKPIScorecard` — grain: Month x Perspective x KPI
- **Dimensions:** Perspective (4), KPI (8); DimDate (36 months)
- **Measures/columns:** Actual, Target
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Scorecard
- RAG scorecard matrix by perspective
- Overall score gauge
### 2. KPI Trends
- Small-multiple KPI trends
- Target bands
### 3. Accountability
- Owner league table
- Overdue actions
### 4. Definitions
- KPI dictionary
- Target-setting method

**Slicers:** Perspective, Quarter · **What-if/parameters:** Bookmark: board view / executive view detail levels.
**Drillthrough/tooltips:** Drillthrough KPI -> driver dashboard. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| KPI Attainment % | `0.0%` |
| RAG | `General` |
| Overall Score | `0.0` |
| Red KPI Count | `#,##0` |

## Power Query (see `power-query/queries.pq`)
- KPI feeds harmonised to Actual/Target/Direction schema
- Lower-is-better KPIs inverted via Direction flag
- Weights table for overall score
- Manual KPIs via governed Excel template

## Insights & actions
- Overall 82.4, +3.2 QoQ; Process perspective lagging.
- OTIF red 2 quarters — capacity, not demand, constrained.
- Safety LTIFR best in 3 years.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
