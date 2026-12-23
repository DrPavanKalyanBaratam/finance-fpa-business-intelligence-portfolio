# Design system — FP&A Executive Dark

| Token | Value | Use |
|---|---|---|
| Navy | `#0B1F3A` | Headers, titles, KPI values |
| Teal | `#0FB5A8` | Primary series, positive emphasis |
| Amber | `#F5B544` | Warning / forecast |
| Coral | `#FF6B6B` | Adverse variance / alerts |
| Slate | `#5B6B82` | Labels, axis text |
| Palette | #0FB5A8, #2E7CF6, #F5B544, #FF6B6B, #8B5CF6, #22C55E | Categorical series (max 6) |

- Font: Segoe UI / Segoe UI Semibold; page 1280×720 (16:9).
- KPI cards: white, 10px radius, soft shadow, 6px accent bar, RAG delta.
- Every page: title (dynamic DAX), period label, slicer rail, insight box.
- Accessibility: colour + label for RAG (never colour alone), alt text on visuals.
- Theme file: `assets/theme.json` (copied into each dashboard's `theme/`).
