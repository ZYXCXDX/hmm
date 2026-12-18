---
id: coding.planning.prd.functional-requirements.user-access
title: "User-Access"
type: requirement
domain: Coding
---

# User Access

Registrasi, login, session, role, dan permission.

## Kapan Diisi

Isi bila produk membutuhkan kemampuan ini. Bila tidak, tulis `Tidak berlaku` beserta alasannya.

## Pertanyaan Penggali

- Metode login (email, OTP, social, SSO)?
- Role apa saja dan haknya?
- Reset password dan verifikasi akun?
- Masa berlaku session dan logout semua device?

## Requirement (CONTOH)

| ID | Requirement | Acceptance criteria | Prioritas |
|---|---|---|---|
| FR-UA-001 | Pengguna dapat mendaftar dengan email. | Email verifikasi terkirim; akun aktif setelah diklik. | Must |
| FR-UA-002 | Admin dapat mengatur role. | Perubahan hak berlaku pada request berikutnya. | Must |

## Edge Case (CONTOH)

- Email sudah terdaftar tidak boleh membocorkan data akun.
- Link reset kedaluwarsa atau dipakai dua kali.

## Template

```text
ID: FR-UA-<nomor>
Aktor: <peran>
Requirement: <aktor> dapat <aksi>
Acceptance:
  - Given <kondisi>, When <aksi>, Then <hasil>
Prioritas: Must | Should | Could
Story terkait: US-<nomor>
```
