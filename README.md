# proyeksi-abrasi-pantai

Proyeksi abrasi pantai 2050 dari data transect garis pantai: laju LRR dengan selang kepercayaan, klasifikasi risiko, dan grafik transect terancam.

## Struktur Proyek

```
proyeksi-abrasi-pantai/
├── .gitignore
├── requirements.txt
├── data/
│   ├── shoreline_transects.csv
├── outputs/
├── src/
│   ├── coastline_plot.py
│   ├── lrr_rate.py
│   ├── projection_2050.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/lrr_rate.py
python src/projection_2050.py
python src/coastline_plot.py
```

Tabel dan grafik tersimpan di `outputs/`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
