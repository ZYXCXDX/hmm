---
id: coding.tech-stack.frontend.styling-and-components.component-libraries.options
title: "Component-Libraries Options Catalog"
type: options-catalog
domain: Coding
layer: presentation
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
version: 0.1.0
---

# Component-Libraries — Options Catalog

Kumpulan component UI siap pakai atau primitive headless.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Frontend/SELECTION-RULES.md`, misalnya:

- Butuh dialog, table, form, menu yang accessible
- Tidak ingin membangun component dari nol

## Pilihan

### 1. shadcn/ui

- **Kapan pilih:** Ingin kontrol penuh atas kode component dengan Tailwind
- **Kelebihan:** Source code disalin ke repo, mudah dikustom; default primitive Base UI sejak Juli 2026
- **Kekurangan:** Update tidak otomatis; kode menjadi tanggung jawab tim
- **Use case:** Design system produk SaaS
- **Referensi:** <https://ui.shadcn.com>

### 2. Base UI

- **Kapan pilih:** Membangun design system sendiri
- **Kelebihan:** Headless, accessible, bebas styling
- **Kekurangan:** Semua visual harus dibuat sendiri
- **Use case:** Component library internal
- **Referensi:** <https://base-ui.com>

### 3. Radix Primitives

- **Kapan pilih:** Project lama sudah memakainya
- **Kelebihan:** Headless matang, banyak dipakai
- **Kekurangan:** Bukan lagi default shadcn; cek aktivitas maintenance
- **Use case:** Maintenance aplikasi existing
- **Referensi:** <https://www.radix-ui.com>

### 4. MUI

- **Kapan pilih:** Butuh component lengkap bergaya Material
- **Kelebihan:** Sangat lengkap, dokumentasi baik
- **Kekurangan:** Kustomisasi jauh dari Material butuh usaha; sebagian fitur lanjut komersial
- **Use case:** Admin panel, internal tool
- **Referensi:** <https://mui.com>

### 5. Ant Design

- **Kapan pilih:** Aplikasi data-heavy enterprise
- **Kelebihan:** Table dan form kuat
- **Kekurangan:** Gaya visual khas, bundle relatif besar
- **Use case:** Backoffice, ERP
- **Referensi:** <https://ant.design>

## Perbandingan

| Kriteria | shadcn/ui | Base UI | Radix Primitives | MUI | Ant Design |
|---|---|---|---|---|---|
| Model | Copy source | Headless | Headless | Package | Package |
| Styling | Tailwind | Bebas | Bebas | Theme/CSS-in-JS | Token/theme |
| Kecepatan mulai | Cepat | Lambat | Sedang | Cepat | Cepat |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **shadcn/ui**, alasan: cepat dipakai sekaligus tetap bisa diubah; untuk admin data-heavy pertimbangkan MUI atau Ant Design.
