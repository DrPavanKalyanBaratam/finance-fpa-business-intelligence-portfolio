#!/usr/bin/env python3
"""Build the Finance FP&A Business Intelligence Portfolio (20 Power BI dashboards).

Generates, deterministically (seeded):
- synthetic CSV datasets per dashboard
- DAX measure libraries and Power Query (M) scripts
- a shared Power BI theme
- SVG dashboard preview mock-ups (labelled previews, not screenshots)
- per-dashboard README documentation
- root portfolio README, docs, and one flagship PBIP template

Usage:  python3 scripts/build_portfolio.py
No third-party dependencies. All data is synthetic and for showcase only.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import random
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DASH = ROOT / "dashboards"
ASSETS = ROOT / "assets"
DOCS = ROOT / "docs"

NAVY, TEAL, AMBER, CORAL, SLATE = "#0B1F3A", "#0FB5A8", "#F5B544", "#FF6B6B", "#5B6B82"
PALETTE = [TEAL, "#2E7CF6", AMBER, CORAL, "#8B5CF6", "#22C55E"]

# ---------------------------------------------------------------- dashboards
# slug, title, category, business question, dimension label, dimension values,
# measure columns (name, base, volatility), KPIs, pages
D = [
 ("01-executive-financial-performance","Executive Financial Performance","A. FP&A and Corporate Finance",
  "How is the enterprise performing versus plan, prior year and forecast — and where must leadership act?",
  "Business Unit",["Consumer Health","Pharma","Nutrition","Diagnostics","Corporate"],
  [("Revenue",420,0.08),("Gross Profit",168,0.09),("EBITDA",96,0.12),("Operating Cash Flow",74,0.16)],
  ["Revenue","EBITDA","EBITDA Margin %","Free Cash Flow","ROCE %"]),
 ("02-budget-vs-actual","Budget vs Actual Analysis","A. FP&A and Corporate Finance",
  "Which P&L lines and cost centres drive budget variance, and is it price, volume, mix or timing?",
  "P&L Line",["Revenue","COGS","Gross Profit","SG&A","R&D","EBITDA"],
  [("Actual",300,0.10),("Budget",295,0.03),("Forecast",298,0.05)],
  ["Variance $","Variance %","Favourable / (Adverse)","YTD Variance","Variance Bridge"]),
 ("03-rolling-forecast-accuracy","Rolling Forecast & Forecast Accuracy","A. FP&A and Corporate Finance",
  "How accurate is each forecast vintage, and is bias creeping into the rolling outlook?",
  "Forecast Vintage",["Jan Outlook","Mar Outlook","Jun Outlook","Sep Outlook","Nov Outlook"],
  [("Forecast Revenue",410,0.06),("Actual Revenue",405,0.08),("Forecast EBITDA",92,0.10)],
  ["MAPE %","Forecast Bias %","Accuracy Score","Vintage Drift","Outlook vs Budget"]),
 ("04-long-range-strategic-planning","Long-Range Strategic Financial Planning","A. FP&A and Corporate Finance",
  "What do 5-year scenarios imply for growth, margin, capex and shareholder returns?",
  "Scenario",["Base Case","Growth Case","Downside","Transformation","M&A Case"],
  [("Revenue",5200,0.07),("EBITDA",1250,0.09),("Capex",310,0.12),("Free Cash Flow",880,0.11)],
  ["Revenue CAGR %","EBITDA Margin %","Cumulative FCF","Net Debt / EBITDA","Scenario Spread"]),
 ("05-opex-cost-centre-controlling","OPEX and Cost Centre Controlling","A. FP&A and Corporate Finance",
  "Where is controllable spend leaking versus budget, headcount and activity drivers?",
  "Cost Centre",["Finance","HR","IT","Supply Chain","Commercial","R&D Operations"],
  [("OPEX Actual",46,0.11),("OPEX Budget",44,0.03),("Headcount Cost",28,0.06)],
  ["OPEX Variance %","Cost per FTE","Discretionary Spend %","Run-Rate","Savings Delivered"]),
 ("06-pl-deep-dive","Profit & Loss Deep-Dive Analytics","A. FP&A and Corporate Finance",
  "What explains margin movement from revenue to net income, line by line?",
  "P&L Line",["Revenue","COGS","Gross Profit","SG&A","R&D","D&A","EBIT","Net Income"],
  [("Actual",380,0.09),("Prior Year",352,0.08),("Budget",375,0.03)],
  ["Gross Margin %","EBIT Margin %","Net Margin %","Margin Bridge","Cost Ratio %"]),
 ("07-cost-of-goods-manufactured","Cost of Goods Manufactured (COGM)","B. Manufacturing and Operations",
  "What does it truly cost to manufacture each product family, and which cost element moved?",
  "Plant",["Hyderabad Plant","Pune Plant","Goa Plant","Baddi Plant"],
  [("Material Cost",120,0.09),("Labour Cost",34,0.06),("Overhead Cost",48,0.08),("Units Produced",920,0.10)],
  ["COGM per Unit","Material % of COGM","Conversion Cost","Yield %","Cost Variance"]),
 ("08-manufacturing-variance","Manufacturing Variance Analysis","B. Manufacturing and Operations",
  "Are variances driven by price, usage, efficiency, yield or overhead absorption?",
  "Variance Type",["Material Price","Material Usage","Labour Efficiency","Yield Loss","Overhead Absorption"],
  [("Variance Amount",6.5,0.45),("Standard Cost",210,0.05),("Actual Cost",214,0.07)],
  ["Total Variance","Variance % of Standard","Adverse Variances","Top 5 Drivers","Variance Trend"]),
 ("09-plant-productivity-efficiency","Plant Productivity & Operational Efficiency","B. Manufacturing and Operations",
  "Which lines and shifts convert capacity into saleable output most efficiently?",
  "Production Line",["Line A","Line B","Line C","Packaging","Utilities"],
  [("Output Units",1450,0.12),("Planned Units",1550,0.04),("Downtime Hours",38,0.25),("Energy kWh",8200,0.10)],
  ["OEE %","Throughput","Downtime Hours","Energy per Unit","First Pass Yield %"]),
 ("10-procurement-supplier-analytics","Procurement & Supplier Analytics","B. Manufacturing and Operations",
  "Where are savings, price inflation, concentration risk and supplier performance heading?",
  "Category",["Raw Materials","Packaging","Logistics","IT Services","MRO","Professional Services"],
  [("Spend",88,0.12),("Savings",3.4,0.30),("Purchase Orders",640,0.15)],
  ["Spend Under Management %","Savings %","Price Inflation %","Supplier OTIF %","Tail Spend %"]),
 ("11-inventory-working-capital","Inventory and Working Capital","B. Manufacturing and Operations",
  "How much cash is trapped in inventory, receivables and payables — and what releases it?",
  "Inventory Class",["Raw Material","Work in Progress","Finished Goods","Spare Parts"],
  [("Inventory Value",260,0.09),("Receivables",310,0.10),("Payables",225,0.08),("COGS",340,0.07)],
  ["Days Inventory Outstanding","Cash Conversion Cycle","Obsolete %","Working Capital % Sales","Forecast Accuracy"]),
 ("12-revenue-growth-sales-performance","Revenue Growth & Sales Performance","C. Commercial Analytics",
  "Is growth coming from volume, price, new customers or churn — and who is winning?",
  "Sales Region",["North","South","East","West","Central","Exports"],
  [("Revenue",390,0.11),("Units Sold",1250,0.10),("New Customers",84,0.25)],
  ["Revenue Growth %","Volume Growth %","Price Realisation","Win Rate %","Churn %"]),
 ("13-price-volume-mix","Price-Volume-Mix Analysis","C. Commercial Analytics",
  "How much of revenue and margin change is price, volume, mix, FX or new/discontinued products?",
  "Product Family",["Core Brands","Premium","Value","New Launches","Discontinued"],
  [("Revenue",360,0.10),("Units",1100,0.09),("Average Price",327,0.05)],
  ["Price Effect","Volume Effect","Mix Effect","FX Effect","Margin Impact"]),
 ("14-customer-product-profitability","Customer and Product Profitability","C. Commercial Analytics",
  "Which customers and SKUs actually make money after cost-to-serve?",
  "Customer Segment",["Key Accounts","Distributors","Modern Trade","E-Commerce","Institutional"],
  [("Revenue",330,0.11),("Gross Profit",132,0.12),("Cost to Serve",38,0.14)],
  ["Net Profitability %","Top 20% Contribution","Loss-Making SKUs","Cost-to-Serve %","Profit Pool Share"]),
 ("15-regional-country-performance","Regional and Country Performance","C. Commercial Analytics",
  "Which geographies grow profitably, and where do FX and inflation distort performance?",
  "Country",["India","UAE","Saudi Arabia","Singapore","Australia","United Kingdom"],
  [("Revenue (USD m)",96,0.13),("EBITDA (USD m)",21,0.15),("FX Impact",1.8,0.50)],
  ["Constant Currency Growth %","EBITDA Margin %","FX Impact","Market Share %","Country Ranking"]),
 ("16-commercial-forecasting","Commercial Forecasting","C. Commercial Analytics",
  "What will demand, revenue and margin look like next quarter — with what confidence?",
  "Channel",["General Trade","Modern Trade","E-Commerce","Pharmacy","Institutional"],
  [("Forecast Revenue",405,0.07),("Actual Revenue",398,0.09),("Pipeline Value",150,0.18)],
  ["Forecast Accuracy %","Pipeline Coverage","Demand Signal","Confidence Interval","Risk / Opportunity"]),
 ("17-workforce-headcount-planning","Workforce and Headcount Planning","D. Enterprise Analytics",
  "Do we have the right people, in the right places, at the right cost — now and next year?",
  "Function",["Finance","Commercial","Manufacturing","R&D","Digital & IT","HR"],
  [("Headcount",1240,0.04),("Payroll Cost",38,0.06),("Open Roles",46,0.30),("Attrition",18,0.35)],
  ["Headcount vs Plan","Cost per FTE","Attrition %","Vacancy Rate %","Span of Control"]),
 ("18-cash-flow-liquidity","Cash Flow and Liquidity Analytics","D. Enterprise Analytics",
  "Where does cash come from, where does it go, and how strong is liquidity headroom?",
  "Cash Flow Category",["Operating","Investing","Financing","Working Capital","Capex"],
  [("Cash Inflow",210,0.14),("Cash Outflow",186,0.13),("Closing Cash",340,0.08)],
  ["Free Cash Flow","Cash Conversion %","Liquidity Headroom","Net Debt","13-Week Forecast"]),
 ("19-enterprise-kpi-scorecard","Enterprise KPI and Performance Scorecard","D. Enterprise Analytics",
  "Are we on track against strategy across finance, customer, operations and people?",
  "KPI Pillar",["Financial","Customer","Operations","People","Sustainability"],
  [("KPI Score",82,0.06),("Target Score",90,0.01),("Prior Score",79,0.05)],
  ["Overall Score","KPIs On Track %","Red KPIs","Trend Arrow","Pillar Ranking"]),
 ("20-strategy-execution-management-reporting","Strategy Execution and Management Reporting","D. Enterprise Analytics",
  "Are strategic initiatives delivering milestones, benefits and value on time?",
  "Strategic Initiative",["Digital Finance","Cost Transformation","Growth Platforms","Supply Resilience","ESG Programme"],
  [("Benefits Realised",14,0.22),("Benefits Target",18,0.05),("Milestones Complete",26,0.20),("Investment",9,0.15)],
  ["Benefits vs Target %","Milestone Completion %","ROI","At-Risk Initiatives","Value Leakage"]),
]

MONTHS = [(2024 + (i // 12), i % 12 + 1) for i in range(36)]  # Jan-2024..Dec-2026

def seeded(slug: str) -> random.Random:
    return random.Random(int(hashlib.sha256(slug.encode()).hexdigest()[:12], 16))

def fact_rows(spec):
    slug, title, cat, q, dim_label, dims, measures, kpis = spec
    rng = seeded(slug)
    dim_factor = {d: rng.uniform(0.55, 1.45) for d in dims}
    rows = []
    for mi, (y, m) in enumerate(MONTHS):
        trend = 1 + mi * 0.006
        season = 1 + 0.08 * math.sin((m - 1) / 12 * 2 * math.pi)
        for d in dims:
            row = {"Date": f"{y}-{m:02d}-01", "Year": y, "Month": m,
                   "Month Name": date(y, m, 1).strftime("%b %Y"),
                   "Quarter": f"Q{(m - 1) // 3 + 1}", dim_label: d,
                   "Scenario": "Actual"}
            for name, base, vol in measures:
                val = base * dim_factor[d] * trend * season * rng.gauss(1, vol)
                row[name] = round(max(val, base * 0.05), 2)
            rows.append(row)
    return rows

def write_csv(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

THEME = {
    "name": "FP&A Executive Dark",
    "dataColors": PALETTE + [NAVY, SLATE],
    "background": "#FFFFFF", "foreground": NAVY, "tableAccent": TEAL,
    "textClasses": {
        "title": {"fontFace": "Segoe UI Semibold", "fontSize": 16, "color": NAVY},
        "header": {"fontFace": "Segoe UI Semibold", "fontSize": 11, "color": "#FFFFFF"},
        "label": {"fontFace": "Segoe UI", "fontSize": 10, "color": SLATE},
        "callout": {"fontFace": "Segoe UI Semibold", "fontSize": 28, "color": NAVY},
    },
    "visualStyles": {
        "*": {"*": {
            "background": [{"show": True, "color": {"solid": {"color": "#FFFFFF"}}, "transparency": 0}],
            "border": [{"show": True, "color": {"solid": {"color": "#E3E9F2"}}, "radius": 10}],
            "dropShadow": [{"show": True, "color": {"solid": {"color": "#0B1F3A"}}, "transparency": 88}],
            "title": [{"show": True, "fontColor": {"solid": {"color": NAVY}}, "fontSize": 12,
                       "fontFamily": "Segoe UI Semibold"}],
        }},
        "card": {"*": {"labels": [{"color": {"solid": {"color": NAVY}}, "fontSize": 26,
                                    "fontFamily": "Segoe UI Semibold"}],
                        "categoryLabels": [{"color": {"solid": {"color": SLATE}}, "fontSize": 10}]}},
        "slicer": {"*": {"header": [{"fontColor": {"solid": {"color": NAVY}}, "fontSize": 11}],
                          "items": [{"fontColor": {"solid": {"color": SLATE}}, "fontSize": 10}]}},
    },
}

def dax_file(spec) -> str:
    slug, title, cat, q, dim_label, dims, measures, kpis = spec
    primary = measures[0][0]
    lines = [f"// {title} — DAX measure library",
             "// Paste into Power BI Desktop (Modeling > New measure) or TMDL. Table: FactData, Date: DimDate.",
             ""]
    for name, base, vol in measures:
        lines += [f"{name} = SUM ( FactData[{name}] )", ""]
    lines += [
        f"{primary} PY = CALCULATE ( [{primary}], SAMEPERIODLASTYEAR ( DimDate[Date] ) )", "",
        f"{primary} YoY % = DIVIDE ( [{primary}] - [{primary} PY], [{primary} PY] )", "",
        f"{primary} YTD = TOTALYTD ( [{primary}], DimDate[Date] )", "",
        f"{primary} Rolling 12M =",
        f"    CALCULATE ( [{primary}], DATESINPERIOD ( DimDate[Date], MAX ( DimDate[Date] ), -12, MONTH ) )", "",
        f"{primary} Share % = DIVIDE ( [{primary}], CALCULATE ( [{primary}], ALLSELECTED ( FactData[{dim_label}] ) ) )", "",
        "Selected Period Label =",
        '    FORMAT ( MIN ( DimDate[Date] ), "mmm yyyy" ) & " – " & FORMAT ( MAX ( DimDate[Date] ), "mmm yyyy" )', "",
        "Dynamic Title =",
        f'    "{title} | " & [Selected Period Label]', "",
        "RAG Status =",
        f"    IF ( [{primary} YoY %] >= 0.05, \"🟢 On Track\", IF ( [{primary} YoY %] >= 0, \"🟠 Watch\", \"🔴 Action\" ) )", "",
        "// KPI measures showcased on the scorecard page:",
    ]
    for k in kpis:
        lines.append(f"//   • {k}")
    return "\n".join(lines) + "\n"

def pq_file(spec) -> str:
    slug, title, cat, q, dim_label, dims, measures, kpis = spec
    cols = ", ".join(f'"{m[0]}"' for m in measures)
    return f'''// {title} — Power Query (M)
// In Power BI Desktop: Transform data > New Source > Blank Query > Advanced Editor, paste, set pFolder.
let
    pFolder = "C:\\\\PowerBI\\\\{slug}\\\\data",   // <-- point to this dashboard's data folder
    Source = Csv.Document(
        File.Contents(pFolder & "\\\\fact_data.csv"),
        [Delimiter = ",", Columns = 7 + {len(measures)}, Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {{
        {{"Date", type date}}, {{"Year", Int64.Type}}, {{"Month", Int64.Type}},
        {{"Month Name", type text}}, {{"Quarter", type text}},
        {{"{dim_label}", type text}}, {{"Scenario", type text}}
    }}),
    Measures = Table.TransformColumnTypes(Typed,
        List.Transform({{{cols}}}, each {{_, type number}})),
    Cleaned = Table.SelectRows(Measures, each [Date] <> null),
    Sorted = Table.Sort(Cleaned, {{{{"Date", Order.Ascending}}, {{"{dim_label}", Order.Ascending}}}})
in
    Sorted
'''

def svg_preview(spec, rows) -> str:
    slug, title, cat, q, dim_label, dims, measures, kpis = spec
    primary = measures[0][0]
    by_month, by_dim = {}, {}
    for r in rows:
        by_month[r["Date"]] = by_month.get(r["Date"], 0) + r[primary]
        by_dim[r[dim_label]] = by_dim.get(r[dim_label], 0) + r[primary]
    months = sorted(by_month)[-12:]
    vals = [by_month[m] for m in months]
    vmax = max(vals) or 1
    pts = " ".join(f"{70 + i * 62:.0f},{330 - v / vmax * 150:.0f}" for i, v in enumerate(vals))
    area = f"70,340 {pts} {70 + 11 * 62},340"
    e = lambda t: str(t).replace("&", "&amp;").replace("<", "&lt;")
    dim_items = sorted(by_dim.items(), key=lambda x: -x[1])[:5]
    dmax = dim_items[0][1] or 1
    total = sum(by_month.values())
    bars = ""
    for i, (d, v) in enumerate(dim_items):
        w = v / dmax * 300
        bars += (f'<text x="880" y="{218 + i * 42}" class="lbl">{e(d[:26])}</text>'
                 f'<rect x="880" y="{226 + i * 42}" width="{w:.0f}" height="16" rx="8" fill="{PALETTE[i % len(PALETTE)]}"/>'
                 f'<text x="{890 + w:.0f}" y="{239 + i * 42}" class="val">{v:,.0f}</text>')
    cards = ""
    for i, k in enumerate(kpis[:4]):
        x = 40 + i * 300
        val = total / (i + 2) if i else total
        cards += (f'<rect x="{x}" y="96" width="272" height="84" rx="14" fill="#FFFFFF"/>'
                  f'<rect x="{x}" y="96" width="272" height="6" rx="3" fill="{PALETTE[i]}"/>'
                  f'<text x="{x + 20}" y="128" class="kpilbl">{e(k.upper()[:30])}</text>'
                  f'<text x="{x + 20}" y="162" class="kpival">{val:,.0f}</text>')
    esc = e(title)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="#123B6D"/></linearGradient></defs>
<style>.t{{font:700 34px 'Segoe UI',Arial;fill:#fff}}.s{{font:400 16px 'Segoe UI',Arial;fill:#B9C8DE}}
.kpilbl{{font:600 12px 'Segoe UI',Arial;fill:{SLATE}}}.kpival{{font:700 30px 'Segoe UI',Arial;fill:{NAVY}}}
.lbl{{font:400 13px 'Segoe UI',Arial;fill:{SLATE}}}.val{{font:600 13px 'Segoe UI',Arial;fill:{NAVY}}}
.h{{font:600 16px 'Segoe UI',Arial;fill:{NAVY}}}</style>
<rect width="1280" height="720" fill="url(#bg)"/>
<text x="40" y="52" class="t">{esc}</text>
<text x="40" y="78" class="s">{e(cat)}  •  Synthetic showcase data  •  Preview mock-up (not a Power BI screenshot)</text>
{cards}
<rect x="40" y="204" width="800" height="300" rx="14" fill="#FFFFFF"/>
<text x="64" y="236" class="h">{e(primary)} — last 12 months</text>
<polygon points="{area}" fill="{TEAL}" opacity="0.18"/>
<polyline points="{pts}" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linejoin="round"/>
<rect x="864" y="204" width="376" height="300" rx="14" fill="#FFFFFF"/>
<text x="880" y="196" class="h"></text>{bars}
<rect x="40" y="528" width="1200" height="140" rx="14" fill="#FFFFFF"/>
<text x="64" y="562" class="h">Insights &amp; actions</text>
<text x="64" y="592" class="lbl">• Dynamic slicers: Year · Quarter · {e(dim_label)} · Scenario — every visual cross-filters.</text>
<text x="64" y="618" class="lbl">• DAX: YoY, YTD, rolling 12M, share %, RAG status and dynamic titles.</text>
<text x="64" y="644" class="lbl">• Drill-through to detail page with full transaction-level table and conditional formatting.</text>
<text x="40" y="700" class="s">Dr Pavan Kalyan Baratam — Finance FP&amp;A Business Intelligence Portfolio</text>
</svg>
'''

PAGES = ["Executive Overview", "Trend & Variance", "Deep-Dive / Drivers", "Detail & Drill-Through"]

def dashboard_readme(spec, rows) -> str:
    slug, title, cat, q, dim_label, dims, measures, kpis = spec
    measure_cols = ", ".join(m[0] for m in measures)
    return f"""# {title}

