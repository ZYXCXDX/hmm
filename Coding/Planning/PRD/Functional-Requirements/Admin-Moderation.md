---
id: coding.planning.prd.functional-requirements.admin-moderation
title: "Admin-Moderation"
type: requirement
domain: Coding
---

# Admin Moderation

Panel admin, moderasi konten, dan audit.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Tindakan admin apa saja?
- Kriteria moderasi dan proses banding?
- Perlu approval dua orang?
- Apa yang wajib diaudit?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-AM-001 | Moderator dapat menyembunyikan konten. | Konten tidak tampil publik; alasan tercatat. | Must |
| FR-AM-002 | Admin dapat menonaktifkan akun. | Session aktif berakhir dan aksi masuk audit log. | Must |

## Edge Case (CONTOH)

- Admin menonaktifkan dirinya sendiri.
- Laporan palsu massal.

## Template

```text
ID: FR-AM-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
