---
id: meta.selection-algorithm
title: Selection Algorithm
type: spec
domain: _meta
---

# Selection Algorithm

## Prinsip

1. Setiap folder katalog punya tepat satu `options-catalog.md`
2. Setiap folder dengan sub-katalog punya `SELECTION-RULES.md`
3. Routing top-down: SELECTION-RULES → options-catalog → pilihan konkret

## Contoh Alur

Task: *"Buat web app dengan styling modern"*

```
1. Coding/SELECTION-RULES.md → Applications + Tech-Stack
2. Coding/Applications/SELECTION-RULES.md → Web-Apps
3. Coding/Tech-Stack/SELECTION-RULES.md → Frontend
4. Tech-Stack/Frontend/Styling-and-Components/Styling/options-catalog.md
5. Pilih: Tailwind / CSS Modules / Sass
```

## Aturan SELECTION-RULES

Wajib memuat:
1. Tujuan
2. Trigger
3. Mapping (trigger → target)
4. Fallback

## Kapan Bikin Baru

Folder dengan >1 sub-katalog perlu `SELECTION-RULES.md`. Folder leaf (hanya options-catalog) tidak perlu.
