---
id: coding.applications.api-backend.authentication.auth0
title: "Blueprint Auth0"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Protocols-and-Tokens/options-catalog.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint Auth0

## Kapan Pakai

- Butuh identity platform matang: SSO enterprise, SAML, federasi, banyak koneksi.
- Banyak aplikasi dan API berbagi satu penyedia identitas.

Jangan pakai bila: Aplikasi kecil dengan kebutuhan login sederhana yang cukup dengan opsi lebih ringan.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Platform | Auth0 (bagian dari Okta) dengan Universal Login |
| SDK | SDK per bahasa/framework (SPA, web, API) |
| Otorisasi | Roles/permissions, API audience, scopes |
| Kustom | Actions untuk logika saat login |

## Struktur Folder

```text
app/
  src/auth/             # konfigurasi SDK
api/
  middleware/checkJwt   # audience + issuer
infra/auth0/            # konfigurasi tenant as code
.env.example
```

## Langkah Build

1. Buat tenant terpisah untuk dev, staging, dan produksi.
2. Daftarkan Application dan API dengan audience.
3. Pakai Universal Login dengan Authorization Code + PKCE.
4. Validasi access token di API (JWKS, iss, aud, exp).

## Checklist Rilis

- [ ] Callback dan logout URL dibatasi.
- [ ] MFA dan proteksi brute-force dipertimbangkan.
- [ ] Log tenant dialirkan ke monitoring.

## Keamanan (Security)

- Hindari menyimpan token di localStorage bila bisa.

## Catatan Status

- Auth0 dimiliki Okta; nama produk dan paket dapat berubah, cek dokumentasi resmi (dicek 2026).
