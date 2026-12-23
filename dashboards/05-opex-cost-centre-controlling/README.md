# 05. OPEX and Cost Centre Controlling

![OPEX and Cost Centre Controlling preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (treemap + ranking), schema and DAX are tailored to this dashboard.

**Domain:** A. FP&A and Corporate Finance · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (2,016 fact rows)

## Business question
Which cost centres and categories drive OPEX, and where is discretionary spend leaking?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| OPEX YTD | $89.5m |
| OPEX % revenue | 18.4% |
| Cost per FTE | $148k |
| Discretionary % | 27.0% |

## Data model
- **Fact:** `FactOpex` — grain: Month x Cost Centre x Spend Category
- **Dimensions:** CostCentre (8), SpendCategory (7); DimDate (36 months)
- **Measures/columns:** Opex, HeadcountFTE
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. OPEX Overview
- Treemap cost centre x category
- OPEX trend + budget line
- KPI cards
### 2. Cost Centre League
- Cost/FTE ranking
- Variance heatmap centre x month
### 3. Discretionary Spend
- Contractor/consulting trend
- Top vendors
- Approval exceptions
### 4. Actions
- Savings tracker
- Run-rate vs target gauge

**Slicers:** Year, Cost Centre, Spend Category · **What-if/parameters:** Field parameter: Centre / Category / Vendor view.
**Drillthrough/tooltips:** Drillthrough centre -> vendor lines; tooltip cost/FTE trend. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| OPEX | `$#,##0.0,,"m"` |
| Cost per FTE | `$#,##0` |
| Discretionary % | `0.0%` |
| OPEX YoY % | `0.0%` |
| Share of OPEX % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- GL -> SpendCategory mapping; unmapped to Other + alert
- HR FTE snapshot joined centre+month (last wins)
- One-off/restructuring flagged, excluded from underlying
- Vendor alias normalisation table

## Insights & actions
- Contractors 19% of OPEX, concentrated in IT/Supply Chain.
- Legal cost/FTE 1.6x median — panel renegotiation candidate.
- Facilities run-rate -8% post-consolidation, ahead of plan.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
