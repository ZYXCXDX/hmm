---
id: coding.planning.prd.nfr.reliability
title: "Reliability"
type: requirement
domain: Coding
---

# Reliability

Memastikan sistem menghasilkan hasil yang benar secara konsisten, termasuk saat ada gangguan.

## Pertanyaan Penggali

- Kegagalan mana yang paling merugikan?
- Operasi mana yang tidak boleh dobel?
- Apa yang terjadi bila layanan eksternal lambat?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Error rate 5xx | Di bawah 0,5% | Dashboard |
| Job sukses | Minimal 99% termasuk retry | Metrik queue |
| MTTR | Di bawah 1 jam | Catatan insiden |

## Praktik yang Disarankan

- Pasang timeout, retry dengan backoff, dan circuit breaker.
- Gunakan idempotency key untuk operasi penting.
- Gunakan transaction untuk menjaga konsistensi.

## Verifikasi

- Simulasikan timeout dan kegagalan dependency.
- Tulis postmortem tanpa menyalahkan orang.

## Hindari

- Retry tanpa batas.
- Menelan exception tanpa log.

## Resilience-Recovery (Fault Tolerance, Retry, Fallback, Offline)

Resilience adalah kemampuan tetap berfungsi (atau turun kualitas dengan anggun) saat sebagian komponen gagal. Teknik umum: fault tolerance (redundansi), retry dengan exponential backoff dan jitter, timeout, circuit breaker, fallback (cache atau mode terbatas), idempotency, dan dukungan offline.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-RELIABILITY-RES-001: Panggilan eksternal punya timeout 3 detik dan maksimum 3 retry dengan backoff (contoh).
NFR-RELIABILITY-RES-002: Bila layanan rekomendasi gagal, halaman tetap tampil dengan daftar default (contoh).
NFR-RELIABILITY-RES-003: Operasi tulis bersifat idempotent memakai idempotency key (contoh).
NFR-RELIABILITY-RES-004: Aplikasi mobile menyimpan aksi saat offline dan menyinkronkan ulang dalam 1 menit setelah online (contoh).
```

Checklist:

- [ ] Semua panggilan jaringan punya timeout
- [ ] Retry hanya untuk error sementara dan operasi idempotent
- [ ] Circuit breaker dan fallback diuji dengan fault injection
- [ ] Strategi resolusi konflik offline ditentukan
- [ ] Kegagalan satu dependensi tidak menjatuhkan seluruh sistem

## Resilience-Recovery (Fault Tolerance, Retry, Fallback, Offline)

Resilience adalah kemampuan tetap berfungsi (atau turun kualitas dengan anggun) saat sebagian komponen gagal. Teknik umum: fault tolerance (redundansi), retry dengan exponential backoff dan jitter, timeout, circuit breaker, fallback (cache atau mode terbatas), idempotency, dan dukungan offline.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-RELIABILITY-RES-001: Panggilan eksternal punya timeout 3 detik dan maksimum 3 retry dengan backoff (contoh).
NFR-RELIABILITY-RES-002: Bila layanan rekomendasi gagal, halaman tetap tampil dengan daftar default (contoh).
NFR-RELIABILITY-RES-003: Operasi tulis bersifat idempotent memakai idempotency key (contoh).
NFR-RELIABILITY-RES-004: Aplikasi mobile menyimpan aksi saat offline dan menyinkronkan ulang dalam 1 menit setelah online (contoh).
```

Checklist:

- [ ] Semua panggilan jaringan punya timeout
- [ ] Retry hanya untuk error sementara dan operasi idempotent
- [ ] Circuit breaker dan fallback diuji dengan fault injection
- [ ] Strategi resolusi konflik offline ditentukan
- [ ] Kegagalan satu dependensi tidak menjatuhkan seluruh sistem

## Resilience-Recovery (Fault Tolerance, Retry, Fallback, Offline)

Resilience adalah kemampuan tetap berfungsi (atau turun kualitas dengan anggun) saat sebagian komponen gagal. Teknik umum: fault tolerance (redundansi), retry dengan exponential backoff dan jitter, timeout, circuit breaker, fallback (cache atau mode terbatas), idempotency, dan dukungan offline.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-RELIABILITY-RES-001: Panggilan eksternal punya timeout 3 detik dan maksimum 3 retry dengan backoff (contoh).
NFR-RELIABILITY-RES-002: Bila layanan rekomendasi gagal, halaman tetap tampil dengan daftar default (contoh).
NFR-RELIABILITY-RES-003: Operasi tulis bersifat idempotent memakai idempotency key (contoh).
NFR-RELIABILITY-RES-004: Aplikasi mobile menyimpan aksi saat offline dan menyinkronkan ulang dalam 1 menit setelah online (contoh).
```

Checklist:

- [ ] Semua panggilan jaringan punya timeout
- [ ] Retry hanya untuk error sementara dan operasi idempotent
- [ ] Circuit breaker dan fallback diuji dengan fault injection
- [ ] Strategi resolusi konflik offline ditentukan
- [ ] Kegagalan satu dependensi tidak menjatuhkan seluruh sistem

## Resilience-Recovery (Fault Tolerance, Retry, Fallback, Offline)

Resilience adalah kemampuan tetap berfungsi (atau turun kualitas dengan anggun) saat sebagian komponen gagal. Teknik umum: fault tolerance (redundansi), retry dengan exponential backoff dan jitter, timeout, circuit breaker, fallback (cache atau mode terbatas), idempotency, dan dukungan offline.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-RELIABILITY-RES-001: Panggilan eksternal punya timeout 3 detik dan maksimum 3 retry dengan backoff (contoh).
NFR-RELIABILITY-RES-002: Bila layanan rekomendasi gagal, halaman tetap tampil dengan daftar default (contoh).
NFR-RELIABILITY-RES-003: Operasi tulis bersifat idempotent memakai idempotency key (contoh).
NFR-RELIABILITY-RES-004: Aplikasi mobile menyimpan aksi saat offline dan menyinkronkan ulang dalam 1 menit setelah online (contoh).
```

Checklist:

- [ ] Semua panggilan jaringan punya timeout
- [ ] Retry hanya untuk error sementara dan operasi idempotent
- [ ] Circuit breaker dan fallback diuji dengan fault injection
- [ ] Strategi resolusi konflik offline ditentukan
- [ ] Kegagalan satu dependensi tidak menjatuhkan seluruh sistem

## Template

```text
ID: NFR-RELIABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
