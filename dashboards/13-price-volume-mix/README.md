# 13. Price-Volume-Mix Analysis

![Price-Volume-Mix Analysis preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (waterfall + stacked), schema and DAX are tailored to this dashboard.

**Domain:** C. Commercial Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (900 fact rows)

## Business question
Exactly how much of revenue/margin change is price, volume, mix and FX?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Price effect | $6.5m |
| Volume effect | $13.8m |
| Mix effect | $-2.1m |
| FX effect | $-1.9m |

## Data model
- **Fact:** `FactPVM` — grain: Month x Product Group x Region
- **Dimensions:** ProductGroup (5), Region (5); DimDate (36 months)
- **Measures/columns:** RevenuePY, RevenueCY, VolumePY, VolumeCY
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. PVM Bridge
- Waterfall PY->CY price/volume/mix/FX
- KPI effect cards
### 2. Product PVM
- Stacked effects by product group
- Margin PVM
### 3. Region PVM
- Heatmap region x effect
- Price elasticity scatter
### 4. Method & Checks
- Formula audit table
- Residual check = 0

**Slicers:** Year, Product Group, Region · **What-if/parameters:** Toggle revenue PVM / gross-margin PVM (calculation group).
**Drillthrough/tooltips:** Drillthrough product group -> SKU PVM. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Price Effect | `$#,##0.0,,"m"` |
| Volume Effect | `$#,##0.0,,"m"` |
| Mix Effect | `$#,##0.0,,"m"` |
| Revenue CY | `$#,##0.0,,"m"` |
| Revenue PY | `$#,##0.0,,"m"` |

## Power Query (see `power-query/queries.pq`)
- PY/CY aligned at SKU-region grain before aggregation
- New/discontinued SKUs flagged — excluded from price effect
- FX effect isolated using constant-currency CY
- Residual check column must net to zero

## Insights & actions
- Price +$6.5m despite tender pressure in institutional channel.
- Mix -$2.1m: shift to lower-margin anti-infectives.
- Volume quality high: 70% from focus brands.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
