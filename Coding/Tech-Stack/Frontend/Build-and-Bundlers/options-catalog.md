---
id: coding.tech-stack.frontend.build-and-bundlers.options
title: "Build-and-Bundlers Options Catalog"
type: options-catalog
domain: Coding
layer: presentation
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
version: 0.1.0
---

# Build-and-Bundlers — Options Catalog

Build tool dan bundler untuk dev server, transpile, dan production build.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Frontend/SELECTION-RULES.md`, misalnya:

- Setup project frontend baru atau migrasi build
- Dev server/HMR atau build di CI terasa lambat
- Perlu publish library

## Pilihan

### 1. Vite

- **Kapan pilih:** SPA atau library baru tanpa meta-framework
- **Kelebihan:** Dev server cepat, konfigurasi ringkas, ekosistem plugin luas; bundler Rolldown sejak Vite 8
- **Kekurangan:** Plugin/konfigurasi lama berbasis esbuild atau Rollup perlu dicek saat upgrade
- **Use case:** Dashboard React/Vue, component library via library mode
- **Referensi:** <https://vite.dev>

### 2. Turbopack

- **Kapan pilih:** Project memakai Next.js
- **Kelebihan:** Bawaan Next.js (default sejak v16), incremental build cepat
- **Kekurangan:** Praktis terikat ke Next.js; webpack plugin tertentu tidak jalan
- **Use case:** Aplikasi Next.js menengah-besar
- **Referensi:** <https://nextjs.org/docs>

### 3. Rspack

- **Kapan pilih:** Codebase webpack besar ingin lebih cepat
- **Kelebihan:** API sebagian besar kompatibel webpack, ditulis dengan Rust
- **Kekurangan:** Tidak 100% kompatibel; plugin perlu diverifikasi
- **Use case:** Migrasi bertahap dari webpack
- **Referensi:** <https://rspack.rs>

### 4. webpack

- **Kapan pilih:** Sudah berjalan atau butuh Module Federation/plugin khusus
- **Kelebihan:** Sangat matang dan fleksibel
- **Kekurangan:** Konfigurasi rumit, lebih lambat
- **Use case:** Aplikasi legacy atau micro-frontend yang sudah ada
- **Referensi:** <https://webpack.js.org>

### 5. esbuild

- **Kapan pilih:** Bundling script, server, atau library sederhana
- **Kelebihan:** Sangat cepat, API kecil
- **Kekurangan:** Fitur dev server dan HMR terbatas
- **Use case:** Bundle Lambda, CLI, util internal
- **Referensi:** <https://esbuild.github.io>

## Perbandingan

| Kriteria | Vite | Turbopack | Rspack | webpack | esbuild |
|---|---|---|---|---|---|
| Kecepatan build | Tinggi | Tinggi | Tinggi | Sedang | Sangat tinggi |
| Konfigurasi | Ringkas | Hampir nol di Next.js | Mirip webpack | Kompleks | Minimal |
| Cocok untuk | SPA, library | Next.js | Migrasi webpack | Legacy | Script, library |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Vite**, alasan: default paling seimbang untuk project baru; untuk Next.js ikuti Turbopack bawaan.

## Catatan Status (per Desember 2026)

- Create React App sudah deprecated; jangan dipakai untuk project baru.
