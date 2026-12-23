# 14. Customer and Product Profitability

![Customer and Product Profitability preview](preview.svg)

> Preview is a generated mock-up from the synthetic data — not a Power BI screenshot.
> Layout, chart mix (scatter + treemap), schema and DAX are tailored to this dashboard.

**Domain:** C. Commercial Analytics · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (900 fact rows)

## Business question
Which customers/products truly make money after cost-to-serve, and where is the tail destroying value?

## Headline KPIs (correctly formatted)
| KPI | Value |
|---|---|
| Net profitability | 21.4% |
| Top-20% contribution | 71.0% |
| Loss-making SKUs | 37 |
| Cost-to-serve % | 14.2% |

## Data model
- **Fact:** `FactProfitability` — grain: Month x Customer Segment x Product Group
- **Dimensions:** CustomerSegment (5), ProductGroup (5); DimDate (36 months)
- **Measures/columns:** Revenue, GrossProfit, CostToServe
- Files: `data/fact_data.csv`, `data/dim_date.csv`, `data/dim_*.csv`

## Report pages (4)
### 1. Profitability Overview
- Scatter margin % vs revenue by segment
- Whale curve cumulative profit
### 2. ABC Analysis
- ABC class treemap
- Tail SKU table
### 3. Cost-to-Serve
- CTS waterfall by segment
- Delivery cost drivers
### 4. Actions
- Price/terms renegotiation list
- Delist candidates

**Slicers:** Year, Customer Segment, Product Group · **What-if/parameters:** What-if CTS allocation key sensitivity.
**Drillthrough/tooltips:** Drillthrough segment -> customer -> SKU. · **Bookmarks:** Reset filters / Executive view / Detail view

## DAX measures (tailored — see `dax/measures.dax`)
| Measure | Format |
|---|---|
| Net Profit | `$#,##0.0,,"m"` |
| Net Margin % | `0.0%` |
| CTS % | `0.0%` |
| ABC Class | `General` |
| Cumulative Share % | `0.0%` |

## Power Query (see `power-query/queries.pq`)
- Activity-based CTS allocation keys documented in M comments
- Rebates allocated to customer, freight to order
- SKU master ABC refreshed monthly
- Negative-margin flag with reason codes

## Insights & actions
- Top 20% SKUs = 71% profit; tail 37 SKUs loss-making.
- Government CTS 2.3x trade — tender terms review.
- E-commerce margin positive only above $42 basket.

## Open in Power BI Desktop
1. Open `powerbi/*.pbip` (PBIP/PBIR/TMDL project with 4 pages + tailored semantic model).
2. Set the `pDataFolder` parameter to this dashboard's `data/` folder; Refresh.
3. Apply `theme/theme.json`; build/adjust visuals per `report-design.json` (positions, fields, formatting).
4. **File → Save As → .pbix** for a binary file. No .pbix is committed (Desktop-authored format).
