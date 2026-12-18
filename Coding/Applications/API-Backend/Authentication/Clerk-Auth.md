---
id: coding.applications.api-backend.authentication.clerk-auth
title: "Blueprint Clerk Authentication"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Protocols-and-Tokens/options-catalog.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint Clerk Authentication

## Kapan Pakai

- Frontend React/Next.js butuh komponen login, profil, dan organisasi siap pakai.
- Ingin MFA, sesi, dan manajemen user tanpa membangun UI sendiri.

Jangan pakai bila: Data user wajib berada di infrastruktur sendiri atau alur login perlu kustomisasi sangat dalam.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Frontend | Komponen Clerk (SignIn, UserButton) dan SDK framework |
| Backend | Verifikasi sesi lewat SDK atau JWT |
| Sinkronisasi | Webhook ke database aplikasi |
| Peran | Organizations dan roles |

## Struktur Folder

```text
app/
  middleware               # proteksi rute
  app/(auth)/sign-in
  app/api/webhooks/clerk   # sinkron user
  lib/auth                 # helper ambil user
.env.example
```

## Langkah Build

1. Buat aplikasi di dasbor Clerk dan pilih metode login.
2. Pasang SDK dan middleware untuk melindungi rute.
3. Taruh publishable key di klien dan secret key di server.
4. Buat endpoint webhook dan verifikasi signature untuk sinkron user.

## Checklist Rilis

- [ ] Metode login yang tak terpakai dimatikan.
- [ ] Webhook idempoten dan tervalidasi.
- [ ] Instance produksi terpisah dari dev.

## Keamanan (Security)

- Secret key hanya server-side.

## Catatan Status

- Layanan terkelola pihak ketiga; cek halaman status dan kebijakan data sebelum adopsi (dicek 2026).
