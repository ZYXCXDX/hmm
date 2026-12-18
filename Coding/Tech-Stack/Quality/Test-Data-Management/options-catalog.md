---
id: coding.tech-stack.quality.test-data-management.options
title: "Test-Data-Management Options Catalog"
type: options-catalog
domain: Coding
layer: quality
selection_rules: Coding/Tech-Stack/Quality/SELECTION-RULES.md
version: 0.1.0
---

# Test-Data-Management — Options Catalog

Penyediaan data test yang realistis, aman, dan reproducible.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Quality/SELECTION-RULES.md`, misalnya:

- Butuh fixture, seed, database test, atau masking data production

## Pilihan

### 1. Factory/fixture

- **Kapan pilih:** Unit dan integration test
- **Kelebihan:** Eksplisit dan deterministik
- **Kekurangan:** Perlu dirawat saat schema berubah
- **Use case:** Membuat user/order test
- **Referensi:** <https://docs.pytest.org>

### 2. Faker

- **Kapan pilih:** Data acak yang tampak realistis
- **Kelebihan:** Banyak locale termasuk Indonesia
- **Kekurangan:** Tanpa seed hasil tidak reproducible
- **Use case:** Seed development
- **Referensi:** <https://fakerjs.dev>

### 3. Testcontainers

- **Kapan pilih:** Integration test dengan dependency asli
- **Kelebihan:** Database/broker nyata dan terisolasi
- **Kekurangan:** Butuh container runtime di CI
- **Use case:** Test Postgres, Kafka
- **Referensi:** <https://testcontainers.com>

### 4. Seed script + migration

- **Kapan pilih:** Environment lokal/preview konsisten
- **Kelebihan:** Sederhana, versioned
- **Kekurangan:** Data bisa usang
- **Use case:** Demo dan preview
- **Referensi:** <https://www.prisma.io/docs>

### 5. PostgreSQL Anonymizer

- **Kapan pilih:** Menyalin data mirip production dengan masking
- **Kelebihan:** Aturan masking di database
- **Kekurangan:** Khusus Postgres; aturan harus diaudit
- **Use case:** Staging yang aman
- **Referensi:** <https://postgresql-anonymizer.readthedocs.io>

### 6. Mock Service Worker

- **Kapan pilih:** Mock API di browser/Node
- **Kelebihan:** Intercept di level network
- **Kekurangan:** Mock bisa menyimpang dari API asli
- **Use case:** Frontend test
- **Referensi:** <https://mswjs.io>

## Perbandingan

| Kriteria | Factory/fixture | Faker | Testcontainers | Seed script + migration | PostgreSQL Anonymizer | Mock Service Worker |
|---|---|---|---|---|---|---|
| Realisme | Sedang | Sedang | Tinggi (infra) | Sedang | Tinggi | Sedang |
| Determinisme | Tinggi | Dengan seed | Tinggi | Tinggi | Tergantung sumber | Tinggi |
| Risiko PII | Rendah | Rendah | Rendah | Rendah | Harus diaudit | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Factory + Testcontainers**, alasan: data sintetis; jangan salin data pribadi production tanpa masking.
