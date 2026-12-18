---
id: coding.planning.prd.nfr.scalability
title: "Scalability"
type: requirement
domain: Coding
---

# Scalability

Menentukan pertumbuhan yang harus ditangani dan cara menambah kapasitas.

## Pertanyaan Penggali

- Perkiraan pengguna dan volume data 12 bulan ke depan?
- Apa bottleneck pertama yang mungkin?
- Scale vertikal cukup atau perlu horizontal?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Kapasitas puncak | 3x traffic normal tanpa ubah kode | Load test |
| Pertumbuhan data | Query utama tetap cepat pada 10x data | Benchmark |
| Scale out | Instance baru siap di bawah 5 menit | Uji autoscaling |

## Praktik yang Disarankan

- Buat aplikasi stateless; simpan state di database atau cache.
- Pindahkan kerja berat ke queue.
- Mulai sederhana, catat titik pemicu untuk scale.

## Verifikasi

- Stress test sampai batas dan catat bottleneck.
- Review kapasitas tiap kuartal.

## Hindari

- Microservices sebelum dibutuhkan.
- Menyimpan file upload di disk lokal instance.

## Template

```text
ID: NFR-SCALABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
