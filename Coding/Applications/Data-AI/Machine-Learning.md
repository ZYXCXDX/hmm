---
id: coding.applications.data-ai.machine-learning
title: "Blueprint Machine Learning"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Data-and-AI/Pandas-Polars.md
  - Coding/Frameworks/Data-and-AI/PyTorch.md
  - Coding/Frameworks/Data-and-AI/TensorFlow.md
---

# Blueprint Machine Learning

## Kapan Pakai

- Prediksi, klasifikasi, atau rekomendasi dari data historis.
- Aturan manual tidak cukup dan ada cukup data berlabel.

Jangan pakai bila: Masalah selesai dengan aturan sederhana atau SQL, atau data terlalu sedikit dan tidak bisa dievaluasi.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Klasik | scikit-learn, XGBoost/LightGBM |
| Deep learning | PyTorch atau TensorFlow/Keras |
| Eksperimen | MLflow atau Weights and Biases |
| Serving | FastAPI atau job batch |

## Struktur Folder

```text
ml/
  data/            # versi lewat DVC atau pointer
  src/features/  train/  evaluate/  serve/
  configs/         # hyperparameter YAML
  models/          # artefak, tidak di-commit
  tests/
```

## Langkah Build

1. Definisikan metrik sukses dan baseline sederhana.
2. Pisahkan train/validation/test tanpa data leakage.
3. Latih model dengan seed dan konfigurasi tercatat.
4. Evaluasi per segmen, bukan hanya metrik rata-rata.
5. Bungkus model untuk serving dan pasang monitoring drift.

## Checklist Rilis

- [ ] Hasil bisa direproduksi (versi data, kode, seed).
- [ ] Model card: tujuan, data, batasan.
- [ ] Fallback saat model gagal atau tidak yakin.

## Keamanan (Security)

- Data pribadi di-mask; periksa bias dan fairness.
- Muat artefak model hanya dari sumber tepercaya (hindari unpickle tak dikenal).
