---
id: coding.planning.prd.functional-requirements.integrations
title: "Integrations"
type: requirement
domain: Coding
---

# Integrations

Koneksi ke layanan eksternal dan webhook.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Layanan apa dan untuk apa?
- Arah data dan frekuensinya?
- Autentikasi serta rate limit?
- Fallback bila layanan mati?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-IG-001 | Sistem menerima webhook pembayaran. | Signature diverifikasi; event duplikat diabaikan. | Must |
| FR-IG-002 | Sinkronisasi stok harian. | Kegagalan tercatat dan diberi alert. | Must |

## Edge Case (CONTOH)

- Format response pihak ketiga berubah.
- Secret bocor dan perlu rotasi.

## Template

```text
ID: FR-IG-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
