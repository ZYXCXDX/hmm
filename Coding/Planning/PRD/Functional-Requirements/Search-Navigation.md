---
id: coding.planning.prd.functional-requirements.search-navigation
title: "Search-Navigation"
type: requirement
domain: Coding
---

# Search Navigation

Pencarian, filter, sorting, dan struktur navigasi.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Objek dan field apa yang dicari?
- Filter dan urutan default?
- Perlu toleransi typo?
- Menu utama per role?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-SN-001 | Pengguna dapat mencari produk berdasarkan nama. | Hasil relevan tampil dengan pagination. | Must |
| FR-SN-002 | Filter tersimpan di URL. | Membuka ulang link memberi tampilan yang sama. | Must |

## Edge Case (CONTOH)

- Hasil kosong harus memberi saran.
- Data milik tenant lain tidak boleh muncul.

## Template

```text
ID: FR-SN-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
