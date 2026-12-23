# 20. Strategy Execution and Management Reporting

![Strategy Execution and Management Reporting preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (gantt + ranking), schema and DAX are tailored to this dashboard.

**Domain:** D. Enterprise Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (864 fact rows)

## Business question
Are strategic initiatives delivering milestones and benefits on time, on budget, with ROI?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Benefits vs target | 87.2% |
| Milestone completion | 77.0% |
| Initiative ROI | 2.40x |
| At-risk initiatives | 2 |

## Data model
- **Fact:** `FactStrategy` — grain: Month x Initiative x Workstream
- **Dimensions:** Initiative (6), Workstream (4); DimDate (36 months)
- **Measures/columns:** BenefitsRealised, BenefitsTarget, MilestonesDone, MilestonesDue, Spend
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Strategy Overview
- Initiative Gantt timeline
- Benefits vs target bars
- KPI cards
### 2. Benefits Realisation
- Cumulative benefits S-curve
- Benefits waterfall
### 3. Delivery Health
- RAG by initiative/workstream
- Dependency map table
### 4. Management Report
- One-page exec summary layout
- Decisions required

**Slicers:** Initiative, Workstream, Quarter · **What-if/parameters:** Bookmark: steering-group / board reporting views.
**Drillthrough/tooltips:** Drillthrough initiative -> workstream milestones. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Benefits % Target | `0.0%` |
| Milestone % | `0.0%` |
| ROI x | `0.00"x"` |
| Cumulative Benefits | `$#,##0.0,,"m"` |

## Power Query (see `power-query/queries.pq`)
- PMO tracker + finance benefits validation join
- Milestone baseline vs forecast dates kept separate
- Benefits double-count check across initiatives
- RAG rules documented in DimInitiative

## Insights & actions
- Cost Excellence ahead: 112% benefits, ROI 3.1x.
- Digital Factory milestones slipping — vendor dependency.
- Two initiatives at risk; decision paper for steering group.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
