---
id: coding.tech-stack.frontend.styling-and-components.styling.options
title: "Styling Options Catalog"
type: options-catalog
domain: Coding
layer: presentation
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
version: 0.1.0
---

# Styling — Options Catalog

Cara menulis dan mengorganisasi CSS.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Frontend/SELECTION-RULES.md`, misalnya:

- Setup styling web app
- Masalah konsistensi, specificity, atau CSS membengkak

## Pilihan

### 1. Tailwind CSS

- **Kapan pilih:** Project baru dengan component-based UI
- **Kelebihan:** Utility konsisten, CSS hasil build kecil, token via CSS theme
- **Kekurangan:** Markup padat; perlu konvensi; v4 mensyaratkan browser modern
- **Use case:** SaaS, landing page, dashboard
- **Referensi:** <https://tailwindcss.com>

### 2. CSS Modules

- **Kapan pilih:** Ingin CSS biasa dengan scope lokal
- **Kelebihan:** Tanpa runtime, didukung bundler umum
- **Kekurangan:** Konsistensi token diatur sendiri
- **Use case:** Aplikasi dengan tim yang kuat di CSS
- **Referensi:** <https://github.com/css-modules/css-modules>

### 3. Sass

- **Kapan pilih:** Codebase SCSS atau butuh mixin/fungsi
- **Kelebihan:** Matang, kuat untuk theming lama
- **Kekurangan:** Banyak fiturnya kini ada di CSS native
- **Use case:** Maintenance dan theming legacy
- **Referensi:** <https://sass-lang.com>

### 4. vanilla-extract

- **Kapan pilih:** Butuh styling type-safe tanpa runtime
- **Kelebihan:** Token bertipe TypeScript, output CSS statis
- **Kekurangan:** Butuh plugin build, komunitas lebih kecil
- **Use case:** Design system TypeScript
- **Referensi:** <https://vanilla-extract.style>

### 5. CSS native

- **Kapan pilih:** Situs kecil atau target browser modern
- **Kelebihan:** Nesting, cascade layers, variables, container queries
- **Kekurangan:** Tanpa isolasi otomatis
- **Use case:** Halaman statis, widget
- **Referensi:** <https://developer.mozilla.org/docs/Web/CSS>

## Perbandingan

| Kriteria | Tailwind CSS | CSS Modules | Sass | vanilla-extract | CSS native |
|---|---|---|---|---|---|
| Runtime JS | Tidak | Tidak | Tidak | Tidak | Tidak |
| Scope | Utility | Lokal | Global/manual | Lokal | Global |
| Learning curve | Sedang | Rendah | Rendah | Sedang | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Tailwind CSS**, alasan: konsisten dan cocok dengan shadcn/ui.

## Catatan Status (per Desember 2026)

- styled-components berstatus maintenance mode; hindari untuk project baru.
