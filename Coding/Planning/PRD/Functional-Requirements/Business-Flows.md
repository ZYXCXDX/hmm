---
id: coding.planning.prd.functional-requirements.business-flows
title: "Business-Flows"
type: requirement
domain: Coding
---

# Business Flows

Alur bisnis multi-langkah, status, dan aturan.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Status apa saja dan transisi yang sah?
- Siapa boleh memindahkan status?
- Apa yang terjadi bila satu langkah gagal?
- Ada batas waktu otomatis?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-BF-001 | Pesanan mengikuti draft, dibayar, dikirim, selesai. | Transisi di luar urutan ditolak. | Must |
| FR-BF-002 | Pesanan belum dibayar dibatalkan otomatis. | Setelah batas waktu, status batal dan stok kembali. | Must |

## Edge Case (CONTOH)

- Callback pembayaran datang dua kali.
- Pembatalan saat proses kirim berjalan.

## Template

```text
ID: FR-BF-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
