# 01. Executive Financial Performance

![Executive Financial Performance preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (combo + ranking), schema and DAX are tailored to this dashboard.

**Domain:** A. FP&A and Corporate Finance · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (540 fact rows)

## Business question
How is the enterprise performing versus plan, prior year and forecast — and where must leadership act this month?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Revenue (YTD) | $895.1m |
| EBITDA margin | 27.1% |
| FCF conversion | 51.0% |
| Revenue vs budget | 3.4% |

## Data model
- **Fact:** `FactFinancials` — grain: Month x Business Unit x Scenario
- **Dimensions:** BusinessUnit (5), Scenario (3); DimDate (36 months)
- **Measures/columns:** Revenue, EBITDA, NetIncome, FreeCashFlow, Capex
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (5)
### 1. Executive Overview
- KPI cards + sparkline + vs budget/PY
- Revenue & EBITDA combo (bars + margin line)
- BU ranking bar, conditional colour
- Insight callout
### 2. P&L Summary
- Income-statement matrix Actual/Budget/PY
- Margin bridge waterfall
- Variance commentary table
### 3. Business Unit Deep-Dive
- BU small multiples
- Scatter growth vs margin, bubble=revenue
- BU drillthrough detail
### 4. Cash & Outlook
- FCF waterfall
- Rolling-12M trend
- Forecast landing-zone band
### 5. Appendix & Definitions
- Measure definitions
- Refresh status
- Reconciliation checks

**Slicers:** Year, Quarter, Business Unit, Scenario · **What-if/parameters:** What-if parameters: revenue growth +/-5%, EBITDA margin +/-200 bps.
**Drillthrough/tooltips:** Drillthrough BU -> P&L Summary; tooltip page: monthly sparkline + vs budget. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Revenue | `$#,##0.0,,"m"` |
| EBITDA | `$#,##0.0,,"m"` |
| EBITDA Margin % | `0.0%` |
| Revenue vs Budget % | `0.0%` |
| Revenue YoY % | `0.0%` |
| FCF Conversion % | `0.0%` |
| RAG vs Budget | `General` |

## Power Query (see `power-query/queries.pq`)
- Parameterise pDataFolder + scenario list
- Unpivot ERP scenario columns into Scenario attribute
- Merge DimBusinessUnit for BU hierarchy/ownership
- Flag current month; fiscal year/quarter from DimDate

## Insights & actions
- Diagnostics margin trails group by ~4 pp — price/mix review scheduled.
- FCF conversion >65% funds capex without drawing the revolver.
- Corporate cost growth outpaces revenue; hiring-freeze scenario modelled.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 5 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
