---
id: coding.applications.web-apps.multi-file-project.meta-framework.astro
title: "Blueprint: Astro"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Astro.md
  - Coding/Languages/Web-Core/html.md
  - Coding/Languages/Web-Core/typescript.md
---

# Astro

Aplikasi web dengan Astro: routing berbasis berkas, SSR/SSG, dan endpoint server.

## Kapan Pakai (Use When)

- Butuh SEO, render di server, atau waktu muat awal cepat.
- situs konten (blog, docs, marketing) dengan JavaScript klien minimal.
- Satu codebase untuk UI dan endpoint ringan.

Jangan pakai bila: SPA murni di belakang login tanpa SEO; Vite SPA lebih sederhana.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Framework | Astro (islands architecture) |
| Konten | Markdown/MDX, content collections |
| UI | Opsional React/Vue/Svelte per island |
| Test | Playwright, Vitest |

## Struktur Folder

```text
src/
  pages/  layouts/
  components/
  content/
public/
astro.config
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

Catatan: JavaScript klien hanya dikirim untuk island interaktif; output static untuk blog/docs, tambah adapter bila butuh SSR.
