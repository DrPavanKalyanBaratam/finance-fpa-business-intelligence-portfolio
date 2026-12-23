# 15. Regional and Country Performance

![Regional and Country Performance preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (ranking + heatmap), schema and DAX are tailored to this dashboard.

**Domain:** C. Commercial Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (864 fact rows)

## Business question
Which countries/regions drive growth and margin, reported vs constant currency?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Constant-FX growth | 9.6% |
| Reported growth | 7.1% |
| EBITDA margin | 25.7% |
| FX impact | $-4.2m |

## Data model
- **Fact:** `FactRegional` — grain: Month x Country x Business Unit
- **Dimensions:** Country (8), BusinessUnit (3); DimDate (36 months)
- **Measures/columns:** Revenue, EBITDA, FXImpact
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Country Overview
- Country ranking bars growth + margin
- Map visual (filled map)
### 2. FX Analysis
- Reported vs constant-FX bridge
- Currency exposure table
### 3. Margin Pools
- Country x BU heatmap
- Margin pool treemap
### 4. Outlook
- Country forecast landing
- Risk flags

**Slicers:** Year, Country, Business Unit · **What-if/parameters:** Calculation group Reported / Constant FX.
**Drillthrough/tooltips:** Drillthrough country -> entity P&L. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Revenue | `$#,##0.0,,"m"` |
| Constant FX Revenue | `$#,##0.0,,"m"` |
| EBITDA Margin % | `0.0%` |
| Country Share % | `0.0%` |
| Growth pp vs Group | `0.0" pp"` |

## Power Query (see `power-query/queries.pq`)
- Local currency + reported USD + constant-FX columns
- Country hierarchy Region>Country>Entity
- Transfer-pricing eliminations flagged
- FX rates table versioned by month

## Insights & actions
- Vietnam +18% constant-FX, margin accretive.
- Brazil reported growth masks -6% FX drag.
- USA margin pool largest but growth slowing to 3%.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
