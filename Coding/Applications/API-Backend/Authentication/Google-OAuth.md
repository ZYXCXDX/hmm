---
id: coding.applications.api-backend.authentication.google-oauth
title: "Blueprint Google OAuth (Sign in with Google)"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Protocols-and-Tokens/options-catalog.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint Google OAuth (Sign in with Google)

## Kapan Pakai

- Pengguna ingin masuk dengan akun Google tanpa password baru.
- Aplikasi perlu mengakses API Google (Drive, Calendar) atas nama user.

Jangan pakai bila: Pengguna target tidak umum memakai Google; pertimbangkan provider netral atau SSO.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Protokol | OpenID Connect di atas OAuth 2.0 (Authorization Code + PKCE) |
| Konsol | Google Cloud Console: consent screen + client ID |
| Library | Google Identity Services atau library OIDC backend |
| Sesi | Cookie HttpOnly dari server sendiri |

## Struktur Folder

```text
app/
  routes/auth/login      # redirect ke Google
  routes/auth/callback   # tukar code, verifikasi ID token
  services/session
  config/oauth           # client id dari env
```

## Langkah Build

1. Buat project di Google Cloud dan atur OAuth consent screen.
2. Buat client ID dan daftarkan redirect URI persis.
3. Pakai Authorization Code flow dengan PKCE dan parameter state.
4. Di callback, verifikasi ID token (iss, aud, exp, nonce).

## Checklist Rilis

- [ ] Scope minimum dan consent screen lengkap.
- [ ] Redirect URI hanya HTTPS produksi.
- [ ] Alur logout dan pencabutan akses teruji.

## Keamanan (Security)

- Client secret disimpan di secret manager.

## Catatan Status

- Scope sensitif dapat memerlukan verifikasi aplikasi oleh Google; cek kebijakan terbaru sebelum rilis publik.
