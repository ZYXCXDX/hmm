---
id: coding.tech-stack.frontend.ui-ux-design.design-tools.options
title: "Design-Tools Options Catalog"
type: options-catalog
domain: Coding
layer: presentation
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
version: 0.1.0
---

# Design-Tools — Options Catalog

Tool wireframe, mockup, prototype, dan handoff.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Frontend/SELECTION-RULES.md`, misalnya:

- Task butuh desain sebelum implementasi
- Handoff designer ke developer

## Pilihan

### 1. Figma

- **Kapan pilih:** Tim produk dengan designer
- **Kelebihan:** Kolaborasi real-time, Dev Mode, ekosistem plugin
- **Kekurangan:** SaaS proprietary; fitur tertentu berbayar
- **Use case:** Design system dan prototype produk
- **Referensi:** <https://www.figma.com>

### 2. Penpot

- **Kapan pilih:** Ingin open source atau self-host
- **Kelebihan:** Open standard (SVG/CSS), bisa self-host
- **Kekurangan:** Ekosistem plugin lebih kecil
- **Use case:** Organisasi dengan syarat data internal
- **Referensi:** <https://penpot.app>

### 3. Sketch

- **Kapan pilih:** Tim berbasis macOS
- **Kelebihan:** Ringan dan matang di macOS
- **Kekurangan:** Editor native hanya macOS
- **Use case:** Tim kecil yang sudah memakainya
- **Referensi:** <https://www.sketch.com>

### 4. Excalidraw

- **Kapan pilih:** Sketsa cepat low-fidelity
- **Kelebihan:** Sederhana, open source
- **Kekurangan:** Bukan tool UI high-fidelity
- **Use case:** Wireframe dan diagram diskusi
- **Referensi:** <https://excalidraw.com>

### 5. Storybook

- **Kapan pilih:** Dokumentasi component yang sudah jadi kode
- **Kelebihan:** Katalog hidup, mendukung test interaksi
- **Kekurangan:** Bukan tool desain visual; perlu dirawat
- **Use case:** Review component antar developer dan designer
- **Referensi:** <https://storybook.js.org>

## Perbandingan

| Kriteria | Figma | Penpot | Sketch | Excalidraw | Storybook |
|---|---|---|---|---|---|
| Fidelity | Tinggi | Tinggi | Tinggi | Rendah | Kode nyata |
| Open source | Tidak | Ya | Tidak | Ya | Ya |
| Platform | Web/desktop | Web/self-host | macOS | Web | Web |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Figma**, alasan: paling umum untuk kolaborasi; pilih Penpot jika wajib self-host.

## Catatan Status (per Desember 2026)

- Adobe XD tidak lagi dikembangkan aktif; hindari untuk project baru.
