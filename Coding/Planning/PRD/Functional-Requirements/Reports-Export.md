---
id: coding.planning.prd.functional-requirements.reports-export
title: "Reports-Export"
type: requirement
domain: Coding
---

# Reports Export

Laporan, dashboard, dan export data.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Keputusan apa yang didukung laporan?
- Periode, filter, dan zona waktu?
- Format export?
- Siapa boleh melihat?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-RE-001 | Manajer melihat ringkasan penjualan harian. | Angka cocok dengan data transaksi. | Must |
| FR-RE-002 | Staf dapat export CSV. | Export mengikuti filter aktif dan hak akses. | Must |

## Edge Case (CONTOH)

- Export sangat besar diproses asynchronous.
- Cegah CSV formula injection.

## Template

```text
ID: FR-RE-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
