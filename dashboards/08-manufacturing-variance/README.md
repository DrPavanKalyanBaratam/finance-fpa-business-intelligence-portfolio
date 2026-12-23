# 08. Manufacturing Variance Analysis

![Manufacturing Variance Analysis preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (waterfall + heatmap), schema and DAX are tailored to this dashboard.

**Domain:** B. Manufacturing and Operations · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (864 fact rows)

## Business question
Which variances (price, usage, efficiency, volume) explain cost overruns, and who owns them?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Total variance | $-2.6m |
| Variance % standard | -3.1% |
| Adverse variances | 9 |
| Favourable % | 38.0% |

## Data model
- **Fact:** `FactMfgVariance` — grain: Month x Plant x Variance Type
- **Dimensions:** Plant (4), VarianceType (6); DimDate (36 months)
- **Measures/columns:** VarianceAmount, StandardCost
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Variance Bridge
- Standard->Actual bridge by variance type
- Adverse/favourable KPI cards
### 2. Plant Heatmap
- Plant x variance-type heatmap
- RAG matrix
### 3. Root Cause
- Pareto of adverse drivers
- Owner/action table
### 4. Trend
- Rolling variance % trend
- Control-limit band

**Slicers:** Year, Plant, Variance Type · **What-if/parameters:** Bookmark: adverse-only / all variances.
**Drillthrough/tooltips:** Drillthrough variance type -> material/SKU detail. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Variance $ | `$#,##0.0,,"m"` |
| Variance % Standard | `0.0%` |
| Adverse Count | `#,##0` |
| Favourable % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Variance sign convention documented: + = adverse cost
- Standard vs actual quantity/price split in source view
- Exclude inventory revaluation postings
- Owner mapping DimVarianceOwner

## Insights & actions
- Material price = 55% of adverse — API spot buys.
- Usage variance in Baddi linked to yield on one SKU.
- Volume favourable masks efficiency slippage in Pune.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
