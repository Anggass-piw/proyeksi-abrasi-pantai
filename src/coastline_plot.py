"""Plot garis pantai historis vs proyeksi 2050 untuk transect contoh terdampak."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from lrr_rate import load_transects
from projection_2050 import project_2050

ROOT = Path(__file__).resolve().parents[1]


def plot_coastline(out=ROOT / "outputs/abrasi_2050.png", n_sample=6):
    df = load_transects()
    t, _ = project_2050()
    worst = t.sort_values("projected_2050_m")["transect_id"].head(n_sample).tolist()
    fig, axes = plt.subplots(2, 3, figsize=(14, 7), sharex=True)
    for ax, tid in zip(axes.ravel(), worst):
        g = df[df["transect_id"] == tid].sort_values("year")
        row = t[t["transect_id"] == tid].iloc[0]
        yrs = np.arange(g["year"].min(), 2051)
        line = row["first_m"] + row["lrr_m_per_year"] * (yrs - row["first_year"])
        ax.scatter(g["year"], g["distance_m"], c="#1565c0", s=18, zorder=3, label="observasi")
        ax.plot(yrs, line, color="#ef6c00", lw=1.8, label="tren LRR + proyeksi")
        ax.axvline(2050, color="gray", ls="--", lw=1)
        ax.axhline(0, color="#c62828", ls=":", lw=1)
        ax.set_title(f"{tid} ({row['lrr_m_per_year']} m/thn, {row['risiko']})", fontsize=9)
        ax.grid(alpha=0.3)
        if tid == worst[0]:
            ax.legend(fontsize=7)
    for ax in axes[1]:
        ax.set_xlabel("Tahun")
    for ax in axes[:, 0]:
        ax.set_ylabel("Posisi garis pantai (m, + = darat)")
    fig.suptitle("Proyeksi Abrasi Pantai hingga 2050 (transect paling terancam)")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, t


if __name__ == "__main__":
    out, t = plot_coastline()
    print("transect risiko Sangat Tinggi:", int((t["risiko"] == "Sangat Tinggi").sum()))
    print("gambar:", out)
