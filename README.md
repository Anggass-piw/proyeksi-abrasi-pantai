# proyeksi-abrasi-pantai

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Bencana%20%26%20Kebencanaan-F97316?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Proyeksi abrasi pantai 2050 dari data transect garis pantai: laju LRR dengan selang kepercayaan, klasifikasi risiko, dan grafik transect terancam.

![Preview proyeksi-abrasi-pantai](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