![Preview mock-up](preview.svg)

> Preview above is a generated mock-up from the synthetic data — not a Power BI screenshot.

**Category:** {cat} · **Author:** Dr Pavan Kalyan Baratam · **Data:** synthetic, seeded, Jan 2024–Dec 2026 ({len(rows):,} rows)

## Business question
{q}

## KPIs
{chr(10).join(f"- **{k}**" for k in kpis)}

## Report pages & visuals
| Page | Visuals |
|---|---|
| {PAGES[0]} | KPI cards with RAG, {measures[0][0]} trend (area), {dim_label} ranking (bar), insight text box |
| {PAGES[1]} | YoY / budget variance waterfall, rolling-12M line, small multiples by {dim_label} |
| {PAGES[2]} | Driver decomposition tree, scatter (growth vs margin), heatmap {dim_label} × Quarter |
| {PAGES[3]} | Drill-through detail table, conditional formatting, export-ready matrix |

## Slicers (dynamic)
Year · Quarter · {dim_label} · Scenario — sync slicers across pages; use bookmarks for
"Executive", "Variance" and "Detail" views and field parameters to switch measures.

## Data model
- `data/fact_data.csv` — grain: Month × {dim_label}; measures: {measure_cols}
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
- Trend inflection points and seasonality in {measures[0][0]} over 36 months.
- Concentration: top {dim_label} share and long-tail contribution.
- Variance drivers ranked by absolute impact, with RAG escalation for adverse moves.

