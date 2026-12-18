---
id: coding.tech-stack.backend.api-architecture.options
title: "API-Architecture Options Catalog"
type: options-catalog
domain: Coding
layer: application-logic
selection_rules: Coding/Tech-Stack/Backend/SELECTION-RULES.md
version: 0.1.0
---

# API-Architecture — Options Catalog

Gaya komunikasi antar client dan service.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Backend/SELECTION-RULES.md`, misalnya:

- Mendesain API atau integrasi antar service
- Memilih sync, streaming, atau event-driven

## Pilihan

### 1. REST + OpenAPI

- **Kapan pilih:** API publik atau mayoritas CRUD
- **Kelebihan:** Universal, cache HTTP, tooling kaya
- **Kekurangan:** Over/under-fetching; kontrak harus dijaga
- **Use case:** Public API, mobile backend
- **Referensi:** <https://www.openapis.org>

### 2. GraphQL

- **Kapan pilih:** Banyak client dengan kebutuhan data berbeda
- **Kelebihan:** Client memilih field, schema bertipe
- **Kekurangan:** Caching, authorization per field, dan N+1 lebih rumit
- **Use case:** BFF, aplikasi dengan relasi data kompleks
- **Referensi:** <https://graphql.org>

### 3. gRPC

- **Kapan pilih:** Komunikasi internal antar service
- **Kelebihan:** Protobuf efisien, streaming, codegen multi-bahasa
- **Kekurangan:** Browser butuh gRPC-Web atau gateway; payload tidak human-readable
- **Use case:** Microservices latency-sensitive
- **Referensi:** <https://grpc.io>

### 4. tRPC

- **Kapan pilih:** Monorepo TypeScript end-to-end
- **Kelebihan:** Type safety tanpa codegen
- **Kekurangan:** Terikat TypeScript, kurang cocok untuk API publik
- **Use case:** Aplikasi Next.js full-stack
- **Referensi:** <https://trpc.io>

### 5. AsyncAPI + events

- **Kapan pilih:** Proses asynchronous lintas service
- **Kelebihan:** Loose coupling, kontrak event terdokumentasi
- **Kekurangan:** Debugging dan konsistensi lebih sulit
- **Use case:** Order processing, notifikasi
- **Referensi:** <https://www.asyncapi.com>

## Perbandingan

| Kriteria | REST + OpenAPI | GraphQL | gRPC | tRPC | AsyncAPI + events |
|---|---|---|---|---|---|
| Pola | Request-response | Query | RPC + streaming | RPC | Event |
| Konsumen publik | Sangat baik | Baik | Terbatas | Tidak | Partner tertentu |
| Type safety | Via schema | Schema | Protobuf | Native TS | Via schema |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **REST + OpenAPI**, alasan: paling mudah dikonsumsi dan dioperasikan.
