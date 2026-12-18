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

## Latency-Throughput (Latensi dan Throughput)

Latency adalah waktu respons satu permintaan (ukur persentil p50/p95/p99, bukan rata-rata). Throughput adalah jumlah permintaan atau transaksi yang diproses per satuan waktu (RPS/TPS). Keduanya saling tarik: batching menaikkan throughput tetapi bisa menaikkan latency.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-LAT-001: API baca p95 di bawah 300 ms pada 200 RPS (contoh).
NFR-PERFORMANCE-LAT-002: API tulis p99 di bawah 1 detik (contoh).
NFR-PERFORMANCE-THR-001: Sistem menangani 500 RPS puncak dengan error di bawah 1% (contoh).
```

Checklist:

- [ ] Persentil dan kondisi beban (RPS, ukuran data) tertulis eksplisit
- [ ] Load test dijalankan sebelum rilis besar
- [ ] Ada alert saat p95 melewati target
- [ ] Query lambat dan N+1 sudah ditinjau

## Perceived-Performance (Kecepatan yang Dirasakan)

Kecepatan yang dirasakan pengguna bisa diperbaiki tanpa mempercepat backend: lazy loading (muat konten saat dibutuhkan), skeleton screen (kerangka placeholder saat memuat), dan optimistic UI (tampilkan hasil dulu, rollback bila gagal).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-PERC-001: Skeleton tampil di bawah 100 ms setelah navigasi (contoh).
NFR-PERFORMANCE-PERC-002: Gambar di luar viewport dimuat lazy; bundle awal di bawah 200 KB gzip (contoh).
NFR-PERFORMANCE-PERC-003: Aksi ringan (like, centang) memakai optimistic UI dengan rollback dan pesan error (contoh).
```

Checklist:

- [ ] Konten di atas lipatan tidak di-lazy-load
- [ ] Skeleton punya ukuran sama dengan konten asli (hindari layout shift)
- [ ] Optimistic UI hanya untuk aksi yang jarang gagal
- [ ] Rollback dan notifikasi gagal sudah diuji

## Latency-Throughput (Latensi dan Throughput)

Latency adalah waktu respons satu permintaan (ukur persentil p50/p95/p99, bukan rata-rata). Throughput adalah jumlah permintaan atau transaksi yang diproses per satuan waktu (RPS/TPS). Keduanya saling tarik: batching menaikkan throughput tetapi bisa menaikkan latency.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-LAT-001: API baca p95 di bawah 300 ms pada 200 RPS (contoh).
NFR-PERFORMANCE-LAT-002: API tulis p99 di bawah 1 detik (contoh).
NFR-PERFORMANCE-THR-001: Sistem menangani 500 RPS puncak dengan error di bawah 1% (contoh).
```

Checklist:

- [ ] Persentil dan kondisi beban (RPS, ukuran data) tertulis eksplisit
- [ ] Load test dijalankan sebelum rilis besar
- [ ] Ada alert saat p95 melewati target
- [ ] Query lambat dan N+1 sudah ditinjau

## Perceived-Performance (Kecepatan yang Dirasakan)

Kecepatan yang dirasakan pengguna bisa diperbaiki tanpa mempercepat backend: lazy loading (muat konten saat dibutuhkan), skeleton screen (kerangka placeholder saat memuat), dan optimistic UI (tampilkan hasil dulu, rollback bila gagal).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-PERC-001: Skeleton tampil di bawah 100 ms setelah navigasi (contoh).
NFR-PERFORMANCE-PERC-002: Gambar di luar viewport dimuat lazy; bundle awal di bawah 200 KB gzip (contoh).
NFR-PERFORMANCE-PERC-003: Aksi ringan (like, centang) memakai optimistic UI dengan rollback dan pesan error (contoh).
```

Checklist:

- [ ] Konten di atas lipatan tidak di-lazy-load
- [ ] Skeleton punya ukuran sama dengan konten asli (hindari layout shift)
- [ ] Optimistic UI hanya untuk aksi yang jarang gagal
- [ ] Rollback dan notifikasi gagal sudah diuji

