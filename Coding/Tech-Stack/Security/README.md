---
id: coding.tech-stack.security.readme
title: "Security — Index"
type: readme
domain: Coding
---

# Security

Keamanan aplikasi, secret, dependency, threat modeling, dan compliance.

## Daftar Isi

| File | Tipe | Deskripsi |
|---|---|---|
| `SELECTION-RULES.md` | rules | Aturan routing layer ini |
| `Application-Security/options-catalog.md` | katalog | Keamanan aplikasi |
| `Secrets-Management/options-catalog.md` | katalog | Manajemen secret |
| `Dependency-Audit/options-catalog.md` | katalog | Audit dependency |
| `Threat-Modeling/options-catalog.md` | katalog | Threat modeling |
| `Compliance/options-catalog.md` | katalog | Compliance |

## Kapan Pakai

- Task menyentuh: vulnerability kode, XSS, injection, SAST/DAST, pentest
- Task menyentuh: secret, API key, rotasi, Vault
- Task menyentuh: CVE, dependency, SBOM, supply chain
- Task menyentuh: ancaman, design review, STRIDE
- Task menyentuh: UU PDP, GDPR, ISO 27001, SOC 2, PCI DSS

## Cross-Link

- `Coding/Tech-Stack/SELECTION-RULES.md`
- `Coding/Tech-Stack/README.md`

## Aturan Kontribusi

- Wajib frontmatter (lihat `_meta/templates/frontmatter-spec.md`)
- Katalog mengikuti `_meta/templates/options-catalog.template.md`
- Cek ulang status maintenance dan lisensi tool saat memperbarui; tanpa angka harga
