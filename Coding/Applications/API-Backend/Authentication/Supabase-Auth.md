---
id: coding.applications.api-backend.authentication.supabase-auth
title: "Blueprint Supabase Auth"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Protocols-and-Tokens/options-catalog.md
  - Coding/Tech-Stack/Database/Relational-SQL/options-catalog.md
---

# Blueprint Supabase Auth

## Kapan Pakai

- Memakai Postgres Supabase dan ingin login terintegrasi dengan Row Level Security.
- Butuh email/password, magic link, OAuth, dan MFA tanpa membangun sendiri.

Jangan pakai bila: Butuh SSO enterprise kompleks sejak awal atau data user harus berada di luar Postgres Supabase.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Klien | supabase-js atau SDK mobile |
| Server | Helper SSR untuk Next.js/SvelteKit/Remix |
| Otorisasi | Row Level Security berbasis auth.uid() |
| Sesi | JWT dengan refresh token |

## Struktur Folder

```text
app/
  src/lib/supabase/   # klien browser + server
  src/middleware      # refresh sesi
supabase/
  migrations/         # tabel + policy RLS
  config.toml
```

## Langkah Build

1. Buat project, atur URL redirect dan provider OAuth.
2. Pasang klien SSR agar sesi tersimpan di cookie.
3. Buat tabel profil yang terhubung ke auth.users lewat trigger.
4. Aktifkan RLS di semua tabel dan tulis policy.

## Checklist Rilis

- [ ] RLS aktif pada setiap tabel yang terekspos.
- [ ] Redirect URL dibatasi ke domain sendiri.
- [ ] Konfirmasi email dan rate limit login aktif.

## Keamanan (Security)

- Service role key hanya di server, tidak pernah di klien.

## Catatan Status

- Komponen Auth Supabase bersifat open source sehingga bisa self-host; cek dokumentasi resmi untuk fitur terkini.
