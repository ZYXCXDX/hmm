---
id: coding.frameworks.frontend-web.nuxt
title: "Nuxt"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/Vue.md
---

# Nuxt

## Kapan dipakai
Aplikasi Vue full-stack: SSR, SSG, file-based routing, server routes (Nitro).

## Sintaks inti
```vue
<!-- app/pages/posts/[id].vue -->
<script setup lang="ts">
const route = useRoute()
const { data: post, error } = await useFetch(() => `/api/posts/${route.params.id}`)
useSeoMeta({ title: () => post.value?.title })
</script>

<template>
  <p v-if="error">Gagal memuat</p>
  <article v-else><h1>{{ post?.title }}</h1></article>
</template>
```

```ts
// server/api/posts/[id].get.ts
export default defineEventHandler(async (event) => {
  const id = getRouterParam(event, 'id')
  const post = await findPost(id)
  if (!post) throw createError({ statusCode: 404 })
  return post
})
```

## Idiom
- Auto-import composables dan components.
- `useFetch` / `useAsyncData` untuk data saat render; `$fetch` untuk aksi user.
- `useState` untuk state aman SSR; Pinia untuk store.
- `runtimeConfig` untuk konfigurasi (`public` terlihat di client).

## Catatan versi
- Nuxt 4 memakai folder `app/` sebagai source default.
- Nuxt 3 sudah end of life; Nuxt 5 masih dalam persiapan, cek status terbaru.

## Pitfalls
- `ref` global di level module bocor antar request SSR.
- `$fetch` di setup menyebabkan double fetch.
- Hydration mismatch (`window`, `Date.now()`); pakai `onMounted` atau `<ClientOnly>`.
- Secret di `runtimeConfig.public`.

## Tooling dan testing
- `nuxi` (`dev`, `build`, `typecheck`), Nuxt DevTools.
- `@nuxt/test-utils` + Vitest; Playwright.
