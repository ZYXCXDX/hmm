---
id: coding.planning.prd.nfr.security
title: "Security"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
  - Coding/Tech-Stack/Security/Threat-Modeling/options-catalog.md
  - Coding/Tech-Stack/Security/Dependency-Audit/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
---

# Security

Melindungi data, akun, dan sistem dari akses serta perubahan yang tidak sah.

## Pertanyaan Penggali

- Aset apa yang paling berharga?
- Siapa penyerang yang realistis?
- Di mana trust boundary berada?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Password | Di-hash dengan Argon2id atau bcrypt | Code review |
| Kerentanan critical | Ditambal maks. 7 hari | Dependency scan |
| Login gagal | Dibatasi rate limit | Uji otomatis |

## Praktik yang Disarankan

- Validasi input dan cek authorization di server.
- Simpan secret di secret manager, bukan di repo.
- Terapkan least privilege dan TLS.

## Verifikasi

- Threat modeling untuk fitur sensitif.
- SAST, dependency scan, dan secret scan di CI.

## Hindari

- Mengandalkan validasi di client.
- Membuat algoritma kripto sendiri.

## Auth-Access (Autentikasi dan Kontrol Akses)

Authentication memastikan siapa penggunanya (password, MFA, SSO, passkey); authorization menentukan apa yang boleh dilakukan (RBAC/ABAC, least privilege). Terapkan di sisi server pada setiap request.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUTH-001: Akun admin wajib MFA (contoh).
NFR-SECURITY-AUTH-002: Sesi idle kedaluwarsa dalam 30 menit; token akses berumur maksimum 15 menit (contoh).
NFR-SECURITY-AUTH-003: Percobaan login gagal dibatasi 5 kali per 15 menit (contoh).
```

Checklist:

- [ ] Matriks peran dan hak akses tertulis
- [ ] Otorisasi dicek di server, termasuk antar-tenant (IDOR)
- [ ] Password disimpan dengan hash adaptif (mis. Argon2/bcrypt)
- [ ] Proses reset dan revoke akses diuji

## Encryption-Secrets (Enkripsi dan Pengelolaan Rahasia)

Enkripsi in transit (TLS) dan at rest melindungi data dari penyadapan dan kebocoran media. Secrets (API key, kredensial, kunci) tidak boleh ada di kode atau repo; simpan di secret manager dan rotasi berkala.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-ENC-001: Seluruh trafik memakai TLS; HTTP dialihkan ke HTTPS (contoh).
NFR-SECURITY-ENC-002: Data sensitif di database terenkripsi at rest, kunci dikelola KMS (contoh).
NFR-SECURITY-ENC-003: Secret dirotasi tiap 90 hari dan segera saat dicurigai bocor (contoh).
```

Checklist:

- [ ] Tidak ada secret di repo (diperiksa secret scanning)
- [ ] Daftar data sensitif dan metode enkripsinya ada
- [ ] Prosedur rotasi dan revoke kunci diuji
- [ ] Backup juga terenkripsi

## Threat-Prevention (Pencegahan Ancaman)

Cegah ancaman umum aplikasi web dan API: injection, XSS, CSRF, SSRF, broken access control, dependensi rentan, dan abuse (rate limiting). Gunakan threat modeling dan rujukan seperti OWASP Top 10 serta ASVS.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-THR-001: Tidak ada temuan severity High/Critical terbuka saat rilis (contoh).
NFR-SECURITY-THR-002: Dependensi rentan Critical diperbaiki maksimum 7 hari (contoh).
NFR-SECURITY-THR-003: Endpoint publik dibatasi rate 100 request/menit per IP (contoh).
```

Checklist:

- [ ] Input divalidasi di server dan output di-encode
- [ ] Header keamanan (CSP, HSTS) diatur
- [ ] SAST, dependency scan, dan pentest terjadwal
- [ ] Threat model diperbarui tiap perubahan arsitektur besar

## Audit-Security (Audit Trail dan Pemantauan Keamanan)

Audit trail mencatat siapa melakukan apa, kapan, dan dari mana, terutama untuk aksi sensitif. Log audit harus tidak bisa diubah (tamper-evident) dan disimpan sesuai kebutuhan kepatuhan.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUD-001: Login, perubahan hak akses, dan akses data sensitif tercatat dengan user, waktu, IP (contoh).
NFR-SECURITY-AUD-002: Log audit disimpan 1 tahun, hanya bisa ditambah (append-only) (contoh).
NFR-SECURITY-AUD-003: Alert keamanan ditindaklanjuti dalam 30 menit (contoh).
```

