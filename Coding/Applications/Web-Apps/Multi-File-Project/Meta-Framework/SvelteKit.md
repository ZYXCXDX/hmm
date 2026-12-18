---
id: coding.applications.web-apps.multi-file-project.meta-framework.sveltekit
title: "Blueprint: SvelteKit"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/SvelteKit.md
  - Coding/Frameworks/Frontend-Web/Svelte.md
  - Coding/Languages/Web-Core/typescript.md
---

# SvelteKit

Aplikasi web dengan SvelteKit (Svelte): routing berbasis berkas, SSR/SSG, dan endpoint server.

## Kapan Pakai (Use When)

- Butuh SEO, render di server, atau waktu muat awal cepat.
- ingin bundle kecil dengan ergonomi Svelte.
- Satu codebase untuk UI dan endpoint ringan.

Jangan pakai bila: SPA murni di belakang login tanpa SEO; Vite SPA lebih sederhana.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Framework | SvelteKit |
| Build | Vite |
| Adapter | adapter-auto/node/static/dll. |
| Test | Vitest, Playwright |

## Struktur Folder

```text
src/
  routes/  +page +layout +server
  lib/
  hooks.server
static/
svelte.config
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

Catatan: Pilih adapter sesuai hosting; load function memisahkan data dari tampilan.
