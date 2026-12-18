---
id: coding.tech-stack.backend.authentication.auth-protocols-and-tokens.options
title: "Auth-Protocols-and-Tokens Options Catalog"
type: options-catalog
domain: Coding
layer: application-logic
selection_rules: Coding/Tech-Stack/Backend/SELECTION-RULES.md
version: 0.1.0
---

# Auth-Protocols-and-Tokens — Options Catalog

Protocol, session, dan token untuk authentication serta authorization.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Backend/SELECTION-RULES.md`, misalnya:

- Task menyebut login, session, JWT, OAuth, SSO, API key, passkey

## Pilihan

### 1. Server session + cookie

- **Kapan pilih:** Web app first-party
- **Kelebihan:** Mudah di-revoke, data tidak terekspos ke klien
- **Kekurangan:** Butuh session store dan proteksi CSRF
- **Use case:** Aplikasi web monolith atau BFF
- **Referensi:** <https://owasp.org/www-project-cheat-sheets/>

### 2. OAuth 2.1 / OAuth 2.0 + PKCE

- **Kapan pilih:** Delegasi akses ke API
- **Kelebihan:** Standar luas; PKCE melindungi authorization code
- **Kekurangan:** OAuth 2.1 masih draft IETF; flow harus benar
- **Use case:** SPA, mobile, integrasi pihak ketiga
- **Referensi:** <https://oauth.net/2.1/>

### 3. OpenID Connect

- **Kapan pilih:** Login federasi di atas OAuth
- **Kelebihan:** ID token standar, interoperabel
- **Kekurangan:** Validasi token wajib teliti
- **Use case:** Login with Google, SSO
- **Referensi:** <https://openid.net>

### 4. JWT access token

- **Kapan pilih:** Verifikasi stateless antar service
- **Kelebihan:** Tidak perlu lookup tiap request
- **Kekurangan:** Sulit di-revoke; harus short-lived dan cek alg, iss, aud, exp
- **Use case:** Service-to-service, API gateway
- **Referensi:** <https://datatracker.ietf.org/doc/html/rfc7519>

### 5. Passkeys (WebAuthn)

- **Kapan pilih:** Login tahan phishing
- **Kelebihan:** Tanpa password, kuat
- **Kekurangan:** Perlu alur recovery dan fallback
- **Use case:** Akun bernilai tinggi, MFA
- **Referensi:** <https://www.w3.org/TR/webauthn/>

### 6. SAML 2.0

- **Kapan pilih:** Customer enterprise mensyaratkannya
- **Kelebihan:** Didukung banyak IdP korporat
- **Kekurangan:** XML kompleks, rawan salah konfigurasi
- **Use case:** SSO B2B
- **Referensi:** <https://www.oasis-open.org>

## Perbandingan

| Kriteria | Server session + cookie | OAuth 2.1 / OAuth 2.0 + PKCE | OpenID Connect | JWT access token | Passkeys (WebAuthn) | SAML 2.0 |
|---|---|---|---|---|---|---|
| Stateful | Ya | Tergantung | Tergantung | Tidak | Tidak | Tergantung |
| Revocation | Mudah | Via server | Via IdP | Sulit | Mudah (hapus credential) | Via IdP |
| Fokus | Sesi web | Authorization | Authentication | Format token | Authentication | SSO |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Server session untuk web first-party; OIDC + PKCE untuk federasi**, alasan: sederhana dan aman; hindari implicit flow dan password grant, jangan simpan token sensitif di localStorage.
