---
id: coding.tech-stack.frontend.ui-ux-design.design-tokens-ux.options
title: "Design-Tokens-UX Options Catalog"
type: options-catalog
domain: Coding
layer: presentation
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
version: 0.1.0
---

# Design-Tokens-UX — Options Catalog

Design token, accessibility, dan praktik UX dasar.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Frontend/SELECTION-RULES.md`, misalnya:

- Menyamakan warna, spacing, typography lintas platform
- Audit accessibility atau dark mode

## Pilihan

### 1. CSS Custom Properties

- **Kapan pilih:** Satu platform web
- **Kelebihan:** Native, mendukung theming runtime
- **Kekurangan:** Tidak otomatis tersebar ke mobile/design tool
- **Use case:** Dark mode dan brand theme web
- **Referensi:** <https://developer.mozilla.org/docs/Web/CSS>

### 2. DTCG token format

- **Kapan pilih:** Token harus bertukar antar tool
- **Kelebihan:** Format terbuka dari Design Tokens Community Group (W3C), versi stabil pertama 2025
- **Kekurangan:** Dukungan tiap tool belum seragam
- **Use case:** Sumber token tunggal tim design dan dev
- **Referensi:** <https://www.designtokens.org>

### 3. Style Dictionary

- **Kapan pilih:** Token dipakai web, iOS, Android
- **Kelebihan:** Transform satu sumber ke banyak output
- **Kekurangan:** Perlu pipeline build
- **Use case:** Design system multi-platform
- **Referensi:** <https://styledictionary.com>

### 4. WCAG 2.2

- **Kapan pilih:** Semua UI publik (target level AA)
- **Kelebihan:** Standar acuan yang jelas dan bisa diuji
- **Kekurangan:** Tes otomatis hanya menangkap sebagian masalah
- **Use case:** Kontras, keyboard, focus, label form
- **Referensi:** <https://www.w3.org/TR/WCAG22/>

### 5. axe-core

- **Kapan pilih:** Cek accessibility otomatis di CI
- **Kelebihan:** Mudah diintegrasikan ke test browser
- **Kekurangan:** Tetap perlu uji manual dan screen reader
- **Use case:** Regression check halaman utama
- **Referensi:** <https://github.com/dequelabs/axe-core>

## Perbandingan

| Kriteria | CSS Custom Properties | DTCG token format | Style Dictionary | WCAG 2.2 | axe-core |
|---|---|---|---|---|---|
| Jenis | Implementasi | Format | Build tool | Standar | Testing |
| Lintas platform | Tidak | Ya | Ya | Ya | Web |
| Otomasi | Manual | Tergantung tool | Tinggi | Manual + otomatis | Tinggi |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **CSS Custom Properties + WCAG 2.2 AA**, alasan: cukup untuk web; tambah DTCG + Style Dictionary saat multi-platform.
