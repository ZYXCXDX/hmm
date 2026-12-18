---
id: coding.tech-stack.frontend.state-and-fetching.server-state-fetching.options
title: "Server-State-Fetching Options Catalog"
type: options-catalog
domain: Coding
layer: presentation
selection_rules: Coding/Tech-Stack/Frontend/SELECTION-RULES.md
version: 0.1.0
---

# Server-State-Fetching — Options Catalog

Fetch, cache, dan sinkronisasi data dari server.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Frontend/SELECTION-RULES.md`, misalnya:

- Task menyebut fetch API, cache, refetch, pagination, optimistic update
- Data sama dipakai beberapa layar

## Pilihan

### 1. TanStack Query

- **Kapan pilih:** Default untuk REST/RPC di SPA
- **Kelebihan:** Cache, retry, invalidation, mutation lengkap; multi-framework
- **Kekurangan:** Perlu memahami query key dan staleTime
- **Use case:** Dashboard CRUD, infinite scroll
- **Referensi:** <https://tanstack.com/query>

### 2. SWR

- **Kapan pilih:** Kebutuhan fetching sederhana di React
- **Kelebihan:** API sangat ringkas, stale-while-revalidate
- **Kekurangan:** Fitur mutation/cache lebih tipis
- **Use case:** Halaman read-heavy
- **Referensi:** <https://swr.vercel.app>

### 3. RTK Query

- **Kapan pilih:** Sudah memakai Redux Toolkit
- **Kelebihan:** Terintegrasi store, generate hook dari endpoint
- **Kekurangan:** Menarik Redux ke project yang belum butuh
- **Use case:** Aplikasi Redux dengan banyak endpoint
- **Referensi:** <https://redux-toolkit.js.org/rtk-query/overview>

### 4. Apollo Client

- **Kapan pilih:** Backend GraphQL dengan kebutuhan cache kaya
- **Kelebihan:** Normalized cache, dukungan subscription
- **Kekurangan:** Bundle dan learning curve lebih besar
- **Use case:** Aplikasi GraphQL kompleks
- **Referensi:** <https://www.apollographql.com/docs/react>

### 5. Framework data loading

- **Kapan pilih:** Next.js, React Router, Nuxt, SvelteKit dengan SSR
- **Kelebihan:** Fetch di server, JS klien lebih sedikit
- **Kekurangan:** Interaktivitas real-time tetap butuh library klien
- **Use case:** Halaman konten dan SEO
- **Referensi:** <https://nextjs.org/docs>

## Perbandingan

| Kriteria | TanStack Query | SWR | RTK Query | Apollo Client | Framework data loading |
|---|---|---|---|---|---|
| Protocol | REST/RPC apa saja | REST/RPC | REST/GraphQL | GraphQL | Apa saja |
| Fitur cache | Lengkap | Dasar | Lengkap | Normalized | Milik framework |
| Bundle klien | Sedang | Kecil | Sedang (plus Redux) | Besar | Minimal |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **TanStack Query**, alasan: paling lengkap dan tidak terikat protocol; untuk SSR mulai dari data loading framework.
