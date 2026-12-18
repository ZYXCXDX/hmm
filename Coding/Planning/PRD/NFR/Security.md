---
id: coding.planning.prd.nfr.security
title: "Security"
type: requirement
domain: Coding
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

## Template

```text
ID: NFR-SECURITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
