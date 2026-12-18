---
id: coding.tech-stack.security.selection
title: "Security Selection Rules"
type: selection-rules
domain: Coding
---

# Security — Selection Rules

## Tujuan

Mengarahkan task Security ke katalog yang tepat. Keamanan aplikasi, secret, dependency, threat modeling, dan compliance.

## Trigger → Target

| Trigger | Target |
|---|---|
| vulnerability kode, XSS, injection, SAST/DAST, pentest | `Application-Security/options-catalog.md` |
| secret, API key, rotasi, Vault | `Secrets-Management/options-catalog.md` |
| CVE, dependency, SBOM, supply chain | `Dependency-Audit/options-catalog.md` |
| ancaman, design review, STRIDE | `Threat-Modeling/options-catalog.md` |
| UU PDP, GDPR, ISO 27001, SOC 2, PCI DSS | `Compliance/options-catalog.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok atau task ambigu → tanya user tujuan dan constraint. Jika tidak bisa bertanya, default ke `Application-Security/options-catalog.md` dan sebutkan asumsi yang dipakai. Untuk hal yang menyangkut data pribadi atau secret, jangan berasumsi longgar: pilih opsi yang lebih ketat.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
