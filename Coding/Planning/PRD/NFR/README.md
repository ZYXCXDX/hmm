---
id: coding.planning.prd.nfr.readme
title: "NFR — Index"
type: readme
domain: Coding
---

# NFR (Non-Functional Requirements)

Kualitas yang harus dipenuhi sistem, di luar fitur.

## Daftar Isi

| Dokumen | Fokus | Bagian |
|---|---|---|
| [Availability](Availability.md) | Menentukan seberapa sering sistem harus bisa diakses dan apa yang terjadi saat tidak. | Uptime-SLA |
| [Backup-DR](Backup-DR.md) | Memastikan data dan layanan bisa dipulihkan setelah kehilangan data atau bencana. | Backup-Recovery |
| [Compatibility](Compatibility.md) | Menetapkan platform, browser, device, dan versi yang wajib didukung. | Layout-Viewport, Progressive-Web-App, SEO-Discoverability |
| [Compliance](Compliance.md) | Mencatat regulasi, standar, dan kewajiban kontrak yang membatasi desain. | Legal-Licenses |
| [Cost-Efficiency](Cost-Efficiency.md) | Menjaga biaya operasional sebanding dengan nilai produk. | Resource-Cost |
| [Maintainability](Maintainability.md) | Menjaga kode mudah dipahami, diubah, dan diwariskan. | Code-Quality |
| [Observability](Observability.md) | Membuat kondisi sistem bisa diketahui dan masalah bisa dilacak. | Ops-Telemetry |
| [Performance](Performance.md) | Menentukan target kecepatan dan pemakaian resource. | Latency-Throughput, Perceived-Performance |
| [Privacy](Privacy.md) | Mengatur data pribadi: dikumpulkan seperlunya, dipakai sesuai tujuan, bisa dihapus. | Data-Privacy |
| [Reliability](Reliability.md) | Memastikan sistem menghasilkan hasil yang benar secara konsisten, termasuk saat ada gangguan. | Resilience-Recovery |
| [Scalability](Scalability.md) | Menentukan pertumbuhan yang harus ditangani dan cara menambah kapasitas. | Scaling-Elasticity |
| [Security](Security.md) | Melindungi data, akun, dan sistem dari akses serta perubahan yang tidak sah. | Auth-Access, Encryption-Secrets, Threat-Prevention, Audit-Security |
| [Usability-UX](Usability-UX.md) | Memastikan pengguna target bisa menyelesaikan tugas dengan mudah dan inklusif. | UX-Core, Accessibility-a11y, Internationalization-i18n |

## Cara Pakai

1. Pilih hanya NFR yang relevan; tidak semua project butuh semuanya.
2. Ganti target CONTOH dengan angka yang disepakati.
3. Beri ID, prioritas, dan owner pada tiap requirement.
4. Masukkan verifikasinya ke [TASKS](../../TASKS.md).

## Minimum yang Disarankan

- Prototype: Security, Usability-UX.
- Produk publik: tambah Performance, Privacy, Observability, Backup-DR.
- Sistem bisnis kritis: tinjau semuanya.
