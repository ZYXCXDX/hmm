---
id: coding.tech-stack.security.dependency-audit.options
title: "Dependency-Audit Options Catalog"
type: options-catalog
domain: Coding
layer: security
selection_rules: Coding/Tech-Stack/Security/SELECTION-RULES.md
version: 0.1.0
---

# Dependency-Audit — Options Catalog

Audit dependency, image, dan supply chain.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Security/SELECTION-RULES.md`, misalnya:

- Menambah dependency, CVE, SBOM, license check

## Pilihan

### 1. Dependabot

- **Kapan pilih:** Repo di GitHub
- **Kelebihan:** Alert dan PR update otomatis
- **Kekurangan:** PR bisa menumpuk
- **Use case:** Update rutin
- **Referensi:** <https://docs.github.com/code-security>

### 2. Renovate

- **Kapan pilih:** Butuh update fleksibel multi-platform
- **Kelebihan:** Grouping dan schedule rinci
- **Kekurangan:** Konfigurasi lebih banyak
- **Use case:** Monorepo
- **Referensi:** <https://docs.renovatebot.com>

### 3. OSV-Scanner

- **Kapan pilih:** Scan vulnerability open source
- **Kelebihan:** Database OSV, lintas ekosistem
- **Kekurangan:** Fokus vulnerability dan license
- **Use case:** Check di CI
- **Referensi:** <https://google.github.io/osv-scanner/>

### 4. Trivy

- **Kapan pilih:** Scan image, filesystem, IaC
- **Kelebihan:** Serbaguna, menghasilkan SBOM
- **Kekurangan:** Pernah kena supply chain compromise (Maret 2026): pin versi/digest dan verifikasi
- **Use case:** Container pipeline
- **Referensi:** <https://trivy.dev>

### 5. Grype + Syft

- **Kapan pilih:** SBOM dan scan terpisah
- **Kelebihan:** Ringan, output standar
- **Kekurangan:** Dua tool untuk dirangkai
- **Use case:** SBOM release
- **Referensi:** <https://github.com/anchore/grype>

### 6. Snyk

- **Kapan pilih:** Platform terkelola
- **Kelebihan:** Saran remediasi, integrasi IDE
- **Kekurangan:** Berbayar untuk skala
- **Use case:** Organisasi banyak repo
- **Referensi:** <https://snyk.io>

## Perbandingan

| Kriteria | Dependabot | Renovate | OSV-Scanner | Trivy | Grype + Syft | Snyk |
|---|---|---|---|---|---|---|
| Fungsi | Update | Update | Scan | Scan + SBOM | Scan + SBOM | Platform |
| Open source | Core terbuka | Ya | Ya | Ya | Ya | Tidak |
| Ops | Sangat rendah | Rendah | Rendah | Rendah | Rendah | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Dependabot atau Renovate + OSV-Scanner**, alasan: commit lockfile, pin GitHub Actions ke SHA, beri jeda sebelum memakai rilis yang sangat baru.
