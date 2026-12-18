---
id: coding.tech-stack.infrastructure.devops-and-cicd.options
title: "DevOps-and-CICD Options Catalog"
type: options-catalog
domain: Coding
layer: infrastructure
selection_rules: Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md
version: 0.1.0
---

# DevOps-and-CICD — Options Catalog

CI/CD, GitOps, dan Infrastructure as Code.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Infrastructure/SELECTION-RULES.md`, misalnya:

- Otomasi build, test, deploy
- Provisioning infrastruktur yang reproducible

## Pilihan

### 1. GitHub Actions

- **Kapan pilih:** Repo di GitHub
- **Kelebihan:** Terintegrasi, marketplace luas
- **Kekurangan:** Action pihak ketiga harus di-pin ke commit SHA
- **Use case:** CI/CD mayoritas project
- **Referensi:** <https://docs.github.com/actions>

### 2. GitLab CI/CD

- **Kapan pilih:** Repo di GitLab atau self-host
- **Kelebihan:** Pipeline, registry, security terpadu
- **Kekurangan:** Terikat GitLab
- **Use case:** Organisasi self-managed
- **Referensi:** <https://docs.gitlab.com/ci/>

### 3. Jenkins

- **Kapan pilih:** Pipeline existing atau kebutuhan sangat custom
- **Kelebihan:** Fleksibel, self-host
- **Kekurangan:** Beban maintenance dan plugin
- **Use case:** Enterprise legacy
- **Referensi:** <https://www.jenkins.io>

### 4. Argo CD

- **Kapan pilih:** GitOps di Kubernetes
- **Kelebihan:** Sinkronisasi deklaratif, UI jelas
- **Kekurangan:** Hanya untuk Kubernetes; perlu CI terpisah
- **Use case:** Deploy multi-cluster
- **Referensi:** <https://argo-cd.readthedocs.io>

### 5. OpenTofu

- **Kapan pilih:** IaC open source
- **Kelebihan:** Fork Terraform di bawah Linux Foundation, lisensi MPL
- **Kekurangan:** Fitur bisa divergen dari Terraform
- **Use case:** Provisioning cloud
- **Referensi:** <https://opentofu.org>

### 6. Terraform

- **Kapan pilih:** Sudah memakai ekosistem HashiCorp
- **Kelebihan:** Provider sangat luas
- **Kekurangan:** Lisensi BSL; CDKTF sudah deprecated
- **Use case:** Multi-cloud IaC
- **Referensi:** <https://developer.hashicorp.com/terraform>

### 7. Pulumi

- **Kapan pilih:** IaC dengan bahasa pemrograman
- **Kelebihan:** TypeScript, Python, Go, dll.
- **Kekurangan:** State dan abstraksi perlu disiplin
- **Use case:** Tim developer-centric
- **Referensi:** <https://www.pulumi.com>

## Perbandingan

| Kriteria | GitHub Actions | GitLab CI/CD | Jenkins | Argo CD | OpenTofu | Terraform | Pulumi |
|---|---|---|---|---|---|---|---|
| Peran | CI/CD | CI/CD | CI/CD | CD GitOps | IaC | IaC | IaC |
| Self-host | Runner | Ya | Ya | Ya | CLI | CLI | CLI |
| Lisensi inti | Layanan | Open core | MIT | Apache 2.0 | MPL 2.0 | BSL | Apache 2.0 |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **GitHub Actions (atau GitLab CI sesuai repo) + OpenTofu**, alasan: dekat dengan repo dan IaC tetap open source.
