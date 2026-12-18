---
id: coding.applications.data-ai.analysis-scripts
title: "Blueprint Analysis Scripts"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Data-and-AI/Pandas-Polars.md
  - Coding/Tech-Stack/Database/Relational-SQL/options-catalog.md
  - Coding/Tech-Stack/Quality/Test-Frameworks/options-catalog.md
---

# Blueprint Analysis Scripts

## Kapan Pakai

- Analisis data sekali jalan atau berkala: ringkasan, laporan, pembersihan data.
- Hasil perlu bisa diulang oleh orang lain lewat satu perintah.

Jangan pakai bila: Analisis butuh interaksi visual berulang (pakai notebook) atau pipeline produksi besar (pakai orkestrator).

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Bahasa | Python (pandas/Polars) atau R |
| Query | SQL atau DuckDB untuk file lokal |
| Visual | matplotlib, seaborn, atau Plotly |
| Lingkungan | venv/uv/poetry dengan lockfile |

## Struktur Folder

```text
analysis/
  data/raw/        # tidak diubah, tidak di-commit
  data/processed/
  src/load.py  clean.py  report.py
  outputs/         # tabel, grafik
  tests/  Makefile
```

## Langkah Build

1. Tulis pertanyaan analisis dan definisi metrik.
2. Muat data mentah dan catat sumber serta tanggal ambil.
3. Bersihkan data dalam fungsi murni (tipe, null, duplikat).
4. Hitung metrik dan buat grafik lewat skrip, bukan edit manual.
5. Bungkus dengan satu perintah (make report) dan beri seed tetap.

## Checklist Rilis

- [ ] Skrip berjalan dari nol di mesin bersih.
- [ ] Tes kecil untuk fungsi pembersihan.
- [ ] Asumsi dan keterbatasan data ditulis.

## Keamanan (Security)

- Data pribadi di-mask atau dianonimkan.
- Jangan commit data mentah atau kredensial sumber data.
