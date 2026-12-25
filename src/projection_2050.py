"""Proyeksi posisi garis pantai tahun 2050 berdasarkan laju LRR."""
from pathlib import Path
import pandas as pd
from lrr_rate import lrr_table

ROOT = Path(__file__).resolve().parents[1]


def project_2050(target_year=2050, out=ROOT / "outputs/proyeksi_2050.csv"):
    t = lrr_table()
    t["projected_2050_m"] = (t["last_m"] + t["lrr_m_per_year"] * (target_year - t["last_year"])).round(2)
    t["perubahan_2050_m"] = (t["projected_2050_m"] - t["last_m"]).round(2)
    t["risiko"] = pd.cut(t["projected_2050_m"], bins=[-1e9, -50, -20, -5, 1e9],
                         labels=["Sangat Tinggi", "Tinggi", "Sedang", "Rendah"])
    t["risiko"] = t["risiko"].astype(str)
    out.parent.mkdir(exist_ok=True)
    t.to_csv(out, index=False)
    return t, out


if __name__ == "__main__":
    t, out = project_2050()
    print(t[["transect_id", "lrr_m_per_year", "projected_2050_m", "risiko"]].sort_values("projected_2050_m").head(8).to_string(index=False))
    print("tabel:", out)
