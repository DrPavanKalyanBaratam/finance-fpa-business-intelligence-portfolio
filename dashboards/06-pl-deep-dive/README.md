# 06. Profit & Loss Deep-Dive Analytics

![Profit & Loss Deep-Dive Analytics preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (waterfall + trend), schema and DAX are tailored to this dashboard.

**Domain:** A. FP&A and Corporate Finance · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (1,296 fact rows)

## Business question
How does gross margin convert to net margin, and which lines explain margin movement?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Gross margin | 58.4% |
| EBIT margin | 24.1% |
| Net margin | 17.6% |
| Margin change YoY | +1.4 pp |

## Data model
- **Fact:** `FactPL` — grain: Month x Business Unit x PL Line
- **Dimensions:** BusinessUnit (4), PLLine (9); DimDate (36 months)
- **Measures/columns:** Amount
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Margin Overview
- P&L waterfall Revenue->Net Income
- Margin % trend
- KPI cards
### 2. Margin Bridge
- YoY bridge price/volume/cost/FX
- BU margin ranking
### 3. Line-Item Analysis
- Common-size P&L matrix
- SG&A ratio trend
### 4. Profitability Pools
- BU x product-group heatmap
- Loss pockets table

**Slicers:** Year, Quarter, Business Unit · **What-if/parameters:** Calculation group: Reported / Constant FX / Underlying.
**Drillthrough/tooltips:** Drillthrough PL line -> BU split; tooltip common-size %. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| PL Amount | `$#,##0.0,,"m"` |
| Gross Margin % | `0.0%` |
| EBIT Margin % | `0.0%` |
| Common Size % | `0.0%` |
| Margin pp Change | `0.0" pp"` |

## Power Query (see `power-query/queries.pq`)
- DimPLLine sort order; costs signed negative
- Intercompany eliminations before load
- Reported + constant-currency amount columns
- Net income reconciled to statutory pack

## Insights & actions
- Gross margin +140 bps: price +210, input cost -90, mix +20.
- SG&A ratio flat despite wage inflation — automation offset.
- Diagnostics diluted by launch R&D, recovering H2.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