## Regenerate data
```bash
python3 ../../scripts/generate_synthetic_data.py
```
"""

def dim_date_rows():
    rows = []
    for y, m in MONTHS:
        d = date(y, m, 1)
        rows.append({"Date": d.isoformat(), "Year": y, "Quarter": f"Q{(m-1)//3+1}",
                     "Month": m, "Month Name": d.strftime("%b %Y"),
                     "YearMonth": f"{y}-{m:02d}"})
    return rows

def flagship_pbip(folder: Path):
    """Minimal PBIP template (text format) for dashboard 01.

    Structure follows Microsoft's documented PBIP layout: a .pbip pointer,
    <Name>.Report/definition.pbir (PBIR) and <Name>.SemanticModel with
    definition.pbism + TMDL definition. Visuals are intentionally minimal;
    open in Power BI Desktop, refresh against ../data, design pages, then
    Save As .pbix. Desktop may upgrade/normalise files on first save.
    """
    name = "ExecutiveFinancialPerformance"
    rep = folder / f"{name}.Report"
    sem = folder / f"{name}.SemanticModel"
    (rep / "definition" / "pages" / "overview").mkdir(parents=True, exist_ok=True)
    (sem / "definition" / "tables").mkdir(parents=True, exist_ok=True)
    (folder / f"{name}.pbip").write_text(json.dumps({
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
        "version": "1.0",
        "artifacts": [{"report": {"path": f"{name}.Report"}}],
        "settings": {"enableAutoRecovery": True}}, indent=2), encoding="utf-8")
    (rep / "definition.pbir").write_text(json.dumps({
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
        "version": "4.0",
        "datasetReference": {"byPath": {"path": f"../{name}.SemanticModel"}}}, indent=2), encoding="utf-8")
    (rep / "definition" / "report.json").write_text(json.dumps({
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/2.0.0/schema.json",
        "themeCollection": {"baseTheme": {"name": "CY24SU10", "reportVersionAtImport": "5.55",
                                          "type": "SharedResources"}},
        "objects": {"section": [{"properties": {"verticalAlignment": {"expr": {"Literal": {"Value": "'Top'"}}}}}]},
        "resourcePackages": []}, indent=2), encoding="utf-8")
    (rep / "definition" / "pages" / "pages.json").write_text(json.dumps({
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
        "pageOrder": ["overview"], "activePageName": "overview"}, indent=2), encoding="utf-8")
    (rep / "definition" / "pages" / "overview" / "page.json").write_text(json.dumps({
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json",
        "name": "overview", "displayName": "Executive Overview",
        "displayOption": "FitToPage", "height": 720, "width": 1280}, indent=2), encoding="utf-8")
    (sem / "definition.pbism").write_text(json.dumps({
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
        "version": "4.2", "settings": {}}, indent=2), encoding="utf-8")
    (sem / "definition" / "database.tmdl").write_text(
        "database\n\tcompatibilityLevel: 1606\n", encoding="utf-8")
    (sem / "definition" / "model.tmdl").write_text(
        "model Model\n\tculture: en-US\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n"
        "\tsourceQueryCulture: en-US\n\n\tannotation __PBI_TimeIntelligenceEnabled = 1\n\n"
        "ref table DimDate\nref table FactData\n", encoding="utf-8")
    (sem / "definition" / "relationships.tmdl").write_text(
        "relationship FactData_Date\n\tfromColumn: FactData.Date\n\ttoColumn: DimDate.Date\n",
        encoding="utf-8")
    (sem / "definition" / "tables" / "DimDate.tmdl").write_text(
        "table DimDate\n\n\tcolumn Date\n\t\tdataType: dateTime\n\t\tformatString: yyyy-mm-dd\n"
        "\t\tsummarizeBy: none\n\t\tsourceColumn: Date\n\n\tcolumn Year\n\t\tdataType: int64\n"
        "\t\tsummarizeBy: none\n\t\tsourceColumn: Year\n\n\tpartition DimDate = m\n\t\tmode: import\n"
        "\t\tsource =\n\t\t\tlet Source = Csv.Document(File.Contents(\"..\\\\..\\\\data\\\\dim_date.csv\"),"
        "[Delimiter=\",\", Encoding=65001]) in Table.PromoteHeaders(Source)\n", encoding="utf-8")
    (sem / "definition" / "tables" / "FactData.tmdl").write_text(
        "table FactData\n\n\tcolumn Date\n\t\tdataType: dateTime\n\t\tformatString: yyyy-mm-dd\n"
        "\t\tsummarizeBy: none\n\t\tsourceColumn: Date\n\n"
        "\tmeasure Revenue = SUM ( FactData[Revenue] )\n\t\tformatString: #,##0\n\n"
        "\tmeasure 'Revenue YoY %' = DIVIDE ( [Revenue] - CALCULATE ( [Revenue],"
        " SAMEPERIODLASTYEAR ( DimDate[Date] ) ), CALCULATE ( [Revenue],"
        " SAMEPERIODLASTYEAR ( DimDate[Date] ) ) )\n\t\tformatString: 0.0%\n\n"
        "\tpartition FactData = m\n\t\tmode: import\n\t\tsource =\n"
        "\t\t\tlet Source = Csv.Document(File.Contents(\"..\\\\..\\\\data\\\\fact_data.csv\"),"
        "[Delimiter=\",\", Encoding=65001]) in Table.PromoteHeaders(Source)\n", encoding="utf-8")
    (folder / "README.md").write_text(
        "# Flagship PBIP template\n\nOpen `ExecutiveFinancialPerformance.pbip` in Power BI Desktop "
        "(PBIP/PBIR/TMDL text project format). Refresh against `../data`, design the pages per the "
        "dashboard README, apply `../theme/theme.json`, then **File → Save As → .pbix** if a binary "
        "file is needed. Desktop may normalise/upgrade project files on first save. No binary .pbix "
        "is fabricated or committed.\n", encoding="utf-8")

def build():
    ASSETS.mkdir(parents=True, exist_ok=True); DOCS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "theme.json").write_text(json.dumps(THEME, indent=2), encoding="utf-8")
    previews = ASSETS / "previews"; previews.mkdir(exist_ok=True)
    for spec in D:
        slug = spec[0]; folder = DASH / slug
        rows = fact_rows(spec)
        write_csv(folder / "data" / "fact_data.csv", rows)
        write_csv(folder / "data" / "dim_date.csv", dim_date_rows())
        (folder / "dax").mkdir(parents=True, exist_ok=True)
        (folder / "dax" / "measures.dax").write_text(dax_file(spec), encoding="utf-8")
        (folder / "power-query").mkdir(parents=True, exist_ok=True)
        (folder / "power-query" / "queries.pq").write_text(pq_file(spec), encoding="utf-8")
        (folder / "theme").mkdir(parents=True, exist_ok=True)
        (folder / "theme" / "theme.json").write_text(json.dumps(THEME, indent=2), encoding="utf-8")
        svg = svg_preview(spec, rows)
        (folder / "preview.svg").write_text(svg, encoding="utf-8")
        (previews / f"{slug}.svg").write_text(svg, encoding="utf-8")
        (folder / "README.md").write_text(dashboard_readme(spec, rows), encoding="utf-8")
    flagship_pbip(DASH / D[0][0] / "powerbi")
    write_root_docs()
    print(f"Built {len(D)} dashboards under {DASH}")

def write_root_docs():
    rows_md = "\n".join(
        f"| {i+1} | [{s[1]}](dashboards/{s[0]}/README.md) | {s[2].split('. ',1)[1]} | "
        f"{', '.join(s[7][:3])} | [Preview](assets/previews/{s[0]}.svg) |"
        for i, s in enumerate(D))
    (ROOT / "README.md").write_text(f"""# Finance FP&A Business Intelligence Portfolio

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
{rows_md}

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
""", encoding="utf-8")
    (DOCS / "architecture.md").write_text("""# Architecture

