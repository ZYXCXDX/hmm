---
id: coding.tech-stack.security.secrets-management.options
title: "Secrets-Management Options Catalog"
type: options-catalog
domain: Coding
layer: security
selection_rules: Coding/Tech-Stack/Security/SELECTION-RULES.md
version: 0.1.0
---

# Secrets-Management — Options Catalog

Penyimpanan, distribusi, rotasi, dan deteksi secret.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Security/SELECTION-RULES.md`, misalnya:

- API key, password, certificate, token di aplikasi atau CI

## Pilihan

### 1. Cloud secret manager

- **Kapan pilih:** Sudah di AWS/GCP/Azure
- **Kelebihan:** IAM terintegrasi, audit, ops rendah
- **Kekurangan:** Lock-in per cloud
- **Use case:** Secret aplikasi cloud
- **Referensi:** <https://aws.amazon.com/secrets-manager/>

### 2. HashiCorp Vault

- **Kapan pilih:** Dynamic secret dan kebijakan kompleks
- **Kelebihan:** Matang, banyak engine
- **Kekurangan:** Lisensi BSL; ops berat
- **Use case:** Enterprise
- **Referensi:** <https://developer.hashicorp.com/vault>

### 3. OpenBao

- **Kapan pilih:** Ingin alternatif Vault open source
- **Kelebihan:** Fork di bawah Linux Foundation, MPL
- **Kekurangan:** Ekosistem dan fitur bisa berbeda
- **Use case:** Self-host
- **Referensi:** <https://openbao.org>

### 4. Infisical

- **Kapan pilih:** Secret management ramah developer
- **Kelebihan:** UI, sync ke CI, bisa self-host
- **Kekurangan:** Sebagian fitur berbayar
- **Use case:** Tim kecil-menengah
- **Referensi:** <https://infisical.com>

### 5. SOPS

- **Kapan pilih:** Secret terenkripsi di Git
- **Kelebihan:** Sederhana, cocok GitOps, pakai age/KMS
- **Kekurangan:** Rotasi dan akses manual
- **Use case:** Config Kubernetes
- **Referensi:** <https://github.com/getsops/sops>

### 6. OIDC federation (CI)

- **Kapan pilih:** CI mengakses cloud
- **Kelebihan:** Tanpa long-lived key
- **Kekurangan:** Trust policy harus sempit
- **Use case:** Deploy dari GitHub Actions
- **Referensi:** <https://docs.github.com/actions>

### 7. Betterleaks / Gitleaks

- **Kapan pilih:** Deteksi secret bocor
- **Kelebihan:** Mudah di pre-commit dan CI; Betterleaks penerus dari pembuat Gitleaks
- **Kekurangan:** Deteksi bukan remediasi; tetap rotasi
- **Use case:** Scan repo dan history
- **Referensi:** <https://github.com/betterleaks/betterleaks>

## Perbandingan

| Kriteria | Cloud secret manager | HashiCorp Vault | OpenBao | Infisical | SOPS | OIDC federation (CI) | Betterleaks / Gitleaks |
|---|---|---|---|---|---|---|---|
| Peran | Store | Store | Store | Store | Enkripsi file | Akses tanpa key | Scanner |
| Self-host | Tidak | Ya | Ya | Ya | Ya | - | Ya |
| Ops | Rendah | Tinggi | Tinggi | Sedang | Rendah | Rendah | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Secret manager milik cloud + OIDC federation + secret scanning**, alasan: secret tidak pernah di-commit; yang bocor wajib dirotasi.