Checklist:

- [ ] Daftar event yang diaudit disepakati
- [ ] Log audit tidak memuat password atau token
- [ ] Akses ke log audit dibatasi
- [ ] Prosedur incident response ada dan dilatih

## Auth-Access (Autentikasi dan Kontrol Akses)

Authentication memastikan siapa penggunanya (password, MFA, SSO, passkey); authorization menentukan apa yang boleh dilakukan (RBAC/ABAC, least privilege). Terapkan di sisi server pada setiap request.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUTH-001: Akun admin wajib MFA (contoh).
NFR-SECURITY-AUTH-002: Sesi idle kedaluwarsa dalam 30 menit; token akses berumur maksimum 15 menit (contoh).
NFR-SECURITY-AUTH-003: Percobaan login gagal dibatasi 5 kali per 15 menit (contoh).
```

Checklist:

- [ ] Matriks peran dan hak akses tertulis
- [ ] Otorisasi dicek di server, termasuk antar-tenant (IDOR)
- [ ] Password disimpan dengan hash adaptif (mis. Argon2/bcrypt)
- [ ] Proses reset dan revoke akses diuji

## Encryption-Secrets (Enkripsi dan Pengelolaan Rahasia)

Enkripsi in transit (TLS) dan at rest melindungi data dari penyadapan dan kebocoran media. Secrets (API key, kredensial, kunci) tidak boleh ada di kode atau repo; simpan di secret manager dan rotasi berkala.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-ENC-001: Seluruh trafik memakai TLS; HTTP dialihkan ke HTTPS (contoh).
NFR-SECURITY-ENC-002: Data sensitif di database terenkripsi at rest, kunci dikelola KMS (contoh).
NFR-SECURITY-ENC-003: Secret dirotasi tiap 90 hari dan segera saat dicurigai bocor (contoh).
```

Checklist:

- [ ] Tidak ada secret di repo (diperiksa secret scanning)
- [ ] Daftar data sensitif dan metode enkripsinya ada
- [ ] Prosedur rotasi dan revoke kunci diuji
- [ ] Backup juga terenkripsi

## Threat-Prevention (Pencegahan Ancaman)

Cegah ancaman umum aplikasi web dan API: injection, XSS, CSRF, SSRF, broken access control, dependensi rentan, dan abuse (rate limiting). Gunakan threat modeling dan rujukan seperti OWASP Top 10 serta ASVS.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-THR-001: Tidak ada temuan severity High/Critical terbuka saat rilis (contoh).
NFR-SECURITY-THR-002: Dependensi rentan Critical diperbaiki maksimum 7 hari (contoh).
NFR-SECURITY-THR-003: Endpoint publik dibatasi rate 100 request/menit per IP (contoh).
```

Checklist:

- [ ] Input divalidasi di server dan output di-encode
- [ ] Header keamanan (CSP, HSTS) diatur
- [ ] SAST, dependency scan, dan pentest terjadwal
- [ ] Threat model diperbarui tiap perubahan arsitektur besar

## Audit-Security (Audit Trail dan Pemantauan Keamanan)

Audit trail mencatat siapa melakukan apa, kapan, dan dari mana, terutama untuk aksi sensitif. Log audit harus tidak bisa diubah (tamper-evident) dan disimpan sesuai kebutuhan kepatuhan.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUD-001: Login, perubahan hak akses, dan akses data sensitif tercatat dengan user, waktu, IP (contoh).
NFR-SECURITY-AUD-002: Log audit disimpan 1 tahun, hanya bisa ditambah (append-only) (contoh).
NFR-SECURITY-AUD-003: Alert keamanan ditindaklanjuti dalam 30 menit (contoh).
```

