---
id: coding.tech-stack.backend.orm-and-validation.options
title: "ORM-and-Validation Options Catalog"
type: options-catalog
domain: Coding
layer: application-logic
selection_rules: Coding/Tech-Stack/Backend/SELECTION-RULES.md
version: 0.1.0
---

# ORM-and-Validation — Options Catalog

Akses database dan validasi input di boundary.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Backend/SELECTION-RULES.md`, misalnya:

- Mapping data ke database, migration, query
- Validasi request, env, atau payload eksternal

## Pilihan

### 1. Prisma

- **Kapan pilih:** TypeScript, ingin DX dan migration terpadu
- **Kelebihan:** Schema deklaratif, client bertipe
- **Kekurangan:** Query sangat kompleks kadang perlu raw SQL; ada langkah generate
- **Use case:** CRUD SaaS
- **Referensi:** <https://www.prisma.io>

### 2. Drizzle

- **Kapan pilih:** TypeScript, ingin dekat dengan SQL
- **Kelebihan:** Ringan, cocok serverless/edge
- **Kekurangan:** Perlu paham SQL; API masih berkembang
- **Use case:** Service dengan query custom
- **Referensi:** <https://orm.drizzle.team>

### 3. SQLAlchemy

- **Kapan pilih:** Backend Python
- **Kelebihan:** Matang, ORM dan Core
- **Kekurangan:** Learning curve session/unit of work
- **Use case:** FastAPI, data service
- **Referensi:** <https://www.sqlalchemy.org>

### 4. Hibernate ORM

- **Kapan pilih:** Backend Java/Kotlin
- **Kelebihan:** Matang, standar JPA
- **Kekurangan:** Lazy loading bisa memicu N+1
- **Use case:** Aplikasi Spring
- **Referensi:** <https://hibernate.org>

### 5. Zod

- **Kapan pilih:** Validasi runtime TypeScript
- **Kelebihan:** Tipe diturunkan dari schema
- **Kekurangan:** Tambahan bundle; Valibot bisa dipertimbangkan jika ukuran kritis
- **Use case:** Validasi API dan form
- **Referensi:** <https://zod.dev>

### 6. Pydantic

- **Kapan pilih:** Validasi Python
- **Kelebihan:** Berbasis type hint, serialisasi
- **Kekurangan:** Perhatikan beda perilaku v1 dan v2
- **Use case:** Request model FastAPI
- **Referensi:** <https://docs.pydantic.dev>

## Perbandingan

| Kriteria | Prisma | Drizzle | SQLAlchemy | Hibernate ORM | Zod | Pydantic |
|---|---|---|---|---|---|---|
| Bahasa | TypeScript | TypeScript | Python | Java/Kotlin | TypeScript | Python |
| Peran | ORM | ORM/query builder | ORM | ORM | Validasi | Validasi |
| Kedekatan SQL | Sedang | Tinggi | Fleksibel | Rendah | - | - |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Ikuti bahasa: Prisma+Zod (TS), SQLAlchemy+Pydantic (Python)**, alasan: pasangan paling umum dan terdokumentasi.
