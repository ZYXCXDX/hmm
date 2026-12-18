---
id: coding.applications.web-apps.multi-file-project.meta-framework.next-js
title: "Blueprint: Next.js"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Next.js.md
  - Coding/Frameworks/Frontend-Web/React.md
  - Coding/Languages/Web-Core/typescript.md
---

# Next.js

Aplikasi web dengan Next.js (React): routing berbasis berkas, SSR/SSG, dan endpoint server.

## Kapan Pakai (Use When)

- Butuh SEO, render di server, atau waktu muat awal cepat.
- tim sudah memakai React.
- Satu codebase untuk UI dan endpoint ringan.

Jangan pakai bila: SPA murni di belakang login tanpa SEO; Vite SPA lebih sederhana.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Framework | Next.js, App Router |
| UI | React Server/Client Components |
| Deploy | Node server, serverless, atau static export |
| Test | Vitest/Jest, Playwright |

## Struktur Folder

```text
app/
  layout  page
  (group)/<route>/
  api/ atau route handlers
components/  lib/
public/
```

## Langkah Build (Build Steps)

1. Scaffold dengan CLI resmi dan TypeScript.
2. Tentukan strategi render per halaman (SSG/SSR/ISR atau island).
3. Buat layout, route, dan data loading.
4. Tambah endpoint/server action dan validasi input.
5. Build, uji preview produksi, lalu deploy ke adapter target.

## Checklist Rilis (Release Checklist)

- [ ] Strategi render per route sudah dipilih dan diuji.
- [ ] Variabel lingkungan publik vs rahasia dipisah.
- [ ] Meta tag, sitemap, dan robots dicek.
- [ ] Adapter/deploy target sesuai hosting.
- [ ] Cache dan revalidation diuji.

Catatan: Perhatikan batas Server vs Client Component dan aturan caching sesuai versi yang dipakai; cek dokumentasi resmi untuk opsi self-host.
