---
id: coding.applications.web-apps.multi-file-project.framework-based.vue
title: "Blueprint: Vue SPA"
type: blueprint
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Vue.md
  - Coding/Languages/Web-Core/typescript.md
  - Coding/Languages/Web-Core/javascript.md
---

# Vue SPA

SPA dengan Vue 3 + Vue Router + Pinia: komponen, routing sisi klien, dan build terpisah.

## Kapan Pakai (Use When)

- Aplikasi interaktif: dashboard, admin, tool internal.
- Tim butuh struktur komponen dan ekosistem library.
- SEO bukan kebutuhan utama.

Jangan pakai bila: situs konten yang butuh SEO kuat; pakai meta-framework atau Astro.

## Stack / Toolchain

| Bagian | Pilihan |
|---|---|
| Framework | Vue 3 + Vue Router + Pinia |
| Build | Vite |
| Server state | TanStack Query atau setara |
| Test | Vitest/Jest, Playwright |

## Struktur Folder

```text
src/
  views/  components/
  stores/   # Pinia
  router/
  composables/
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

Catatan: Gunakan Composition API dan <script setup> sebagai gaya default.
