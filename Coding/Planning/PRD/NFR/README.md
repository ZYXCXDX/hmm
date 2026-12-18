---
id: coding.planning.prd.nfr.readme
title: "NFR — Index"
type: readme
domain: Coding
---

# NFR (Non-Functional Requirements)

Kualitas yang harus dipenuhi sistem, di luar fitur.

## Daftar Isi

| Dokumen | Fokus |
|---|---|
| [Availability](Availability.md) | Menentukan seberapa sering sistem harus bisa diakses dan apa yang terjadi saat tidak. |
| [Backup-DR](Backup-DR.md) | Memastikan data dan layanan bisa dipulihkan setelah kehilangan data atau bencana. |
| [Compatibility](Compatibility.md) | Menetapkan platform, browser, device, dan versi yang wajib didukung. |
| [Compliance](Compliance.md) | Mencatat regulasi, standar, dan kewajiban kontrak yang membatasi desain. |
| [Cost-Efficiency](Cost-Efficiency.md) | Menjaga biaya operasional sebanding dengan nilai produk. |
| [Maintainability](Maintainability.md) | Menjaga kode mudah dipahami, diubah, dan diwariskan. |
| [Observability](Observability.md) | Membuat kondisi sistem bisa diketahui dan masalah bisa dilacak. |
| [Performance](Performance.md) | Menentukan target kecepatan dan pemakaian resource. |
| [Privacy](Privacy.md) | Mengatur data pribadi: dikumpulkan seperlunya, dipakai sesuai tujuan, bisa dihapus. |
| [Reliability](Reliability.md) | Memastikan sistem menghasilkan hasil yang benar secara konsisten, termasuk saat ada gangguan. |
| [Scalability](Scalability.md) | Menentukan pertumbuhan yang harus ditangani dan cara menambah kapasitas. |
| [Security](Security.md) | Melindungi data, akun, dan sistem dari akses serta perubahan yang tidak sah. |
| [Usability-UX](Usability-UX.md) | Memastikan pengguna target bisa menyelesaikan tugas dengan mudah dan inklusif. |

## Cara Pakai

1. Pilih hanya NFR yang relevan; tidak semua project butuh semuanya.
2. Ganti target CONTOH dengan angka yang disepakati.
3. Beri ID, prioritas, dan owner pada tiap requirement.
4. Masukkan verifikasinya ke [TASKS](../../TASKS.md).

## Minimum yang Disarankan

- Prototype: Security, Usability-UX.
- Produk publik: tambah Performance, Privacy, Observability, Backup-DR.
- Sistem bisnis kritis: tinjau semuanya.
