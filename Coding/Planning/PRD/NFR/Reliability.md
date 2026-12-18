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

## Template

```text
ID: NFR-RELIABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
