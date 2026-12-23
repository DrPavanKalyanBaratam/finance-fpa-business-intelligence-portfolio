# 12. Revenue Growth & Sales Performance

![Revenue Growth & Sales Performance preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (waterfall + ranking), schema and DAX are tailored to this dashboard.

**Domain:** C. Commercial Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (2,592 fact rows)

## Business question
Where is growth coming from — volume, price, new products, regions — and who is beating target?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Revenue growth YoY | 12.4% |
| Volume growth | 8.2% |
| Target achievement | 110.5% |
| Price realisation | 3.9% |

## Data model
- **Fact:** `FactSales` — grain: Month x Region x Product Group x Channel
- **Dimensions:** Region (5), ProductGroup (5), Channel (4); DimDate (36 months)
- **Measures/columns:** Revenue, VolumeUnits, TargetRevenue
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Growth Overview
- Growth bridge PY->CY
- Monthly revenue + target line
- KPI cards
### 2. Region & Channel
- Region ranking
- Channel mix donut
- Heatmap region x group
### 3. Salesforce
- Territory league table
- Target achievement distribution
### 4. New Products
- Launch curve vs plan
- Contribution %

**Slicers:** Year, Region, Product Group, Channel · **What-if/parameters:** Field parameter Region/Channel/Product view switch.
**Drillthrough/tooltips:** Drillthrough region -> territory -> SKU. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Revenue | `$#,##0.0,,"m"` |
| Growth YoY % | `0.0%` |
| Target Achievement % | `0.0%` |
| Price Realisation | `$#,##0.00` |
| Share % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Gross-to-net: rebates/returns as negative revenue lines
- Territory hierarchy from CRM, effective-dated
- Exports FX at invoice rate + constant-FX column
- Target allocation version pinned

## Insights & actions
- Growth 12.4%: volume 8.2, price 3.9, new products rest.
- E-commerce +31% but margin dilutive — basket review.
- West region misses target 3 quarters running.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
