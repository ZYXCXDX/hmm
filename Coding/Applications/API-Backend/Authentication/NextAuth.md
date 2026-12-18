---
id: coding.applications.api-backend.authentication.nextauth
title: "Blueprint NextAuth / Auth.js"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Protocols-and-Tokens/options-catalog.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint NextAuth / Auth.js

## Kapan Pakai

- Aplikasi Next.js (atau framework lain) yang ingin auth di kode sendiri tanpa vendor SaaS.
- Memakai database sendiri melalui adapter.

Jangan pakai bila: Memulai proyek baru; pengelola Auth.js sendiri menyarankan Better Auth untuk proyek baru.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Library | Auth.js (dahulu NextAuth.js) |
| Provider | OAuth/OIDC, credentials, email |
| Sesi | JWT atau database session |
| Alternatif | Better Auth (pengelola Auth.js sejak 2025) |

## Struktur Folder

```text
app/
  auth.ts                          # provider + adapter
  app/api/auth/[...nextauth]/route
  middleware.ts                    # proteksi rute
  prisma/schema                    # tabel adapter
```

## Langkah Build

1. Putuskan memakai Auth.js atau Better Auth untuk proyek baru.
2. Konfigurasi provider dan secret sesi.
3. Pasang adapter database bila butuh akun/sesi tersimpan.
4. Proteksi rute lewat middleware dan cek sesi di server.

## Checklist Rilis

- [ ] AUTH_SECRET kuat dan unik per environment.
- [ ] Host/URL tepercaya dikonfigurasi benar.
- [ ] Rencana pembaruan dan migrasi ada.

## Keamanan (Security)

- Jangan taruh data sensitif di JWT sesi.

## Catatan Status

- Diumumkan 22 Sep 2025: Auth.js dikelola tim Better Auth; pengguna lama tetap mendapat patch keamanan, proyek baru disarankan ke Better Auth.
