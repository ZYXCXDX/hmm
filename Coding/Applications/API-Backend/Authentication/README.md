---
id: coding.applications.api-backend.authentication
title: "Authentication dan Authorization"
type: blueprint
domain: Coding
---

# Authentication dan Authorization

## Kapan Pakai

- API punya akun pengguna atau data privat.
- Perlu login antar layanan atau pihak ketiga.

Jangan pakai bila: API publik read-only tanpa data sensitif.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Web app sendiri | Session cookie HttpOnly, Secure, SameSite |
| Mobile / pihak ketiga | OAuth 2.0 / OIDC dengan PKCE |
| Antar service | Client credentials atau mTLS |
| Hash password | Argon2id atau bcrypt |

## Struktur Folder

```text
src/auth/
  routes       # login, logout, refresh, reset
  service      # verifikasi, token/session
  policies     # aturan role dan ownership
  middleware   # cek identitas dan izin
tests/auth/
```

## Langkah Build

1. Pilih: identity provider terkelola atau kelola sendiri.
2. Definisikan role, permission, dan aturan ownership.
3. Implementasi login, logout, reset, verifikasi email.
4. Pasang rate limit dan audit log.
5. Uji kasus negatif: akses data milik orang lain.

## Checklist Rilis

- [ ] Authorization dicek di server pada tiap endpoint.
- [ ] Token punya masa berlaku dan bisa dicabut.
- [ ] Perlindungan CSRF bila memakai cookie.
- [ ] Pesan error tidak membocorkan keberadaan akun.

## Daftar Blueprint

- [Firebase-Auth](Firebase-Auth.md): Login Firebase dengan Admin SDK
- [Supabase-Auth](Supabase-Auth.md): Auth terintegrasi RLS Postgres
- [Google-OAuth](Google-OAuth.md): Sign in with Google (OIDC + PKCE)
- [Clerk-Auth](Clerk-Auth.md): Komponen login siap pakai
- [Auth0](Auth0.md): Identity platform dan SSO enterprise
- [NextAuth](NextAuth.md): Auth.js dan status pengelolaan terbaru