## Latency-Throughput (Latensi dan Throughput)

Latency adalah waktu respons satu permintaan (ukur persentil p50/p95/p99, bukan rata-rata). Throughput adalah jumlah permintaan atau transaksi yang diproses per satuan waktu (RPS/TPS). Keduanya saling tarik: batching menaikkan throughput tetapi bisa menaikkan latency.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-LAT-001: API baca p95 di bawah 300 ms pada 200 RPS (contoh).
NFR-PERFORMANCE-LAT-002: API tulis p99 di bawah 1 detik (contoh).
NFR-PERFORMANCE-THR-001: Sistem menangani 500 RPS puncak dengan error di bawah 1% (contoh).
```

Checklist:

- [ ] Persentil dan kondisi beban (RPS, ukuran data) tertulis eksplisit
- [ ] Load test dijalankan sebelum rilis besar
- [ ] Ada alert saat p95 melewati target
- [ ] Query lambat dan N+1 sudah ditinjau

## Perceived-Performance (Kecepatan yang Dirasakan)

Kecepatan yang dirasakan pengguna bisa diperbaiki tanpa mempercepat backend: lazy loading (muat konten saat dibutuhkan), skeleton screen (kerangka placeholder saat memuat), dan optimistic UI (tampilkan hasil dulu, rollback bila gagal).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-PERC-001: Skeleton tampil di bawah 100 ms setelah navigasi (contoh).
NFR-PERFORMANCE-PERC-002: Gambar di luar viewport dimuat lazy; bundle awal di bawah 200 KB gzip (contoh).
NFR-PERFORMANCE-PERC-003: Aksi ringan (like, centang) memakai optimistic UI dengan rollback dan pesan error (contoh).
```

Checklist:

- [ ] Konten di atas lipatan tidak di-lazy-load
- [ ] Skeleton punya ukuran sama dengan konten asli (hindari layout shift)
- [ ] Optimistic UI hanya untuk aksi yang jarang gagal
- [ ] Rollback dan notifikasi gagal sudah diuji

## Latency-Throughput (Latensi dan Throughput)

Latency adalah waktu respons satu permintaan (ukur persentil p50/p95/p99, bukan rata-rata). Throughput adalah jumlah permintaan atau transaksi yang diproses per satuan waktu (RPS/TPS). Keduanya saling tarik: batching menaikkan throughput tetapi bisa menaikkan latency.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-LAT-001: API baca p95 di bawah 300 ms pada 200 RPS (contoh).
NFR-PERFORMANCE-LAT-002: API tulis p99 di bawah 1 detik (contoh).
NFR-PERFORMANCE-THR-001: Sistem menangani 500 RPS puncak dengan error di bawah 1% (contoh).
```

Checklist:

- [ ] Persentil dan kondisi beban (RPS, ukuran data) tertulis eksplisit
- [ ] Load test dijalankan sebelum rilis besar
- [ ] Ada alert saat p95 melewati target
- [ ] Query lambat dan N+1 sudah ditinjau

## Perceived-Performance (Kecepatan yang Dirasakan)

Kecepatan yang dirasakan pengguna bisa diperbaiki tanpa mempercepat backend: lazy loading (muat konten saat dibutuhkan), skeleton screen (kerangka placeholder saat memuat), dan optimistic UI (tampilkan hasil dulu, rollback bila gagal).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-PERFORMANCE-PERC-001: Skeleton tampil di bawah 100 ms setelah navigasi (contoh).
NFR-PERFORMANCE-PERC-002: Gambar di luar viewport dimuat lazy; bundle awal di bawah 200 KB gzip (contoh).
NFR-PERFORMANCE-PERC-003: Aksi ringan (like, centang) memakai optimistic UI dengan rollback dan pesan error (contoh).
```

Checklist:

- [ ] Konten di atas lipatan tidak di-lazy-load
- [ ] Skeleton punya ukuran sama dengan konten asli (hindari layout shift)
- [ ] Optimistic UI hanya untuk aksi yang jarang gagal
- [ ] Rollback dan notifikasi gagal sudah diuji

## Template

```text
ID: NFR-PERFORMANCE-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
