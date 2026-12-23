# Finance FP&A Business Intelligence Portfolio

**Dr Pavan Kalyan Baratam** · Power BI · FP&A · Corporate Finance · Manufacturing · Commercial Analytics

![Executive Financial Performance preview](assets/previews/01-executive-financial-performance.svg)

> All datasets are **synthetic and seeded** (Jan 2024–Dec 2026) for showcase purposes.
> Preview images are generated mock-ups from that data, not Power BI screenshots.
> No binary `.pbix` is committed — each dashboard is a Power BI-ready package
> (data + DAX + Power Query + theme + design spec), with a flagship PBIP template.
> Open in Power BI Desktop and Save As `.pbix`. See [docs/how-to-open-in-power-bi.md](docs/how-to-open-in-power-bi.md).

## The 20 dashboards
| # | Dashboard | Domain | Headline KPIs | Preview |
|---|---|---|---|---|
| 1 | [Executive Financial Performance](dashboards/01-executive-financial-performance/README.md) | FP&A and Corporate Finance | Revenue, EBITDA, EBITDA Margin % | [Preview](assets/previews/01-executive-financial-performance.svg) |
| 2 | [Budget vs Actual Analysis](dashboards/02-budget-vs-actual/README.md) | FP&A and Corporate Finance | Variance $, Variance %, Favourable / (Adverse) | [Preview](assets/previews/02-budget-vs-actual.svg) |
| 3 | [Rolling Forecast & Forecast Accuracy](dashboards/03-rolling-forecast-accuracy/README.md) | FP&A and Corporate Finance | MAPE %, Forecast Bias %, Accuracy Score | [Preview](assets/previews/03-rolling-forecast-accuracy.svg) |
| 4 | [Long-Range Strategic Financial Planning](dashboards/04-long-range-strategic-planning/README.md) | FP&A and Corporate Finance | Revenue CAGR %, EBITDA Margin %, Cumulative FCF | [Preview](assets/previews/04-long-range-strategic-planning.svg) |
| 5 | [OPEX and Cost Centre Controlling](dashboards/05-opex-cost-centre-controlling/README.md) | FP&A and Corporate Finance | OPEX Variance %, Cost per FTE, Discretionary Spend % | [Preview](assets/previews/05-opex-cost-centre-controlling.svg) |
| 6 | [Profit & Loss Deep-Dive Analytics](dashboards/06-pl-deep-dive/README.md) | FP&A and Corporate Finance | Gross Margin %, EBIT Margin %, Net Margin % | [Preview](assets/previews/06-pl-deep-dive.svg) |
| 7 | [Cost of Goods Manufactured (COGM)](dashboards/07-cost-of-goods-manufactured/README.md) | Manufacturing and Operations | COGM per Unit, Material % of COGM, Conversion Cost | [Preview](assets/previews/07-cost-of-goods-manufactured.svg) |
| 8 | [Manufacturing Variance Analysis](dashboards/08-manufacturing-variance/README.md) | Manufacturing and Operations | Total Variance, Variance % of Standard, Adverse Variances | [Preview](assets/previews/08-manufacturing-variance.svg) |
| 9 | [Plant Productivity & Operational Efficiency](dashboards/09-plant-productivity-efficiency/README.md) | Manufacturing and Operations | OEE %, Throughput, Downtime Hours | [Preview](assets/previews/09-plant-productivity-efficiency.svg) |
| 10 | [Procurement & Supplier Analytics](dashboards/10-procurement-supplier-analytics/README.md) | Manufacturing and Operations | Spend Under Management %, Savings %, Price Inflation % | [Preview](assets/previews/10-procurement-supplier-analytics.svg) |
| 11 | [Inventory and Working Capital](dashboards/11-inventory-working-capital/README.md) | Manufacturing and Operations | Days Inventory Outstanding, Cash Conversion Cycle, Obsolete % | [Preview](assets/previews/11-inventory-working-capital.svg) |
| 12 | [Revenue Growth & Sales Performance](dashboards/12-revenue-growth-sales-performance/README.md) | Commercial Analytics | Revenue Growth %, Volume Growth %, Price Realisation | [Preview](assets/previews/12-revenue-growth-sales-performance.svg) |
| 13 | [Price-Volume-Mix Analysis](dashboards/13-price-volume-mix/README.md) | Commercial Analytics | Price Effect, Volume Effect, Mix Effect | [Preview](assets/previews/13-price-volume-mix.svg) |
| 14 | [Customer and Product Profitability](dashboards/14-customer-product-profitability/README.md) | Commercial Analytics | Net Profitability %, Top 20% Contribution, Loss-Making SKUs | [Preview](assets/previews/14-customer-product-profitability.svg) |
| 15 | [Regional and Country Performance](dashboards/15-regional-country-performance/README.md) | Commercial Analytics | Constant Currency Growth %, EBITDA Margin %, FX Impact | [Preview](assets/previews/15-regional-country-performance.svg) |
| 16 | [Commercial Forecasting](dashboards/16-commercial-forecasting/README.md) | Commercial Analytics | Forecast Accuracy %, Pipeline Coverage, Demand Signal | [Preview](assets/previews/16-commercial-forecasting.svg) |
| 17 | [Workforce and Headcount Planning](dashboards/17-workforce-headcount-planning/README.md) | Enterprise Analytics | Headcount vs Plan, Cost per FTE, Attrition % | [Preview](assets/previews/17-workforce-headcount-planning.svg) |
| 18 | [Cash Flow and Liquidity Analytics](dashboards/18-cash-flow-liquidity/README.md) | Enterprise Analytics | Free Cash Flow, Cash Conversion %, Liquidity Headroom | [Preview](assets/previews/18-cash-flow-liquidity.svg) |
| 19 | [Enterprise KPI and Performance Scorecard](dashboards/19-enterprise-kpi-scorecard/README.md) | Enterprise Analytics | Overall Score, KPIs On Track %, Red KPIs | [Preview](assets/previews/19-enterprise-kpi-scorecard.svg) |
| 20 | [Strategy Execution and Management Reporting](dashboards/20-strategy-execution-management-reporting/README.md) | Enterprise Analytics | Benefits vs Target %, Milestone Completion %, ROI | [Preview](assets/previews/20-strategy-execution-management-reporting.svg) |

