---
id: coding.tech-stack.database.in-memory-and-search.options
title: "In-Memory-and-Search Options Catalog"
type: options-catalog
domain: Coding
layer: data
selection_rules: Coding/Tech-Stack/Database/SELECTION-RULES.md
version: 0.1.0
---

# In-Memory-and-Search — Options Catalog

In-memory store, full-text search, dan vector search.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Database/SELECTION-RULES.md`, misalnya:

- Butuh cache super cepat, autocomplete, pencarian relevansi, atau semantic search

## Pilihan

### 1. Valkey / Redis

- **Kapan pilih:** Cache, counter, pub/sub
- **Kelebihan:** Latency sangat rendah
- **Kekurangan:** Memory mahal; bukan sumber kebenaran utama
- **Use case:** Cache, rate limiting
- **Referensi:** <https://valkey.io>

### 2. Elasticsearch

- **Kapan pilih:** Search dan analytics skala besar
- **Kelebihan:** Relevansi kuat, agregasi; AGPLv3 tersedia sebagai opsi sejak 2024
- **Kekurangan:** Operasional berat, resource besar
- **Use case:** Search e-commerce, log search
- **Referensi:** <https://www.elastic.co>

### 3. OpenSearch

- **Kapan pilih:** Ingin Apache 2.0 dan tata kelola terbuka
- **Kelebihan:** Fork di bawah Linux Foundation, dashboard bawaan
- **Kekurangan:** Tidak sepenuhnya kompatibel dengan Elasticsearch versi baru
- **Use case:** Search dan observability self-host
- **Referensi:** <https://opensearch.org>

### 4. Meilisearch

- **Kapan pilih:** Search aplikasi yang cepat disiapkan
- **Kelebihan:** Typo tolerance, API sederhana
- **Kekurangan:** Kurang cocok untuk analytics berat
- **Use case:** Search dokumentasi atau katalog
- **Referensi:** <https://www.meilisearch.com>

### 5. Typesense

- **Kapan pilih:** Instant search ringan
- **Kelebihan:** Mudah dioperasikan, typo tolerance
- **Kekurangan:** Index utama di memory
- **Use case:** Autocomplete
- **Referensi:** <https://typesense.org>

### 6. pgvector

- **Kapan pilih:** Semantic search dengan data sudah di Postgres
- **Kelebihan:** Join dan filter dengan data relasional
- **Kekurangan:** Skala vector sangat besar perlu evaluasi
- **Use case:** RAG skala kecil-menengah
- **Referensi:** <https://github.com/pgvector/pgvector>

### 7. Qdrant

- **Kapan pilih:** Vector search khusus
- **Kelebihan:** Filtering kuat, self-host atau cloud
- **Kekurangan:** Satu service tambahan untuk dirawat
- **Use case:** RAG besar, recommendation
- **Referensi:** <https://qdrant.tech>

## Perbandingan

| Kriteria | Valkey / Redis | Elasticsearch | OpenSearch | Meilisearch | Typesense | pgvector | Qdrant |
|---|---|---|---|---|---|---|---|
| Fokus | KV/cache | Search + analytics | Search + analytics | App search | App search | Vector | Vector |
| Ops | Rendah | Tinggi | Tinggi | Rendah | Rendah | Rendah | Sedang |
| Penyimpanan utama | Memory | Disk | Disk | Disk | Memory | Postgres | Disk/memory |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Full-text search Postgres + pgvector dulu; Valkey untuk cache**, alasan: tambah engine khusus saat kebutuhan relevansi atau skala terbukti.
