# 09. Plant Productivity & Operational Efficiency

![Plant Productivity & Operational Efficiency preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (gauges + heatmap), schema and DAX are tailored to this dashboard.

**Domain:** B. Manufacturing and Operations · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (1,296 fact rows)

## Business question
How efficient are plants/lines/shifts (OEE), and where do downtime losses concentrate?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| OEE | 78.9% |
| Availability | 88.0% |
| Downtime / month (h) | 186 |
| Throughput (k units) | 1,240 |

## Data model
- **Fact:** `FactPlantOps` — grain: Day-aggregated Month x Plant x Line x Shift
- **Dimensions:** Plant (4), Line (3), Shift (3); DimDate (36 months)
- **Measures/columns:** Availability, Performance, Quality, DowntimeHours, ThroughputUnits
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. OEE Overview
- OEE gauges by plant
- Availability/Performance/Quality decomposition
### 2. Shift Heatmap
- Line x shift OEE heatmap
- Downtime Pareto by reason
### 3. Loss Analysis
- Six big losses waterfall
- MTBF/MTTR trend
### 4. Capacity
- Utilisation vs rated capacity
- Bottleneck line view

**Slicers:** Plant, Line, Shift, Month · **What-if/parameters:** What-if OEE +5 pp -> extra throughput/capacity value.
**Drillthrough/tooltips:** Drillthrough plant -> line -> downtime events. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| OEE % | `0.0%` |
| Availability % | `0.0%` |
| Downtime Hours | `#,##0" h"` |
| Throughput | `#,##0"k"` |
| OEE vs World Class | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- PLC/SCADA downtime codes mapped to six-big-losses
- Planned stops excluded from availability denominator
- Shift calendar join handles night-shift date attribution
- Sensor outliers (>100% performance) capped + flagged

## Insights & actions
- Night shift C OEE 6 pp below A — staffing/supervision gap.
- Changeover = #1 loss; SMED pilot cut 22 min/changeover.
- Baddi quality 99.2% best-in-network, share practices.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