## Architecture
```text
CSV (synthetic) ──► Power Query (M) ──► Star schema (DimDate + FactData)
                                        │
DAX measures (YoY · YTD · rolling 12M · RAG · dynamic titles)
                                        │
4 pages per dashboard: Overview → Trend & Variance → Deep-Dive → Detail
Slicers: Year · Quarter · Dimension · Scenario · Bookmarks · Drill-through
```
Details: [docs/architecture.md](docs/architecture.md) ·
[docs/data-dictionary.md](docs/data-dictionary.md) ·
[docs/design-system.md](docs/design-system.md)

## Repository structure
```text
dashboards/<nn>-<slug>/   README · preview.svg · data/ · dax/ · power-query/ · theme/
dashboards/01-.../powerbi/ flagship PBIP template (PBIR + TMDL)
assets/theme.json         shared Power BI theme
assets/previews/          20 SVG preview mock-ups
scripts/                  build_portfolio.py · generate_synthetic_data.py
docs/                     architecture · data dictionary · design system · how-to-open
```

## Regenerate everything
```bash
python3 scripts/build_portfolio.py            # full rebuild (deterministic)
python3 scripts/generate_synthetic_data.py    # data only
```

## Design system
Executive navy `#0B1F3A`, teal `#0FB5A8`, amber `#F5B544`, coral `#FF6B6B`;
Segoe UI; rounded cards, soft shadows, RAG semantics. See [docs/design-system.md](docs/design-system.md).

## About
FP&A leader showcasing end-to-end BI: financial planning, variance analytics,
manufacturing controlling, commercial insight and enterprise scorecards —
built as dynamic, board-ready Power BI experiences.

## Licence
MIT — see [LICENSE](LICENSE). Synthetic data only; no real company data.
