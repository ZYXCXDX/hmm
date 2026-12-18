---
id: coding.applications.data-ai.notebooks
title: "Blueprint Notebooks"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Data-and-AI/Pandas-Polars.md
  - Coding/Frameworks/Data-and-AI/PyTorch.md
  - Coding/Tech-Stack/Security/Dependency-Audit/options-catalog.md
---

# Blueprint Notebooks

## Kapan Pakai

- Eksplorasi data, prototipe cepat, dan materi ajar atau laporan interaktif.
- Butuh gabungan kode, grafik, dan narasi.

Jangan pakai bila: Kode akan dipakai di produksi tanpa dipindahkan ke modul, atau butuh review diff yang rapi.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Lingkungan | JupyterLab, VS Code Notebooks, atau Colab |
| Bahasa | Python (kernel lain bila perlu) |
| Kebersihan | nbstripout, jupytext, ruff/nbqa |
| Eksekusi | papermill atau nbconvert untuk otomatis |

## Struktur Folder

```text
notebooks/
  01-eksplorasi.ipynb
  02-fitur.ipynb
src/               # fungsi yang sudah stabil
data/              # tidak di-commit
requirements.lock
.pre-commit-config.yaml
```

## Langkah Build

1. Beri judul, tujuan, dan sumber data di sel pertama.
2. Urutkan sel agar bisa Restart and Run All tanpa error.
3. Pindahkan fungsi stabil ke src/ dan impor ke notebook.
4. Pasang nbstripout agar output tidak masuk git.
5. Kunci dependensi dan catat versi kernel.

## Checklist Rilis

- [ ] Restart and Run All berhasil.
- [ ] Tidak ada path absolut atau kredensial di sel.
- [ ] Output sensitif dibersihkan sebelum commit.

## Keamanan (Security)

- Jangan menyimpan token API di sel; baca dari environment.
- Bersihkan output yang berisi data pribadi sebelum membagikan.
