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

## Scaling-Elasticity (Horizontal dan Vertical)

Vertical scaling (scale up) menambah CPU/RAM pada satu node: sederhana tetapi ada batas atas dan butuh restart. Horizontal scaling (scale out) menambah jumlah node: butuh aplikasi stateless atau state yang dipisah. Elasticity adalah kemampuan menambah dan mengurangi kapasitas otomatis mengikuti beban.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SCALABILITY-SCL-001: Sistem tumbuh dari 1.000 ke 10.000 pengguna aktif tanpa perubahan arsitektur (contoh).
NFR-SCALABILITY-SCL-002: Autoscaling menambah instance saat CPU di atas 70% selama 5 menit, dan siap melayani dalam 3 menit (contoh).
NFR-SCALABILITY-SCL-003: Sesi disimpan di luar instance agar node bisa ditambah atau dibuang bebas (contoh).
```

Checklist:

- [ ] Batas kapasitas saat ini diketahui lewat load test
- [ ] Layanan stateless; session dan file di penyimpanan bersama
- [ ] Ada batas maksimum autoscaling untuk mengontrol biaya
- [ ] Bottleneck database (read replica, partisi) sudah dipetakan

## Scaling-Elasticity (Horizontal dan Vertical)

Vertical scaling (scale up) menambah CPU/RAM pada satu node: sederhana tetapi ada batas atas dan butuh restart. Horizontal scaling (scale out) menambah jumlah node: butuh aplikasi stateless atau state yang dipisah. Elasticity adalah kemampuan menambah dan mengurangi kapasitas otomatis mengikuti beban.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SCALABILITY-SCL-001: Sistem tumbuh dari 1.000 ke 10.000 pengguna aktif tanpa perubahan arsitektur (contoh).
NFR-SCALABILITY-SCL-002: Autoscaling menambah instance saat CPU di atas 70% selama 5 menit, dan siap melayani dalam 3 menit (contoh).
NFR-SCALABILITY-SCL-003: Sesi disimpan di luar instance agar node bisa ditambah atau dibuang bebas (contoh).
```

Checklist:

- [ ] Batas kapasitas saat ini diketahui lewat load test
- [ ] Layanan stateless; session dan file di penyimpanan bersama
- [ ] Ada batas maksimum autoscaling untuk mengontrol biaya
- [ ] Bottleneck database (read replica, partisi) sudah dipetakan

## Scaling-Elasticity (Horizontal dan Vertical)

Vertical scaling (scale up) menambah CPU/RAM pada satu node: sederhana tetapi ada batas atas dan butuh restart. Horizontal scaling (scale out) menambah jumlah node: butuh aplikasi stateless atau state yang dipisah. Elasticity adalah kemampuan menambah dan mengurangi kapasitas otomatis mengikuti beban.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SCALABILITY-SCL-001: Sistem tumbuh dari 1.000 ke 10.000 pengguna aktif tanpa perubahan arsitektur (contoh).
NFR-SCALABILITY-SCL-002: Autoscaling menambah instance saat CPU di atas 70% selama 5 menit, dan siap melayani dalam 3 menit (contoh).
NFR-SCALABILITY-SCL-003: Sesi disimpan di luar instance agar node bisa ditambah atau dibuang bebas (contoh).
```

Checklist:

- [ ] Batas kapasitas saat ini diketahui lewat load test
- [ ] Layanan stateless; session dan file di penyimpanan bersama
- [ ] Ada batas maksimum autoscaling untuk mengontrol biaya
- [ ] Bottleneck database (read replica, partisi) sudah dipetakan

## Scaling-Elasticity (Horizontal dan Vertical)

Vertical scaling (scale up) menambah CPU/RAM pada satu node: sederhana tetapi ada batas atas dan butuh restart. Horizontal scaling (scale out) menambah jumlah node: butuh aplikasi stateless atau state yang dipisah. Elasticity adalah kemampuan menambah dan mengurangi kapasitas otomatis mengikuti beban.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SCALABILITY-SCL-001: Sistem tumbuh dari 1.000 ke 10.000 pengguna aktif tanpa perubahan arsitektur (contoh).
NFR-SCALABILITY-SCL-002: Autoscaling menambah instance saat CPU di atas 70% selama 5 menit, dan siap melayani dalam 3 menit (contoh).
NFR-SCALABILITY-SCL-003: Sesi disimpan di luar instance agar node bisa ditambah atau dibuang bebas (contoh).
```

Checklist:

- [ ] Batas kapasitas saat ini diketahui lewat load test
- [ ] Layanan stateless; session dan file di penyimpanan bersama
- [ ] Ada batas maksimum autoscaling untuk mengontrol biaya
- [ ] Bottleneck database (read replica, partisi) sudah dipetakan

## Template

```text
ID: NFR-SCALABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
