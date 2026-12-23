# 04. Long-Range Strategic Financial Planning

![Long-Range Strategic Financial Planning preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (scenariolines + ranking), schema and DAX are tailored to this dashboard.

**Domain:** A. FP&A and Corporate Finance · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (576 fact rows)

## Business question
What do 5-year scenarios imply for growth, margin, capex intensity and shareholder returns?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Revenue CAGR 5Y | 8.4% |
| EBITDA margin 2030 | 31.2% |
| Cumulative FCF | $612.0m |
| Net debt / EBITDA | 1.35x |

## Data model
- **Fact:** `FactLongRangePlan` — grain: Year x Scenario x Business Unit
- **Dimensions:** Scenario (4), BusinessUnit (4); DimDate (36 months)
- **Measures/columns:** Revenue, EBITDA, Capex, FreeCashFlow, NetDebt
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (5)
### 1. Scenario Overview
- Scenario revenue lines 2026-2030
- CAGR/margin KPI cards
- Scenario bookmark buttons
### 2. Value Creation
- Cumulative FCF area by scenario
- ROIC vs WACC bar
- EPS accretion bridge
### 3. Capital Allocation
- Capex intensity % revenue
- Dividend/buyback capacity waterfall
### 4. Sensitivity
- Tornado growth/margin/FX
- Break-even margin table
### 5. Assumptions
- Driver tree volume/price/mix/FX
- Assumption register

**Slicers:** Scenario, Business Unit · **What-if/parameters:** What-if growth/margin/FX sliders recompute 2030 landing.
**Drillthrough/tooltips:** Scenario bookmarks; drillthrough BU -> driver tree. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Revenue CAGR % | `0.0%` |
| EBITDA Margin % | `0.0%` |
| Cumulative FCF | `$#,##0,,"m"` |
| Net Debt / EBITDA | `0.00"x"` |
| Capex Intensity % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Scenario submissions appended with Scenario key; base year = actuals
- Drivers in parameter table, never hard-coded in measures
- Planning FX rates by year from DimFX
- Tie scenario revenue to BU submission control totals

## Insights & actions
- Base CAGR 8.4%, margin +180 bps by 2030.
- Downside keeps leverage <2.0x — covenant headroom intact.
- Stretch needs capex intensity +90 bps — capacity call in 2027.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 5 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
