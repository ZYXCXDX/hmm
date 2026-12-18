---
id: coding.applications.data-ai
title: "Aplikasi Data dan AI"
type: blueprint
domain: Coding
---

# Aplikasi Data dan AI

## Kapan Pakai

- Analisis data, pipeline, model prediksi, atau fitur LLM/RAG.
- Butuh evaluasi kualitas output secara terukur.

Jangan pakai bila: Aturan sederhana (if/SQL) sudah menyelesaikan masalah.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Data | pandas atau Polars, SQL |
| ML | scikit-learn, PyTorch, atau TensorFlow |
| LLM | SDK provider; LangChain bila alur kompleks |
| Serving | FastAPI, batch job |

## Struktur Folder

```text
project/
  data/        # tidak di-commit; simpan sumbernya
  notebooks/   # eksplorasi
  src/
    ingest/  features/  model/  serve/
  evals/       # dataset uji dan metrik
  tests/
```

## Langkah Build

1. Definisikan metrik sukses dan baseline sederhana.
2. Cek izin dan kualitas data.
3. Pisahkan train/validation/test tanpa leakage.
4. Pindahkan kode notebook ke modul.
5. Buat eval otomatis, lalu serving dan monitoring.

## Checklist Rilis

- [ ] Hasil bisa direproduksi (versi data, kode, seed/prompt).
- [ ] Data pribadi di-mask.
- [ ] Batas biaya dan rate limit API model.
- [ ] Fallback bila model gagal; input tak tepercaya dibatasi aksesnya.

## Daftar Blueprint

- [Analysis-Scripts](Analysis-Scripts.md): Analisis data berbasis skrip
- [Machine-Learning](Machine-Learning.md): Pelatihan dan serving model
- [Notebooks](Notebooks.md): Eksplorasi interaktif
