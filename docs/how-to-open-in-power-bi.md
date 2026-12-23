# How to open in Power BI Desktop

Each dashboard is a complete Power BI-ready package — **not** a fabricated binary `.pbix`
(that format can only be authored by Power BI Desktop itself).

1. Install/open **Power BI Desktop** (enable PBIP preview if your build requires it:
   File → Options → Preview features → Power BI Project (.pbip) save option).
2. Open `dashboards/<dashboard>/powerbi/<Name>.pbip`. It contains the PBIR report
   (4–5 tailored pages) and TMDL semantic model (fact, dimensions, tailored DAX measures).
3. Set parameter `pDataFolder` to the dashboard `data/` folder and **Refresh**.
4. Apply `theme/theme.json` (View → Themes → Browse) and arrange visuals per
   `report-design.json` (exact positions/sizes/fields/formatting, slicers, bookmarks,
   drillthrough, tooltips, what-if parameters).
5. **File → Save As → .pbix** if you need the binary file, or publish the PBIP via Git/Fabric.

DAX is in `dax/measures.dax`; Power Query M in `power-query/queries.pq` for review/reuse.
All data is synthetic and seeded — regenerate with `python scripts/build_portfolio.py`.
