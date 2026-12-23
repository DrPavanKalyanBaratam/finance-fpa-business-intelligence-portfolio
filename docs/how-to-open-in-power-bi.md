# How to open in Power BI Desktop (and get a .pbix)

Power BI `.pbix` is a binary format authored by Power BI Desktop; this repo
therefore ships Power BI-ready packages plus a flagship PBIP template instead
of fabricated binaries.

## Option A — flagship PBIP (dashboard 01)
1. Open `dashboards/01-executive-financial-performance/powerbi/ExecutiveFinancialPerformance.pbip`
   in Power BI Desktop (PBIP = project folder: `.pbip` pointer + `.Report` (PBIR JSON)
   + `.SemanticModel` (TMDL text), per Microsoft's documented project format).
2. Refresh; if prompted, point data sources at `../data/*.csv`.
3. Apply `../theme/theme.json`, design pages per the dashboard README.
4. **File → Save As → Power BI file (.pbix)** for a binary, or keep PBIP for Git.

## Option B — any dashboard package
1. Get data → Text/CSV: load `data/fact_data.csv` + `data/dim_date.csv`
   (or paste `power-query/queries.pq` into a blank query's Advanced Editor).
2. Relate `DimDate[Date]` → `FactData[Date]`; mark DimDate as date table.
3. Paste measures from `dax/measures.dax` (Modeling → New measure).
4. Apply `theme/theme.json`; build the 4 pages in the dashboard README.
5. Save As `.pbix` (or `.pbip` for source control).

## Notes
- PBIP/PBIR/TMDL are Microsoft's text-based project formats for Git/CI-CD;
  Desktop may normalise files on first save and preview-feature settings may
  be required on older Desktop builds.
- All data is synthetic; replace CSVs with governed sources for production.