- **Ingestion:** seeded synthetic CSVs generated by `scripts/build_portfolio.py`
  (deterministic per-dashboard seed from slug hash; trend + seasonality + noise).
- **Transformation:** Power Query (M) per dashboard — parameterised folder, typed
  columns, null-date filter, sort. Production equivalent: Fabric Dataflow / ADF.
- **Semantic model:** star schema, `DimDate` (marked date table) + `FactData`;
  measures-only exposure, hidden raw columns, display folders recommended.
- **DAX:** base, PY/YoY %, YTD, rolling 12M, share %, dynamic titles, RAG status;
  extend with field parameters and calculation groups (Time Intelligence, Currency).
- **Report:** 4 pages (Overview, Trend & Variance, Deep-Dive, Detail), synced
  slicers, bookmarks, drill-through, tooltips; shared theme JSON.
- **Delivery:** Power BI-ready packages + flagship PBIP (PBIR/TMDL text project).
  Binary `.pbix` is produced by Power BI Desktop (Save As), not fabricated.
- **Governance (production):** workspace roles, RLS by Business Unit/Region,
  deployment pipelines (Dev→Test→Prod), data lineage and refresh scheduling.
""", encoding="utf-8")
    dd = ["# Data dictionary", "", "All dashboards share the calendar and scenario columns; "
          "measures differ per dashboard. Grain: one row per Month × dashboard dimension.", "",
          "| Column | Type | Description |", "|---|---|---|",
          "| Date | date | Month start (join to DimDate) |",
          "| Year / Month / Month Name / Quarter | int/text | Calendar attributes |",
          "| Scenario | text | Actual (extend with Budget/Forecast rows in production) |", ""]
    for s in D:
        dd += [f"## {s[1]}", f"- Dimension: **{s[4]}** — {', '.join(s[5])}",
               f"- Measures: {', '.join(m[0] for m in s[6])}", ""]
    (DOCS / "data-dictionary.md").write_text("\n".join(dd), encoding="utf-8")
    (DOCS / "design-system.md").write_text(f"""# Design system — FP&A Executive Dark

