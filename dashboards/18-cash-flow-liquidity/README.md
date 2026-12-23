# 18. Cash Flow and Liquidity Analytics

![Cash Flow and Liquidity Analytics preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (waterfall + trend), schema and DAX are tailored to this dashboard.

**Domain:** D. Enterprise Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (576 fact rows)

## Business question
How much liquidity headroom do we have, what drives cash conversion, and when is the trough?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Free cash flow | $54.2m |
| Cash conversion | 68.0% |
| Liquidity headroom | $86.0m |
| Net debt / EBITDA | 1.35x |

## Data model
- **Fact:** `FactCashFlow` — grain: Month x Entity x Cash Flow Category
- **Dimensions:** Entity (4), CashCategory (4); DimDate (36 months)
- **Measures/columns:** CashFlow, OpeningCash, DebtDrawn
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Liquidity Overview
- Cash waterfall opening->closing
- Headroom gauge vs covenant
### 2. 13-Week Cash
- Weekly inflow/outflow bars
- Trough marker
### 3. Conversion
- EBITDA->FCF bridge
- WC movement split
### 4. Debt & Covenants
- Maturity profile
- Covenant headroom trend

**Slicers:** Entity, Year, Cash Category · **What-if/parameters:** What-if DSO delay / capex deferral on trough.
**Drillthrough/tooltips:** Drillthrough entity -> bank account detail. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Operating CF | `$#,##0.0,,"m"` |
| Free Cash Flow | `$#,##0.0,,"m"` |
| Liquidity Headroom | `$#,##0.0,,"m"` |
| Cash Conversion % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Bank statement categorisation rules in M function
- 13-week forecast appended with Scenario flag
- Restricted cash excluded from headroom
- Debt schedule joined for maturity profile

## Insights & actions
- Trough in week 9 still leaves $31m headroom.
- Conversion 68% — WC release offsets capex peak.
- No maturities >$20m until 2028.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
