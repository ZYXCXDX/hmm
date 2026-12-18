---
id: coding.planning.prd.nfr.availability
title: "Availability"
type: requirement
domain: Coding
---

# Availability

Menentukan seberapa sering sistem harus bisa diakses dan apa yang terjadi saat tidak.

## Pertanyaan Penggali

- Jam kritis pemakaian kapan?
- Berapa lama downtime masih bisa diterima pengguna?
- Apakah ada maintenance window terjadwal?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Uptime bulanan | 99,5% untuk API publik | Uptime monitor eksternal |
| Downtime terjadwal | Maks. 2 jam/bulan, di luar jam sibuk | Catatan maintenance |
| Health check | Setiap 1 menit | Endpoint /health |

## Praktik yang Disarankan

- Jalankan minimal dua instance untuk komponen kritis.
- Sediakan health check dan restart otomatis.
- Rancang graceful degradation, misalnya mode read-only.

## Verifikasi

- Matikan satu instance di staging dan pastikan layanan tetap jalan.
- Review laporan uptime tiap bulan.

## Hindari

- Menulis "harus selalu online" tanpa angka.
- Mengabaikan ketergantungan pada layanan pihak ketiga.

## Template

```text
ID: NFR-AVAILABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