Checklist:

- [ ] Daftar event yang diaudit disepakati
- [ ] Log audit tidak memuat password atau token
- [ ] Akses ke log audit dibatasi
- [ ] Prosedur incident response ada dan dilatih

## Auth-Access (Autentikasi dan Kontrol Akses)

Authentication memastikan siapa penggunanya (password, MFA, SSO, passkey); authorization menentukan apa yang boleh dilakukan (RBAC/ABAC, least privilege). Terapkan di sisi server pada setiap request.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUTH-001: Akun admin wajib MFA (contoh).
NFR-SECURITY-AUTH-002: Sesi idle kedaluwarsa dalam 30 menit; token akses berumur maksimum 15 menit (contoh).
NFR-SECURITY-AUTH-003: Percobaan login gagal dibatasi 5 kali per 15 menit (contoh).
```

Checklist:

- [ ] Matriks peran dan hak akses tertulis
- [ ] Otorisasi dicek di server, termasuk antar-tenant (IDOR)
- [ ] Password disimpan dengan hash adaptif (mis. Argon2/bcrypt)
- [ ] Proses reset dan revoke akses diuji

## Encryption-Secrets (Enkripsi dan Pengelolaan Rahasia)

Enkripsi in transit (TLS) dan at rest melindungi data dari penyadapan dan kebocoran media. Secrets (API key, kredensial, kunci) tidak boleh ada di kode atau repo; simpan di secret manager dan rotasi berkala.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-ENC-001: Seluruh trafik memakai TLS; HTTP dialihkan ke HTTPS (contoh).
NFR-SECURITY-ENC-002: Data sensitif di database terenkripsi at rest, kunci dikelola KMS (contoh).
NFR-SECURITY-ENC-003: Secret dirotasi tiap 90 hari dan segera saat dicurigai bocor (contoh).
```

Checklist:

- [ ] Tidak ada secret di repo (diperiksa secret scanning)
- [ ] Daftar data sensitif dan metode enkripsinya ada
- [ ] Prosedur rotasi dan revoke kunci diuji
- [ ] Backup juga terenkripsi

## Threat-Prevention (Pencegahan Ancaman)

Cegah ancaman umum aplikasi web dan API: injection, XSS, CSRF, SSRF, broken access control, dependensi rentan, dan abuse (rate limiting). Gunakan threat modeling dan rujukan seperti OWASP Top 10 serta ASVS.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-THR-001: Tidak ada temuan severity High/Critical terbuka saat rilis (contoh).
NFR-SECURITY-THR-002: Dependensi rentan Critical diperbaiki maksimum 7 hari (contoh).
NFR-SECURITY-THR-003: Endpoint publik dibatasi rate 100 request/menit per IP (contoh).
```

Checklist:

- [ ] Input divalidasi di server dan output di-encode
- [ ] Header keamanan (CSP, HSTS) diatur
- [ ] SAST, dependency scan, dan pentest terjadwal
- [ ] Threat model diperbarui tiap perubahan arsitektur besar

## Audit-Security (Audit Trail dan Pemantauan Keamanan)

Audit trail mencatat siapa melakukan apa, kapan, dan dari mana, terutama untuk aksi sensitif. Log audit harus tidak bisa diubah (tamper-evident) dan disimpan sesuai kebutuhan kepatuhan.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUD-001: Login, perubahan hak akses, dan akses data sensitif tercatat dengan user, waktu, IP (contoh).
NFR-SECURITY-AUD-002: Log audit disimpan 1 tahun, hanya bisa ditambah (append-only) (contoh).
NFR-SECURITY-AUD-003: Alert keamanan ditindaklanjuti dalam 30 menit (contoh).
```

