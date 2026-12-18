---
id: coding.tech-stack.quality.test-strategy.options
title: "Test-Strategy Options Catalog"
type: options-catalog
domain: Coding
layer: quality
selection_rules: Coding/Tech-Stack/Quality/SELECTION-RULES.md
version: 0.1.0
---

# Test-Strategy — Options Catalog

Pendekatan komposisi test.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Quality/SELECTION-RULES.md`, misalnya:

- Menentukan apa yang diuji dan di level mana
- Test lambat, flaky, atau bug lolos

## Pilihan

### 1. Test Pyramid

- **Kapan pilih:** Logika bisnis banyak di unit
- **Kelebihan:** Cepat dan murah
- **Kekurangan:** Integrasi bisa kurang tercakup
- **Use case:** Library, domain service
- **Referensi:** <https://martinfowler.com/articles/practical-test-pyramid.html>

### 2. Testing Trophy

- **Kapan pilih:** Aplikasi web dengan banyak integrasi
- **Kelebihan:** Fokus pada integration test bernilai tinggi
- **Kekurangan:** Setup environment lebih berat
- **Use case:** Frontend dan full-stack
- **Referensi:** <https://testing-library.com>

### 3. Contract Testing

- **Kapan pilih:** Banyak service/consumer
- **Kelebihan:** Deteksi breaking change tanpa E2E penuh
- **Kekurangan:** Perlu disiplin kedua pihak
- **Use case:** Microservices
- **Referensi:** <https://pact.io>

### 4. TDD

- **Kapan pilih:** Aturan bisnis jelas dan kritis
- **Kelebihan:** Desain teruji sejak awal
- **Kekurangan:** Lambat untuk eksplorasi
- **Use case:** Kalkulasi, parser
- **Referensi:** <https://martinfowler.com/bliki/TestDrivenDevelopment.html>

### 5. Risk-based testing

- **Kapan pilih:** Waktu terbatas
- **Kelebihan:** Prioritas pada area berdampak tinggi
- **Kekurangan:** Penilaian risiko bisa bias
- **Use case:** Payment, auth, data migration
- **Referensi:** <https://www.istqb.org>

## Perbandingan

| Kriteria | Test Pyramid | Testing Trophy | Contract Testing | TDD | Risk-based testing |
|---|---|---|---|---|---|
| Fokus | Unit | Integration | Antar service | Desain | Prioritas |
| Kecepatan feedback | Tinggi | Sedang | Tinggi | Tinggi | Bervariasi |
| Biaya awal | Rendah | Sedang | Sedang | Sedang | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Testing Trophy untuk web app, Pyramid untuk library/domain; tentukan prioritas berbasis risiko**, alasan: coverage adalah indikator, bukan tujuan.