| Token | Value | Use |
|---|---|---|
| Navy | `{NAVY}` | Headers, titles, KPI values |
| Teal | `{TEAL}` | Primary series, positive emphasis |
| Amber | `{AMBER}` | Warning / forecast |
| Coral | `{CORAL}` | Adverse variance / alerts |
| Slate | `{SLATE}` | Labels, axis text |
| Palette | {', '.join(PALETTE)} | Categorical series (max 6) |

- Font: Segoe UI / Segoe UI Semibold; page 1280×720 (16:9).
- KPI cards: white, 10px radius, soft shadow, 6px accent bar, RAG delta.
- Every page: title (dynamic DAX), period label, slicer rail, insight box.
- Accessibility: colour + label for RAG (never colour alone), alt text on visuals.
- Theme file: `assets/theme.json` (copied into each dashboard's `theme/`).
""", encoding="utf-8")
    (DOCS / "how-to-open-in-power-bi.md").write_text("""# How to open in Power BI Desktop (and get a .pbix)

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
""", encoding="utf-8")
    (ROOT / ".gitignore").write_text(
        "**/.pbi/localSettings.json\n**/.pbi/cache.abf\n*.pbix\n__pycache__/\n.DS_Store\n",
        encoding="utf-8")
    (ROOT / "LICENSE").write_text(
        "MIT License\n\nCopyright (c) 2026 Dr Pavan Kalyan Baratam\n\n"
        "Permission is hereby granted, free of charge, to any person obtaining a copy of this "
        "software and associated documentation files (the \"Software\"), to deal in the Software "
        "without restriction, including without limitation the rights to use, copy, modify, merge, "
        "publish, distribute, sublicense, and/or sell copies of the Software, subject to including "
        "this notice in all copies.\n\nTHE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND.\n",
        encoding="utf-8")

if __name__ == "__main__":
    build()
