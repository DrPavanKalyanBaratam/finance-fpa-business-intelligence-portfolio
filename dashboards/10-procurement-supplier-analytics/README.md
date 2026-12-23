# 10. Procurement & Supplier Analytics

![Procurement & Supplier Analytics preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (scatter + ranking), schema and DAX are tailored to this dashboard.

**Domain:** B. Manufacturing and Operations · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (1,728 fact rows)

## Business question
Where does spend concentrate, are savings real, and which suppliers create risk?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Spend under mgmt | 82.0% |
| Savings % | 5.8% |
| Price inflation | 4.1% |
| Suppliers >$1m | 14 |

## Data model
- **Fact:** `FactProcurement` — grain: Month x Category x Supplier
- **Dimensions:** Category (6), Supplier (8); DimDate (36 months)
- **Measures/columns:** Spend, Savings, POCount
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Spend Overview
- Category spend treemap
- Savings trend
- KPI cards
### 2. Supplier Risk
- Scatter spend vs dependency
- Single-source flags
- Kraljic matrix
### 3. Savings Pipeline
- Savings waterfall negotiated->realised
- Leakage table
### 4. Compliance
- PO compliance %
- Maverick spend by plant

**Slicers:** Year, Category, Supplier · **What-if/parameters:** What-if inflation pass-through on API basket.
**Drillthrough/tooltips:** Drillthrough supplier -> PO lines; tooltip contract expiry. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Spend | `$#,##0.0,,"m"` |
| Savings % | `0.0%` |
| Avg PO Value | `$#,##0` |
| Top-5 Supplier Share % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Supplier master de-duplication via DUNS/alias table
- Savings validated: baseline price x volume, finance sign-off flag
- FX converted at PO-date rate
- Category taxonomy mapping from UNSPSC

## Insights & actions
- Top-5 suppliers = 48% spend; two single-source APIs.
- Realised savings 71% of negotiated — leakage in packaging.
- Maverick spend down to 6% after catalogue rollout.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
