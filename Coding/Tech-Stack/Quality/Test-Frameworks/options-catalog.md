---
id: coding.tech-stack.quality.test-frameworks.options
title: "Test-Frameworks Options Catalog"
type: options-catalog
domain: Coding
layer: quality
selection_rules: Coding/Tech-Stack/Quality/SELECTION-RULES.md
version: 0.1.0
---

# Test-Frameworks — Options Catalog

Framework unit, integration, E2E, dan load test.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Quality/SELECTION-RULES.md`, misalnya:

- Menulis atau menyiapkan test

## Pilihan

### 1. Vitest

- **Kapan pilih:** Project Vite/TypeScript
- **Kelebihan:** Cepat, API mirip Jest
- **Kekurangan:** Migrasi Jest perlu cek mock dan config
- **Use case:** Unit dan component test
- **Referensi:** <https://vitest.dev>

### 2. Jest

- **Kapan pilih:** Codebase existing memakainya
- **Kelebihan:** Matang, ekosistem besar
- **Kekurangan:** ESM/TypeScript perlu konfigurasi
- **Use case:** Project Node/React lama
- **Referensi:** <https://jestjs.io>

### 3. Playwright

- **Kapan pilih:** E2E web lintas browser
- **Kelebihan:** Auto-wait, trace viewer, paralel
- **Kekurangan:** E2E tetap lebih lambat
- **Use case:** Flow login, checkout
- **Referensi:** <https://playwright.dev>

### 4. Cypress

- **Kapan pilih:** Tim sudah nyaman dengan Cypress
- **Kelebihan:** DX interaktif baik
- **Kekurangan:** Beberapa fitur skala via layanan cloud
- **Use case:** E2E dan component test
- **Referensi:** <https://www.cypress.io>

### 5. pytest

- **Kapan pilih:** Python
- **Kelebihan:** Fixture kuat, plugin banyak
- **Kekurangan:** Fixture berlapis bisa membingungkan
- **Use case:** API dan data pipeline
- **Referensi:** <https://docs.pytest.org>

### 6. JUnit

- **Kapan pilih:** Java/Kotlin
- **Kelebihan:** Standar JVM
- **Kekurangan:** Butuh library mock/assert tambahan
- **Use case:** Spring service
- **Referensi:** <https://junit.org>

### 7. k6

- **Kapan pilih:** Load dan performance test
- **Kelebihan:** Script JavaScript/TypeScript, threshold di CI; v2 rilis 2026
- **Kekurangan:** Cek breaking change saat naik dari v1
- **Use case:** Uji beban API
- **Referensi:** <https://k6.io>

## Perbandingan

| Kriteria | Vitest | Jest | Playwright | Cypress | pytest | JUnit | k6 |
|---|---|---|---|---|---|---|---|
| Level | Unit/component | Unit/component | E2E | E2E/component | Semua level Python | Unit/integration | Load |
| Bahasa | JS/TS | JS/TS | Multi | JS/TS | Python | JVM | JS/TS |
| Kecepatan | Tinggi | Sedang | Sedang | Sedang | Tinggi | Tinggi | - |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Vitest + Playwright (TS), pytest (Python), JUnit (JVM)**, alasan: ikuti bahasa project; jangan ganti framework yang sudah sehat.
