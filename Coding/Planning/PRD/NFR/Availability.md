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

## Uptime-SLA (SLA, SLO, dan Toleransi Downtime)

SLA adalah janji ke pelanggan (sering dengan kompensasi), SLO adalah target internal, SLI adalah metrik yang diukur. Error budget adalah sisa downtime yang boleh terjadi dalam periode. Tentukan juga toleransi downtime per fungsi dan jendela maintenance.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-AVAILABILITY-SLA-001: SLO uptime 99,9% per bulan, setara downtime maksimum sekitar 43 menit (contoh).
NFR-AVAILABILITY-SLA-002: Maintenance terjadwal maksimum 2 jam per bulan, di luar jam sibuk, diumumkan 3 hari sebelumnya (contoh).
NFR-AVAILABILITY-SLA-003: Fitur pembayaran toleransi downtime 5 menit; fitur laporan boleh 4 jam (contoh).
```

Checklist:

- [ ] SLI, rumus, dan periode pengukuran jelas
- [ ] Pengecualian (maintenance, force majeure) tertulis
- [ ] Status page dan alert tersedia
- [ ] Error budget ditinjau berkala
- [ ] SLA tidak lebih ketat dari SLO internal dan dependensi pihak ketiga

## Uptime-SLA (SLA, SLO, dan Toleransi Downtime)

SLA adalah janji ke pelanggan (sering dengan kompensasi), SLO adalah target internal, SLI adalah metrik yang diukur. Error budget adalah sisa downtime yang boleh terjadi dalam periode. Tentukan juga toleransi downtime per fungsi dan jendela maintenance.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-AVAILABILITY-SLA-001: SLO uptime 99,9% per bulan, setara downtime maksimum sekitar 43 menit (contoh).
NFR-AVAILABILITY-SLA-002: Maintenance terjadwal maksimum 2 jam per bulan, di luar jam sibuk, diumumkan 3 hari sebelumnya (contoh).
NFR-AVAILABILITY-SLA-003: Fitur pembayaran toleransi downtime 5 menit; fitur laporan boleh 4 jam (contoh).
```

Checklist:

- [ ] SLI, rumus, dan periode pengukuran jelas
- [ ] Pengecualian (maintenance, force majeure) tertulis
- [ ] Status page dan alert tersedia
- [ ] Error budget ditinjau berkala
- [ ] SLA tidak lebih ketat dari SLO internal dan dependensi pihak ketiga

## Uptime-SLA (SLA, SLO, dan Toleransi Downtime)

SLA adalah janji ke pelanggan (sering dengan kompensasi), SLO adalah target internal, SLI adalah metrik yang diukur. Error budget adalah sisa downtime yang boleh terjadi dalam periode. Tentukan juga toleransi downtime per fungsi dan jendela maintenance.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-AVAILABILITY-SLA-001: SLO uptime 99,9% per bulan, setara downtime maksimum sekitar 43 menit (contoh).
NFR-AVAILABILITY-SLA-002: Maintenance terjadwal maksimum 2 jam per bulan, di luar jam sibuk, diumumkan 3 hari sebelumnya (contoh).
NFR-AVAILABILITY-SLA-003: Fitur pembayaran toleransi downtime 5 menit; fitur laporan boleh 4 jam (contoh).
```

Checklist:

- [ ] SLI, rumus, dan periode pengukuran jelas
- [ ] Pengecualian (maintenance, force majeure) tertulis
- [ ] Status page dan alert tersedia
- [ ] Error budget ditinjau berkala
- [ ] SLA tidak lebih ketat dari SLO internal dan dependensi pihak ketiga

## Uptime-SLA (SLA, SLO, dan Toleransi Downtime)

SLA adalah janji ke pelanggan (sering dengan kompensasi), SLO adalah target internal, SLI adalah metrik yang diukur. Error budget adalah sisa downtime yang boleh terjadi dalam periode. Tentukan juga toleransi downtime per fungsi dan jendela maintenance.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-AVAILABILITY-SLA-001: SLO uptime 99,9% per bulan, setara downtime maksimum sekitar 43 menit (contoh).
NFR-AVAILABILITY-SLA-002: Maintenance terjadwal maksimum 2 jam per bulan, di luar jam sibuk, diumumkan 3 hari sebelumnya (contoh).
NFR-AVAILABILITY-SLA-003: Fitur pembayaran toleransi downtime 5 menit; fitur laporan boleh 4 jam (contoh).
```

Checklist:

- [ ] SLI, rumus, dan periode pengukuran jelas
- [ ] Pengecualian (maintenance, force majeure) tertulis
- [ ] Status page dan alert tersedia
- [ ] Error budget ditinjau berkala
- [ ] SLA tidak lebih ketat dari SLO internal dan dependensi pihak ketiga

## Template

```text
ID: NFR-AVAILABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
