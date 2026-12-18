---
id: coding.tech-stack.quality.ci-test-orchestration.options
title: "CI-Test-Orchestration Options Catalog"
type: options-catalog
domain: Coding
layer: quality
selection_rules: Coding/Tech-Stack/Quality/SELECTION-RULES.md
version: 0.1.0
---

# CI-Test-Orchestration — Options Catalog

Menjalankan test di CI secara cepat dan andal.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Quality/SELECTION-RULES.md`, misalnya:

- Pipeline test lambat, flaky, atau butuh matrix/sharding

## Pilihan

### 1. CI matrix

- **Kapan pilih:** Uji beberapa versi runtime/OS
- **Kelebihan:** Bawaan GitHub Actions/GitLab
- **Kekurangan:** Jumlah job cepat membengkak
- **Use case:** Library multi-versi
- **Referensi:** <https://docs.github.com/actions>

### 2. Test sharding

- **Kapan pilih:** Suite besar
- **Kelebihan:** Waktu tunggu turun
- **Kekurangan:** Perlu gabung report
- **Use case:** E2E Playwright
- **Referensi:** <https://playwright.dev/docs/test-sharding>

### 3. Turborepo

- **Kapan pilih:** Monorepo JS/TS
- **Kelebihan:** Cache task, jalankan yang terdampak
- **Kekurangan:** Cache salah jika input tidak dideklarasikan
- **Use case:** Monorepo web
- **Referensi:** <https://turborepo.com>

### 4. Nx

- **Kapan pilih:** Monorepo besar dan multi-stack
- **Kelebihan:** Affected graph, distribusi task
- **Kekurangan:** Konsep lebih banyak
- **Use case:** Organisasi multi-tim
- **Referensi:** <https://nx.dev>

### 5. Bazel

- **Kapan pilih:** Monorepo sangat besar lintas bahasa
- **Kelebihan:** Build hermetic, remote cache
- **Kekurangan:** Adopsi mahal
- **Use case:** Skala perusahaan besar
- **Referensi:** <https://bazel.build>

### 6. Merge queue

- **Kapan pilih:** Banyak PR bersamaan
- **Kelebihan:** Menjaga main tetap hijau
- **Kekurangan:** Menambah antrean
- **Use case:** Repo aktif
- **Referensi:** <https://docs.github.com>

## Perbandingan

| Kriteria | CI matrix | Test sharding | Turborepo | Nx | Bazel | Merge queue |
|---|---|---|---|---|---|---|
| Target | Kompatibilitas | Durasi | Cache | Affected | Hermetic build | Stabilitas main |
| Setup | Rendah | Rendah | Rendah-sedang | Sedang | Tinggi | Rendah |
| Skala | Kecil-besar | Sedang-besar | Kecil-menengah | Besar | Sangat besar | Tim aktif |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **CI matrix seperlunya + sharding saat suite > 10 menit**, alasan: flaky test diperbaiki atau dikarantina dengan pemilik, bukan sekadar di-retry.
