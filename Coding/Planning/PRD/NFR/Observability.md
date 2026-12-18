---
id: coding.planning.prd.nfr.observability
title: "Observability"
type: requirement
domain: Coding
---

# Observability

Membuat kondisi sistem bisa diketahui dan masalah bisa dilacak.

## Pertanyaan Penggali

- Gejala apa yang dirasakan pengguna saat gagal?
- Siapa yang menerima alert?
- Data apa yang tidak boleh masuk log?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Structured log | Semua request punya request_id | Cek log |
| Golden signals | Latency, traffic, error, saturation | Dashboard |
| Alert | Error rate di atas 2% selama 5 menit | Alert rule |

## Praktik yang Disarankan

- Gunakan log berformat JSON dan korelasikan dengan trace.
- Alert berdasarkan dampak ke pengguna.
- Setiap alert punya runbook.

## Verifikasi

- Picu error buatan dan pastikan alert terkirim.
- Telusuri satu request dari ujung ke ujung.

## Hindari

- Log password, token, atau data pribadi.
- Terlalu banyak alert sampai diabaikan.

## Template

```text
ID: NFR-OBSERVABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
