---
id: coding.planning.prd.functional-requirements.data-crud
title: "Data-CRUD"
type: requirement
domain: Coding
---

# Data CRUD

Create, read, update, delete untuk entity utama.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Entity apa saja dan relasinya?
- Field wajib dan aturan validasi?
- Soft delete atau hard delete?
- Perlu riwayat perubahan?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-CRUD-001 | Staf dapat menambah produk. | Field wajib divalidasi; produk muncul di daftar. | Must |
| FR-CRUD-002 | Staf dapat mengarsipkan produk. | Produk hilang dari katalog, riwayat transaksi tetap utuh. | Must |

## Edge Case (CONTOH)

- Dua orang mengubah record yang sama bersamaan.
- Menghapus data yang masih direferensikan.

## Template

```text
ID: FR-CRUD-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
