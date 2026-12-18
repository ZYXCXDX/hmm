---
id: coding.applications.web-apps.multi-file-project.meta-framework.nuxt
title: "Blueprint: Nuxt"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Nuxt.md
  - Coding/Frameworks/Frontend-Web/Vue.md
  - Coding/Languages/Web-Core/typescript.md
---

# Nuxt

Aplikasi web dengan Nuxt (Vue): routing berbasis berkas, SSR/SSG, dan endpoint server.

## Kapan Pakai (Use When)

- Butuh SEO, render di server, atau waktu muat awal cepat.
- tim sudah memakai Vue.
- Satu codebase untuk UI dan endpoint ringan.

Jangan pakai bila: SPA murni di belakang login tanpa SEO; Vite SPA lebih sederhana.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Framework | Nuxt + Nitro server |
| UI | Vue 3 |
| Modul | Nuxt modules (content, image, dll.) |
| Test | Vitest, Playwright |

## Struktur Folder

```text
pages/  layouts/
components/  composables/
server/api/
plugins/
public/
nuxt.config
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

Catatan: Nitro mendukung banyak preset deploy (node, edge, static); auto-import mempercepat kerja, tetap pakai tipe.
