"""Perhitungan laju perubahan garis pantai dengan Linear Regression Rate (LRR)."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import linregress

ROOT = Path(__file__).resolve().parents[1]


def load_transects():
    return pd.read_csv(ROOT / "data/shoreline_transects.csv")


def lrr_table(df=None, ci_alpha=0.95):
    if df is None:
        df = load_transects()
    rows = []
    for tid, g in df.groupby("transect_id"):
        g = g.sort_values("year")
        fit = linregress(g["year"], g["distance_m"])
        n = len(g)
        tcrit = 1.96 if n > 10 else 2.3
        se = fit.stderr
        rows.append({"transect_id": tid, "lat": g["lat"].iloc[0], "lon": g["lon"].iloc[0],
                     "lrr_m_per_year": round(float(fit.slope), 3), "ci95_low": round(float(fit.slope - tcrit * se), 3),
                     "ci95_high": round(float(fit.slope + tcrit * se), 3), "r2": round(float(fit.rvalue ** 2), 3),
                     "first_year": int(g["year"].min()), "last_year": int(g["year"].max()),
                     "first_m": float(g["distance_m"].iloc[0]), "last_m": float(g["distance_m"].iloc[-1]),
                     "status": "erosi" if fit.slope < -0.5 else ("akresi" if fit.slope > 0.5 else "stabil")})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    t = lrr_table()
    print("jumlah transect:", len(t), "| erosi:", int((t["status"] == "erosi").sum()),
          "| akresi:", int((t["status"] == "akresi").sum()), "| stabil:", int((t["status"] == "stabil").sum()))
    print(t.sort_values("lrr_m_per_year").head(5)[["transect_id", "lrr_m_per_year", "status", "r2"]].to_string(index=False))
