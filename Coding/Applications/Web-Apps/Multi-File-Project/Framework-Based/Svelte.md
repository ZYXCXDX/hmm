---
id: coding.applications.web-apps.multi-file-project.framework-based.svelte
title: "Blueprint: Svelte SPA"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Svelte.md
  - Coding/Languages/Web-Core/typescript.md
  - Coding/Languages/Web-Core/javascript.md
---

# Svelte SPA

SPA dengan Svelte: komponen, routing sisi klien, dan build terpisah.

## Kapan Pakai (Use When)

- Aplikasi interaktif: dashboard, admin, tool internal.
- Tim butuh struktur komponen dan ekosistem library.
- SEO bukan kebutuhan utama.

Jangan pakai bila: situs konten yang butuh SEO kuat; pakai meta-framework atau Astro.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Framework | Svelte |
| Build | Vite |
| Server state | TanStack Query atau setara |
| Test | Vitest/Jest, Playwright |

## Struktur Folder

```text
src/
  lib/        # komponen, store
  routes/
  app.html
tests/
```

## Langkah Build (Build Steps)

1. Scaffold proyek dengan TypeScript.
2. Atur routing dan layout utama.
3. Buat API client bertipe dan state global seperlunya.
4. Kerjakan fitur dengan state loading/empty/error.
5. E2E alur utama, build, lalu deploy.

## Checklist Rilis (Release Checklist)

- [ ] Code splitting aktif; bundle dicek.
- [ ] Rewrite route SPA di hosting.
- [ ] Tidak ada secret di klien.
- [ ] Error monitoring aktif.
- [ ] Aksesibilitas dan i18n dasar diuji.

Catatan: Untuk routing berbasis berkas dan SSR, SvelteKit lebih umum dipakai.
