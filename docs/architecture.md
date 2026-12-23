# Architecture

```text
Synthetic CSVs (seeded, per-dashboard schema)
  -> Power Query M (tailored: unpivot/append/mapping/allocations/snapshots)
  -> Star schema (DimDate + Dim* + Fact*) in TMDL semantic model
  -> Tailored DAX (time intelligence, bridges, MAPE/bias, PVM, OEE, DIO/CCC, ABC, RAG)
  -> PBIR report pages (4-5 per dashboard) + report-design.json visual spec
  -> Theme JSON per dashboard + preview.svg mock-up from the same data
```
Regenerate everything deterministically: `python scripts/build_portfolio.py`.
