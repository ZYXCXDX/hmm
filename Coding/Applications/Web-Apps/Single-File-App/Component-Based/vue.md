---
id: coding.applications.web-apps.single-file-app.component-based.vue
title: "Blueprint: Single-File Vue (SFC)"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Vue.md
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Languages/Web-Core/html.md
---

# Single-File Vue (SFC)

Satu berkas .vue yang memuat komponen (Vue SFC) untuk prototype atau playground, dibundel oleh tool.

## Kapan Pakai (Use When)

- Prototype komponen Vue SFC yang dibagikan sebagai satu berkas.
- Playground atau snippet dokumentasi.
- Eksperimen UI sebelum dipecah menjadi proyek multi-berkas.

Jangan pakai bila: aplikasi yang tumbuh besar; pecah ke proyek Multi-File.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Komponen | Vue SFC |
| Bundler | Vite atau playground online |
| Style | CSS di dalam komponen / CSS modules |
| Test | Vitest + Testing Library (opsional) |

## Struktur Folder

```text
App.vue
  import / props / state
  fungsi dan handler lokal
  markup + style
entry (dibuat tool)
```

## Langkah Build (Build Steps)

1. Mulai dari template playground atau `npm create vite@latest`.
2. Tulis komponen utama dan sub-komponen kecil di berkas yang sama.
3. Pisahkan state dari tampilan bila lewat ~200 baris.
4. Bundel menjadi satu aset bila perlu dibagikan.
5. Pindah ke multi-file saat butuh routing atau test serius.

## Checklist Rilis (Release Checklist)

- [ ] Tidak ada dependensi yang tidak dipakai.
- [ ] Props/state bertipe jelas (untuk TS).
- [ ] Aksesibilitas dasar: label, fokus, kontras.
- [ ] Build produksi tanpa warning.
- [ ] Cara menjalankan tertulis di komentar atas berkas.

Catatan: SFC memuat <template>, <script setup>, dan <style scoped> dalam satu berkas.
