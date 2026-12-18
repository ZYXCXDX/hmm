---
id: coding.applications.api-backend.architecture.graphql
title: "Blueprint GraphQL API"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/API-Architecture/options-catalog.md
  - Coding/Frameworks/Backend-API/NestJS.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint GraphQL API

## Kapan Pakai

- Banyak jenis klien (web, mobile) dengan kebutuhan data berbeda sehingga over-fetching jadi masalah.
- Data saling terkait dan sering diambil dalam satu layar.

Jangan pakai bila: API sederhana dengan sedikit resource, atau butuh caching HTTP sederhana dan upload file besar sebagai kasus utama.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Server | Apollo Server, GraphQL Yoga, Strawberry (Python), atau NestJS GraphQL |
| Skema | SDL schema-first atau code-first |
| Batching | DataLoader untuk mencegah masalah N+1 |
| Klien | Apollo Client, urql, atau Relay |

## Struktur Folder

```text
graphql-api/
  schema/            # *.graphql atau definisi code-first
  src/
    resolvers/       # tipis, panggil service
    services/        # business logic
    loaders/         # DataLoader per entitas
    context.ts       # user, loader, db per request
  tests/
```

## Langkah Build

1. Rancang skema dari sisi kebutuhan UI: Query, Mutation, Subscription (bila perlu).
2. Tentukan konvensi nullability, error (union result type atau errors array), dan pagination (Relay connection).
3. Buat resolver tipis; semua logic di service.
4. Tambahkan DataLoader untuk setiap relasi yang di-resolve per item.
5. Pasang batas kedalaman dan kompleksitas query.

## Checklist Rilis

- [ ] Skema ter-versi lewat evolusi (deprecate, bukan hapus mendadak).
- [ ] Tidak ada N+1 pada query utama (cek lewat tracing).
- [ ] Batas depth/complexity dan timeout aktif.

## Keamanan (Security)

- Otorisasi di level field/resolver, bukan hanya di gerbang.
- Batasi alias dan batch query untuk mencegah abuse.
