# 11. Inventory and Working Capital

![Inventory and Working Capital preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (stacked + trend), schema and DAX are tailored to this dashboard.

**Domain:** B. Manufacturing and Operations · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (576 fact rows)

## Business question
How much cash is trapped in inventory/receivables, and where is obsolescence building?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| DIO | 68 days |
| Cash conversion cycle | 54 days |
| Obsolete % | 8.5% |
| Working capital | $38.5m |

## Data model
- **Fact:** `FactWorkingCapital` — grain: Month x Plant x Inventory Class
- **Dimensions:** Plant (4), InventoryClass (4); DimDate (36 months)
- **Measures/columns:** InventoryValue, Receivables, Payables, COGS, ObsoleteProvision
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Working Capital Overview
- CCC bridge DIO+DSO-DPO
- WC trend
- KPI cards
### 2. Inventory Ageing
- Ageing buckets stacked bar
- Slow-moving SKU table
### 3. Plant Comparison
- DIO by plant ranking
- Inventory turns
### 4. Cash Release
- Scenario cash-release waterfall
- Provision adequacy

**Slicers:** Year, Plant, Inventory Class · **What-if/parameters:** What-if DIO/DSO/DPO sliders -> cash release.
**Drillthrough/tooltips:** Drillthrough class -> SKU ageing detail. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Inventory | `$#,##0.0,,"m"` |
| DIO | `#,##0" days"` |
| DSO | `#,##0" days"` |
| DPO | `#,##0" days"` |
| CCC | `#,##0" days"` |
| Obsolete % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Month-end snapshots only (balance-sheet grain), no summing across months in measures via LASTNONBLANK
- Ageing from last movement date
- Intercompany inventory eliminated
- Provision policy buckets applied in M

## Insights & actions
- DIO 68 days, +6 YoY — finished goods build ahead of launch.
- Obsolete concentrated in spares >24 months.
- 10-day DIO cut releases ~$6.5m cash.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
