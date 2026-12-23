# 17. Workforce and Headcount Planning

![Workforce and Headcount Planning preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (pyramid + heatmap), schema and DAX are tailored to this dashboard.

**Domain:** D. Enterprise Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (2,592 fact rows)

## Business question
Do we have the right headcount, cost and skills in the right places — vs plan and attrition risk?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Headcount vs plan | 92.3% |
| Attrition (ann.) | 13.8% |
| Cost per FTE | $96k |
| Open requisitions | 58 |

## Data model
- **Fact:** `FactWorkforce` — grain: Month x Function x Location x Level
- **Dimensions:** Function (7), Location (4), Level (4); DimDate (36 months)
- **Measures/columns:** Headcount, PlannedHC, Joiners, Leavers, PeopleCost
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Workforce Overview
- Headcount pyramid by level
- HC vs plan trend
- KPI cards
### 2. Attrition
- Attrition heatmap function x location
- Regretted loss trend
### 3. Cost & Productivity
- Cost/FTE ranking
- Revenue per FTE
### 4. Hiring Plan
- Joiners/leavers waterfall
- Requisition ageing

**Slicers:** Function, Location, Level · **What-if/parameters:** What-if attrition/hiring pace -> year-end HC & cost.
**Drillthrough/tooltips:** Drillthrough function -> location detail. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Headcount | `#,##0` |
| HC vs Plan % | `0.0%` |
| Attrition % | `0.0%` |
| Cost per FTE | `$#,##0` |
| Net Movement | `#,##0` |

## Power Query (see `power-query/queries.pq`)
- HRIS month-end snapshot; joiners/leavers event tables
- Contractors separate flag, excluded from HC
- Level banding harmonised across entities
- PII excluded: aggregated grain only

## Insights & actions
- Quality attrition 19% — shift premium review.
- Leadership span of control widened to 1:9, healthy.
- 58 open reqs, 21 aged >60 days in Manufacturing.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
