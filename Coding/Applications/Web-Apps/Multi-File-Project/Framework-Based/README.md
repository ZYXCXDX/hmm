---
id: coding.applications.web-apps.multi-file-project.framework-based
title: "Web dengan Framework (SPA)"
type: blueprint
domain: Coding
---

# Web dengan Framework (SPA)

## Kapan Pakai

- Aplikasi interaktif: dashboard, admin, tool internal.
- SEO bukan kebutuhan utama.

Jangan pakai bila: Situs konten yang butuh SEO; pakai meta-framework atau Astro.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Framework | React, Vue, Svelte, atau Angular |
| Build | Vite (Angular memakai CLI sendiri) |
| Server state | TanStack Query atau setara |
| Test | Vitest, Playwright |

## Struktur Folder

```text
src/
  features/<nama>/  # komponen, hook, api
  components/       # UI bersama
  routes/
  lib/
tests/
```

## Langkah Build

1. Scaffold dengan TypeScript.
2. Atur routing dan layout.
3. Buat API client bertipe.
4. Kerjakan fitur dengan loading/empty/error state.
5. E2E alur utama dan deploy.

## Checklist Rilis

- [ ] Bundle diperiksa dan code splitting aktif.
- [ ] Rewrite route SPA di hosting.
- [ ] Tidak ada secret di client.
- [ ] Error monitoring aktif.

## Blueprint Detail

- [React SPA](React.md)
- [Vue SPA](Vue.md)
- [Svelte SPA](Svelte.md)
- [Angular SPA](Angular.md)
