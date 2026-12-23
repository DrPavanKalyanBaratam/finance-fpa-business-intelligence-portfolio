# 16. Commercial Forecasting

![Commercial Forecasting preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (funnel + trend), schema and DAX are tailored to this dashboard.

**Domain:** C. Commercial Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (2,592 fact rows)

## Business question
Will pipeline and demand signals deliver the commercial forecast, by region/product?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Forecast accuracy | 93.0% |
| Pipeline coverage | 2.80x |
| Win rate | 34.0% |
| Demand signal index | 108.4 |

## Data model
- **Fact:** `FactCommercialForecast` — grain: Month x Region x Product Group x Stage
- **Dimensions:** Region (5), ProductGroup (4), Stage (5); DimDate (36 months)
- **Measures/columns:** PipelineValue, ForecastRevenue, ActualRevenue
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Forecast Overview
- Pipeline funnel by stage
- Forecast vs actual trend
### 2. Coverage
- Coverage by region bar
- Gap-to-target waterfall
### 3. Conversion
- Stage conversion rates
- Cycle-time trend
### 4. Demand Signals
- Search/prescription index vs sales
- Leading-indicator scatter

**Slicers:** Region, Product Group, Stage · **What-if/parameters:** What-if win-rate +/-10 pp on weighted pipeline.
**Drillthrough/tooltips:** Drillthrough region -> opportunity list. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Pipeline | `$#,##0.0,,"m"` |
| Weighted Pipeline | `$#,##0.0,,"m"` |
| Coverage x | `0.00"x"` |
| Forecast Accuracy % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- CRM stage history snapshotted weekly
- Win probability by stage from trailing-12M conversion
- De-duplicate opportunities across regions
- Demand index normalised to base=100

## Insights & actions
- Coverage 2.8x overall, West only 1.6x — risk to quarter.
- Negotiation-stage slippage up 9 days.
- Demand index leads sales by ~6 weeks in diabetes.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
