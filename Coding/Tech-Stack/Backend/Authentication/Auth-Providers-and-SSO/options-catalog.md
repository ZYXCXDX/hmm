---
id: coding.tech-stack.backend.authentication.auth-providers-and-sso.options
title: "Auth-Providers-and-SSO Options Catalog"
type: options-catalog
domain: Coding
layer: application-logic
selection_rules: Coding/Tech-Stack/Backend/SELECTION-RULES.md
version: 0.1.0
---

# Auth-Providers-and-SSO — Options Catalog

Library, identity provider, dan layanan auth.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Backend/SELECTION-RULES.md`, misalnya:

- Memilih managed vs self-hosted auth
- Butuh social login, SSO B2B, atau multi-tenant

## Pilihan

### 1. Better Auth

- **Kapan pilih:** Auth di aplikasi TypeScript, data user di database sendiri
- **Kelebihan:** Framework-agnostic, plugin 2FA/organization; kini juga merawat Auth.js
- **Kekurangan:** Operasional dan keamanan tetap tanggung jawab tim
- **Use case:** SaaS full-stack TypeScript
- **Referensi:** <https://www.better-auth.com>

### 2. Auth0

- **Kapan pilih:** Managed CIAM dengan fitur luas
- **Kelebihan:** SSO, MFA, banyak SDK
- **Kekurangan:** Vendor lock-in; biaya tumbuh dengan user
- **Use case:** B2C/B2B tanpa tim identity
- **Referensi:** <https://auth0.com>

### 3. Clerk

- **Kapan pilih:** Ingin UI auth siap pakai di React/Next.js
- **Kelebihan:** Integrasi cepat, component UI
- **Kekurangan:** Data user di vendor
- **Use case:** MVP dan SaaS awal
- **Referensi:** <https://clerk.com>

### 4. Keycloak

- **Kapan pilih:** Self-host IdP lengkap
- **Kelebihan:** Open source, OIDC/SAML, federasi LDAP
- **Kekurangan:** Operasional dan upgrade perlu effort
- **Use case:** Enterprise, on-premise
- **Referensi:** <https://www.keycloak.org>

### 5. authentik

- **Kapan pilih:** Self-host SSO untuk tim kecil-menengah
- **Kelebihan:** UI ramah, mendukung banyak protocol
- **Kekurangan:** Sebagian fitur khusus edisi enterprise
- **Use case:** SSO tool internal
- **Referensi:** <https://goauthentik.io>

### 6. Supabase Auth

- **Kapan pilih:** Sudah memakai Supabase/Postgres
- **Kelebihan:** Terintegrasi Row Level Security
- **Kekurangan:** Paling pas di ekosistem Supabase
- **Use case:** Aplikasi dengan backend Supabase
- **Referensi:** <https://supabase.com/docs/guides/auth>

## Perbandingan

| Kriteria | Better Auth | Auth0 | Clerk | Keycloak | authentik | Supabase Auth |
|---|---|---|---|---|---|---|
| Model | Library | Managed | Managed | Self-host | Self-host | Managed/self-host |
| Data user | Database sendiri | Vendor | Vendor | Sendiri | Sendiri | Postgres project |
| Beban ops | Sedang | Rendah | Rendah | Tinggi | Sedang | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Better Auth (TypeScript) atau Keycloak (enterprise self-host)**, alasan: sesuaikan dengan siapa yang sanggup mengoperasikan.

## Catatan Status (per Desember 2026)

- Lucia sudah deprecated sebagai library (kini materi belajar).
- Auth.js masih berjalan di bawah tim Better Auth; untuk project baru arahkan ke Better Auth.
