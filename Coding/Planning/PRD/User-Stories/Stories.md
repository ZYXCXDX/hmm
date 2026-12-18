---
id: coding.planning.prd.user-stories.stories
title: "Stories"
type: requirement
domain: Coding
---

# User Stories

Kebutuhan dari sudut pandang pengguna, cukup kecil untuk dikerjakan.

## Format

```text
US-<nomor>
Sebagai <peran>, saya ingin <aksi> agar <manfaat>.
Acceptance:
  - Given <kondisi>
    When <aksi>
    Then <hasil>
```

## Daftar Story (CONTOH)

| ID | Story | Prioritas | Ref |
|---|---|---|---|
| US-001 | Sebagai pemilik, saya ingin melihat stok menipis agar bisa restock tepat waktu. | Must | FR-RE |
| US-002 | Sebagai karyawan, saya ingin mencatat barang keluar agar stok akurat. | Must | FR-CRUD |
| US-003 | Sebagai pemilik, saya ingin mengatur akses karyawan agar data aman. | Should | FR-UA |

## Acceptance Criteria (CONTOH US-002)

- Given stok barang 10, When karyawan mencatat keluar 3, Then stok menjadi 7.
- Given stok barang 2, When karyawan mencatat keluar 5, Then sistem menolak dengan pesan jelas.

## Kualitas Story (INVEST)

- Independent, Negotiable, Valuable.
- Estimable, Small, Testable.

## Tips

- Story terlalu besar dipecah per alur atau per aturan.
- Hindari menyebut solusi teknis di dalam story.
- Setiap story Must harus punya acceptance criteria.
