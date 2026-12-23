# 02. Budget vs Actual Analysis

![Budget vs Actual Analysis preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (waterfall + heatmap), schema and DAX are tailored to this dashboard.

**Domain:** A. FP&A and Corporate Finance · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (2,592 fact rows)

## Business question
Where are we favourable/adverse to budget, what drives the variance, and is it timing or permanent?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Actual spend YTD | $76.1m |
| Variance vs budget | $-1.8m |
| Variance % | -4.2% |
| Favourable centres | 4 |

## Data model
- **Fact:** `FactBudgetActual` — grain: Month x Cost Centre x GL Account x Scenario
- **Dimensions:** CostCentre (6), GLAccount (6), Scenario (2); DimDate (36 months)
- **Measures/columns:** Amount
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Variance Overview
- Variance bridge waterfall Budget->Actual
- Favourable/(adverse) bar by cost centre
- RAG KPI cards
### 2. Heatmap
- Cost centre x GL account variance % heatmap
- Conditional-format matrix with data bars
### 3. Drivers & Commentary
- Top-10 adverse lines
- Timing vs permanent donut
- Owner commentary
### 4. Trend & Run-Rate
- Monthly variance trend
- Annualised run-rate vs full-year budget
- Outturn gauge

**Slicers:** Year, Month, Cost Centre, GL Account · **What-if/parameters:** Bookmarks YTD/QTD/Month; field parameter Variance $ / % / run-rate.
**Drillthrough/tooltips:** Drillthrough cost centre -> journal lines; tooltip: owner + commentary. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Actual | `$#,##0.0,,"m"` |
| Budget | `$#,##0.0,,"m"` |
| Variance $ | `$#,##0.0,,"m"` |
| Variance % | `0.0%` |
| Variance Colour | `General` |
| Run-Rate Outturn | `$#,##0.0,,"m"` |

## Power Query (see `power-query/queries.pq`)
- Append Actual + Budget extracts, Scenario added pre-append
- Map GL accounts to reporting groups (DimGLAccount)
- Remove reversal journals + intercompany eliminations
- Control-total reconciliation to trial balance

## Insights & actions
- IT consulting = 62% of adverse variance — two unbudgeted SOWs.
- Travel underspend is timing; Q4 bookings already committed.
- Marketing favourable but pipeline coverage fell — not a true saving.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
