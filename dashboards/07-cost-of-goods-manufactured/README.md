# 07. Cost of Goods Manufactured (COGM)

![Cost of Goods Manufactured (COGM) preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (stacked + ranking), schema and DAX are tailored to this dashboard.

**Domain:** B. Manufacturing and Operations · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (2,592 fact rows)

## Business question
What does each unit truly cost to make, and which cost elements inflate unit cost?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| COGM per unit | 18.4 |
| Material % COGM | 54.0% |
| Conversion cost/unit | 6.9 |
| COGM vs standard | 2.3% |

## Data model
- **Fact:** `FactCOGM` — grain: Month x Plant x Product Family x Cost Element
- **Dimensions:** Plant (4), ProductFamily (4), CostElement (5); DimDate (36 months)
- **Measures/columns:** Cost, UnitsProduced
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Unit Cost Overview
- Stacked cost/unit by element
- COGM trend + standard line
- KPI cards
### 2. Plant Comparison
- Plant unit-cost ranking
- Element mix 100% stacked
### 3. Material Drivers
- API price index vs material cost
- Yield loss table
### 4. Standard Costing
- Actual vs standard variance
- Revaluation impact

**Slicers:** Year, Plant, Product Family · **What-if/parameters:** What-if API price +10% / energy tariff scenarios on unit cost.
**Drillthrough/tooltips:** Drillthrough plant -> batch cost; tooltip yield %. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| COGM | `$#,##0.0,,"m"` |
| Units | `#,##0"k"` |
| COGM per Unit | `$#,##0.00` |
| Material % | `0.0%` |
| Conversion Cost per Unit | `$#,##0.00` |

## Power Query (see `power-query/queries.pq`)
- MES production orders joined to cost ledger on Plant+Month+Family
- Scrap/rework cost reclassified to Yield Loss element
- Standard cost version pinned per fiscal year
- Units normalised to standard pack size

## Insights & actions
- Injectables unit cost +6% — energy tariff + vial price.
- Hyderabad material % lowest: API dual-sourcing working.
- Depreciation step-up in Pune until utilisation >75%.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
