# 03. Rolling Forecast & Forecast Accuracy

![Rolling Forecast & Forecast Accuracy preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (fan + heatmap), schema and DAX are tailored to this dashboard.

**Domain:** A. FP&A and Corporate Finance · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (576 fact rows)

## Business question
How accurate and unbiased is the rolling forecast by horizon, and where does optimism creep in?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| MAPE (3M) | 3.8% |
| Forecast bias | 2.1% |
| Accuracy score | 96.2% |
| Vintages tracked | 24 |

## Data model
- **Fact:** `FactForecast` — grain: Forecast vintage x Target month x Business Unit x Horizon
- **Dimensions:** BusinessUnit (4), Horizon (4); DimDate (36 months)
- **Measures/columns:** ForecastRevenue, ActualRevenue
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Accuracy Overview
- Fan chart actual vs forecast vintages
- MAPE by horizon bar
- Bias gauge
### 2. Horizon Analysis
- MAPE heatmap BU x horizon
- Error distribution histogram
### 3. Bias & Behaviour
- Signed-error trend
- Optimism scatter by BU
### 4. Landing Zone
- Forecast vs budget bridge
- Confidence band
- Risk/opportunity register

**Slicers:** Business Unit, Horizon, Vintage · **What-if/parameters:** What-if bias-correction factor on current landing zone.
**Drillthrough/tooltips:** Drillthrough BU -> vintage detail; tooltip: error by target month. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Abs % Error | `0.0%` |
| MAPE % | `0.0%` |
| Bias % | `0.0%` |
| Accuracy Score | `0.0%` |
| Forecast Value Add % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Vintages immutable: append monthly snapshots, never overwrite
- HorizonMonths = DATEDIFF(vintage, target month, MONTH)
- Actuals joined only for closed target months
- |error| > 25% routed to exception table

## Insights & actions
- 3M MAPE 3.8% beats 5% target; 12M bias +2.1% = optimism.
- Diagnostics over-forecasts launch volumes every vintage.
- Value-add turns negative beyond 9M — shorten detailed horizon.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
