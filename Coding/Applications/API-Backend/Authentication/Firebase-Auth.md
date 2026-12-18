---
id: coding.applications.api-backend.authentication.firebase-auth
title: "Blueprint Firebase Authentication"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Protocols-and-Tokens/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
---

# Blueprint Firebase Authentication

## Kapan Pakai

- Aplikasi mobile atau web yang sudah memakai ekosistem Firebase/Google Cloud.
- Butuh login email, telepon, sosial, dan anonim dengan SDK klien siap pakai.

Jangan pakai bila: Anda butuh kontrol penuh atas data user di database sendiri atau ingin menghindari ketergantungan pada satu vendor.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Klien | Firebase SDK (web, Android, iOS, Flutter) |
| Backend | Firebase Admin SDK untuk verifikasi ID token |
| Aturan akses | Security Rules dan custom claims |
| Upgrade | Identity Platform bila butuh SSO/SAML dan multi-tenancy |

## Struktur Folder

```text
app/
  src/auth/         # login, logout, listener sesi
  src/lib/firebase  # inisialisasi SDK
server/
  middleware/verifyIdToken
firebase.json  firestore.rules
```

## Langkah Build

1. Buat project Firebase dan aktifkan hanya provider login yang dipakai.
2. Daftarkan domain resmi di authorized domains.
3. Integrasikan SDK klien dan dengarkan perubahan status auth.
4. Di backend, verifikasi ID token dengan Admin SDK pada setiap request.

## Checklist Rilis

- [ ] Verifikasi email dan pemulihan akun teruji.
- [ ] Rules diuji dengan emulator.
- [ ] Domain produksi terdaftar.

## Keamanan (Security)

- Service account key tidak pernah di-commit.

## Catatan Status

- Fitur dan batasan paket berubah; cek dokumentasi resmi Firebase sebelum memilih (dicek 2026).