Checklist:

- [ ] Daftar event yang diaudit disepakati
- [ ] Log audit tidak memuat password atau token
- [ ] Akses ke log audit dibatasi
- [ ] Prosedur incident response ada dan dilatih

## Auth-Access (Autentikasi dan Kontrol Akses)

Authentication memastikan siapa penggunanya (password, MFA, SSO, passkey); authorization menentukan apa yang boleh dilakukan (RBAC/ABAC, least privilege). Terapkan di sisi server pada setiap request.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUTH-001: Akun admin wajib MFA (contoh).
NFR-SECURITY-AUTH-002: Sesi idle kedaluwarsa dalam 30 menit; token akses berumur maksimum 15 menit (contoh).
NFR-SECURITY-AUTH-003: Percobaan login gagal dibatasi 5 kali per 15 menit (contoh).
```

Checklist:

- [ ] Matriks peran dan hak akses tertulis
- [ ] Otorisasi dicek di server, termasuk antar-tenant (IDOR)
- [ ] Password disimpan dengan hash adaptif (mis. Argon2/bcrypt)
- [ ] Proses reset dan revoke akses diuji

## Encryption-Secrets (Enkripsi dan Pengelolaan Rahasia)

Enkripsi in transit (TLS) dan at rest melindungi data dari penyadapan dan kebocoran media. Secrets (API key, kredensial, kunci) tidak boleh ada di kode atau repo; simpan di secret manager dan rotasi berkala.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-ENC-001: Seluruh trafik memakai TLS; HTTP dialihkan ke HTTPS (contoh).
NFR-SECURITY-ENC-002: Data sensitif di database terenkripsi at rest, kunci dikelola KMS (contoh).
NFR-SECURITY-ENC-003: Secret dirotasi tiap 90 hari dan segera saat dicurigai bocor (contoh).
```

Checklist:

- [ ] Tidak ada secret di repo (diperiksa secret scanning)
- [ ] Daftar data sensitif dan metode enkripsinya ada
- [ ] Prosedur rotasi dan revoke kunci diuji
- [ ] Backup juga terenkripsi

## Threat-Prevention (Pencegahan Ancaman)

Cegah ancaman umum aplikasi web dan API: injection, XSS, CSRF, SSRF, broken access control, dependensi rentan, dan abuse (rate limiting). Gunakan threat modeling dan rujukan seperti OWASP Top 10 serta ASVS.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-THR-001: Tidak ada temuan severity High/Critical terbuka saat rilis (contoh).
NFR-SECURITY-THR-002: Dependensi rentan Critical diperbaiki maksimum 7 hari (contoh).
NFR-SECURITY-THR-003: Endpoint publik dibatasi rate 100 request/menit per IP (contoh).
```

Checklist:

- [ ] Input divalidasi di server dan output di-encode
- [ ] Header keamanan (CSP, HSTS) diatur
- [ ] SAST, dependency scan, dan pentest terjadwal
- [ ] Threat model diperbarui tiap perubahan arsitektur besar

## Audit-Security (Audit Trail dan Pemantauan Keamanan)

Audit trail mencatat siapa melakukan apa, kapan, dan dari mana, terutama untuk aksi sensitif. Log audit harus tidak bisa diubah (tamper-evident) dan disimpan sesuai kebutuhan kepatuhan.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-SECURITY-AUD-001: Login, perubahan hak akses, dan akses data sensitif tercatat dengan user, waktu, IP (contoh).
NFR-SECURITY-AUD-002: Log audit disimpan 1 tahun, hanya bisa ditambah (append-only) (contoh).
NFR-SECURITY-AUD-003: Alert keamanan ditindaklanjuti dalam 30 menit (contoh).
```

Checklist:

- [ ] Daftar event yang diaudit disepakati
- [ ] Log audit tidak memuat password atau token
- [ ] Akses ke log audit dibatasi
- [ ] Prosedur incident response ada dan dilatih

## Template

```text
ID: NFR-SECURITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
