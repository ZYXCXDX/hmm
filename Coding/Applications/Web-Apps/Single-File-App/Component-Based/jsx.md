---
id: coding.applications.web-apps.single-file-app.component-based.jsx
title: "Blueprint: Single-File JSX"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/React.md
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Languages/Web-Core/html.md
---

# Single-File JSX

Satu berkas .jsx yang memuat komponen (React) untuk prototype atau playground, dibundel oleh tool.

## Kapan Pakai (Use When)

- Prototype komponen React yang dibagikan sebagai satu berkas.
- Playground atau snippet dokumentasi.
- Eksperimen UI sebelum dipecah menjadi proyek multi-berkas.

Jangan pakai bila: aplikasi yang tumbuh besar; pecah ke proyek Multi-File.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Komponen | React |
| Bundler | Vite atau playground online |
| Style | CSS di dalam komponen / CSS modules |
| Test | Vitest + Testing Library (opsional) |

## Struktur Folder

```text
App.jsx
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

Catatan: JSX butuh transpile (Vite/esbuild); jangan kirim JSX mentah ke produksi.
