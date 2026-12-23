# Rolling Forecast & Forecast Accuracy

![Preview mock-up](preview.svg)

> Preview above is a generated mock-up from the synthetic data — not a Power BI screenshot.

**Category:** A. FP&A and Corporate Finance · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 (180 rows)

## Business question
How accurate is each forecast vintage, and is bias creeping into the rolling outlook?

## KPIs
- **MAPE %**
- **Forecast Bias %**
- **Accuracy Score**
- **Vintage Drift**
- **Outlook vs Budget**

## Report pages & visuals
| Page | Visuals |
|---|---|
| Executive Overview | KPI cards with RAG, Forecast Revenue trend (area), Forecast Vintage ranking (bar), insight text box |
| Trend & Variance | YoY / budget variance waterfall, rolling-12M line, small multiples by Forecast Vintage |
| Deep-Dive / Drivers | Driver decomposition tree, scatter (growth vs margin), heatmap Forecast Vintage × Quarter |
| Detail & Drill-Through | Drill-through detail table, conditional formatting, export-ready matrix |

## Slicers (dynamic)
Year · Quarter · Forecast Vintage · Scenario — sync slicers across pages; use bookmarks for
"Executive", "Variance" and "Detail" views and field parameters to switch measures.

## Data model
- `data/fact_data.csv` — grain: Month × Forecast Vintage; measures: Forecast Revenue, Actual Revenue, Forecast EBITDA
- `data/dim_date.csv` — calendar table (mark as Date table in Power BI)
- Star schema: `DimDate[Date]` 1→* `FactData[Date]`; hide raw measure columns, expose DAX measures only.

## DAX logic
See [`dax/measures.dax`](dax/measures.dax): base measures, PY/YoY %, YTD, rolling 12M,
share %, dynamic titles and RAG status. KPI-specific measures are listed at the end of the file.

## Power Query
See [`power-query/queries.pq`](power-query/queries.pq): parameterised folder path, typed
columns, null-date filter and sort. Set `pFolder` to this dashboard's `data` folder.

## Theme
[`theme/theme.json`](theme/theme.json) — shared "FP&A Executive Dark" theme
(View → Themes → Browse for themes).

## How to open in Power BI Desktop
1. Open Power BI Desktop → **Get data → Text/CSV** → load `data/fact_data.csv` and `data/dim_date.csv`
   (or paste the Power Query M script via Transform data → Blank Query → Advanced Editor).
2. Model view: relate `DimDate[Date]` → `FactData[Date]`; mark DimDate as the date table.
3. Modeling → New measure: paste measures from `dax/measures.dax`.
4. View → Themes → Browse: apply `theme/theme.json`.
5. Build the four pages above, add slicers, then **File → Save As → .pbix**
   (or Save As → Power BI Project (.pbip) for Git-friendly text format).

> No binary `.pbix` is committed: it cannot be authored reliably outside Power BI Desktop.
> This package is Power BI-ready; the flagship PBIP template in dashboard 01 shows the
> project-folder structure. See [../../docs/how-to-open-in-power-bi.md](../../docs/how-to-open-in-power-bi.md).

## Insights the dashboard surfaces
- Trend inflection points and seasonality in Forecast Revenue over 36 months.
- Concentration: top Forecast Vintage share and long-tail contribution.
- Variance drivers ranked by absolute impact, with RAG escalation for adverse moves.

## Regenerate data
```bash
python3 ../../scripts/generate_synthetic_data.py
```
