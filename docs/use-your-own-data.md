# Use your own data

These dashboards are **Power BI projects (PBIP)**, not binary `.pbix` files.
Open a dashboard's `.pbip` in Power BI Desktop, refresh, then **File → Save As → .pbix**.

## Option 1 — Use the included synthetic dataset
1. Download/clone this repository.
2. Open `dashboards/<dashboard>/powerbi/*.pbip` in Power BI Desktop.
3. If prompted for a file path, point the Power Query parameter to that dashboard's `data/` folder.
4. Refresh, explore slicers/drillthrough, Save As `.pbix`.

## Option 2 — Replace with your own data (same columns)
1. Keep the same column names and data types as `data/fact_data.csv` and dimension CSVs.
2. Replace the CSV contents with your data (do not rename headers).
3. Refresh in Power BI Desktop. DAX measures, visuals and theme keep working.

## Option 3 — Your data has different columns
1. In Power Query, map/rename your columns to the expected names, or edit the M steps in `power-query/queries.pq`.
2. Fix data types (dates as Date, amounts as Decimal, IDs as Text).
3. Check relationships in Model view (fact date → DimDate, dimension keys).
4. Refresh and validate KPI totals against your source before sharing.

## Checklist before publishing
- [ ] Totals reconcile to source system
- [ ] Date table marked as date table, no blank dates
- [ ] No private/company-confidential data in a public repo
- [ ] Row-level security tested if sharing by region/business unit
- [ ] Refresh schedule and gateway configured if using Power BI Service
