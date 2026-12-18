---
id: coding.planning.prd.nfr.performance
title: "Performance"
type: requirement
domain: Coding
---

# Performance

Menentukan target kecepatan dan pemakaian resource.

## Pertanyaan Penggali

- Operasi mana yang paling sering dipakai?
- Berapa traffic normal dan puncak?
- Seperti apa kondisi jaringan pengguna?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| API latency p95 | Di bawah 300 ms | APM atau load test |
| LCP halaman utama | Di bawah 2,5 detik | Lighthouse / RUM |
| Error saat puncak | Di bawah 1% | Load test |

## Praktik yang Disarankan

- Ukur dulu, baru optimasi.
- Gunakan pagination, index, dan cache bila terbukti perlu.
- Tetapkan performance budget di CI.

## Verifikasi

- Load test sebelum rilis dan setelah perubahan besar.
- Pantau p95 dan p99, bukan hanya rata-rata.

## Hindari

- Optimasi prematur.
- Menguji dengan data yang jauh lebih kecil dari produksi.

## Template

```text
ID: NFR-PERFORMANCE-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
