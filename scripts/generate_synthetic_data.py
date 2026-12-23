#!/usr/bin/env python3
"""Regenerate only the synthetic CSV datasets (deterministic, seeded).

Usage: python3 scripts/generate_synthetic_data.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_portfolio import D, DASH, dim_date_rows, fact_rows, write_csv

if __name__ == "__main__":
    for spec in D:
        folder = DASH / spec[0]
        write_csv(folder / "data" / "fact_data.csv", fact_rows(spec))
        write_csv(folder / "data" / "dim_date.csv", dim_date_rows())
        print(f"data: {spec[0]}")
    print(f"Regenerated synthetic data for {len(D)} dashboards.")
