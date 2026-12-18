---
id: coding.applications.web-apps.single-file-app.component-based.tsx
title: "Blueprint: Single-File TSX"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/React.md
  - Coding/Languages/Web-Core/typescript.md
  - Coding/Languages/Web-Core/html.md
---

# Single-File TSX

Satu berkas .tsx yang memuat komponen (React + TypeScript) untuk prototype atau playground, dibundel oleh tool.

## Kapan Pakai (Use When)

- Prototype komponen React + TypeScript yang dibagikan sebagai satu berkas.
- Playground atau snippet dokumentasi.
- Eksperimen UI sebelum dipecah menjadi proyek multi-berkas.

Jangan pakai bila: aplikasi yang tumbuh besar; pecah ke proyek Multi-File.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Komponen | React + TypeScript |
| Bundler | Vite atau playground online |
| Style | CSS di dalam komponen / CSS modules |
| Test | Vitest + Testing Library (opsional) |

## Struktur Folder

```text
App.tsx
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

Catatan: Aktifkan strict mode di tsconfig walau proyek kecil.
