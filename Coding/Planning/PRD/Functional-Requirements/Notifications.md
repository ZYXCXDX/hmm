---
id: coding.planning.prd.functional-requirements.notifications
title: "Notifications"
type: requirement
domain: Coding
---

# Notifications

Notifikasi in-app, email, push, atau chat.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Event apa yang memicu notifikasi?
- Channel dan penerima?
- Bisa diatur atau dimatikan pengguna?
- Kebijakan retry dan jam tenang?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-NT-001 | Pembeli menerima email saat pesanan dikirim. | Email berisi nomor pesanan, terkirim sekali. | Must |
| FR-NT-002 | Pengguna dapat mematikan email promosi. | Email transaksi tetap terkirim. | Must |

## Edge Case (CONTOH)

- Provider email gagal.
- Event yang sama diproses ulang.

## Template

```text
ID: FR-NT-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
