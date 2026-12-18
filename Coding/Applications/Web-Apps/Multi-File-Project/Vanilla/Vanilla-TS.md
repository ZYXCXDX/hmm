---
id: coding.applications.web-apps.multi-file-project.vanilla.vanilla-ts
title: "Blueprint: Vanilla TypeScript Multi-File"
type: blueprint
domain: Coding
related:
  - Coding/Languages/Web-Core/typescript.md
  - Coding/Languages/Web-Core/javascript.md
  - Coding/Languages/Web-Core/html.md
---

# Vanilla TypeScript Multi-File

Proyek web multi-berkas tanpa framework UI: modul ES, CSS, dan bundler ringan. Memakai TypeScript.

## Kapan Pakai (Use When)

- Situs/aplikasi kecil-menengah dengan dependensi minim.
- Belajar fundamental web atau widget yang disematkan.
- Ukuran bundle dan performa jadi prioritas.

Jangan pakai bila: state UI kompleks dengan banyak komponen berbagi data; pertimbangkan framework.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Bahasa | TypeScript (strict) |
| Build | Vite |
| Lint/format | ESLint + Prettier |

## Struktur Folder

```text
project/
  index.html
  src/
    main.ts
    modules/  components/  styles/
  public/       # aset statis
  tests/
```

## Langkah Build (Build Steps)

1. `npm create vite@latest` (template vanilla-ts).
2. Pecah kode ke modul per fitur.
3. Buat utilitas DOM/event dan state store sederhana.
4. Tambah lint, format, dan test unit.
5. `npm run build`, lalu deploy folder dist ke hosting statis.

## Checklist Rilis (Release Checklist)

- [ ] Build produksi bersih; ukuran bundle dicek.
- [ ] Tidak ada secret di kode klien.
- [ ] Teruji di browser utama dan mobile.
- [ ] Header cache dan fallback 404 diatur.
- [ ] Lighthouse/aksesibilitas dasar lolos.

Catatan: Vite adalah default umum; bundler lain (esbuild, Rollup) juga layak.
