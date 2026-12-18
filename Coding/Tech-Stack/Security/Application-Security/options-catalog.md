---
id: coding.tech-stack.security.application-security.options
title: "Application-Security Options Catalog"
type: options-catalog
domain: Coding
layer: security
selection_rules: Coding/Tech-Stack/Security/SELECTION-RULES.md
version: 0.1.0
---

# Application-Security — Options Catalog

Kontrol keamanan aplikasi dan alat scanning.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Security/SELECTION-RULES.md`, misalnya:

- Review keamanan, input tidak tepercaya, SAST/DAST

## Pilihan

### 1. OWASP Top 10 + ASVS

- **Kapan pilih:** Acuan kebutuhan dan review
- **Kelebihan:** Netral vendor; ASVS 5.0 bisa jadi checklist
- **Kekurangan:** Bukan tool otomatis
- **Use case:** Security requirement
- **Referensi:** <https://owasp.org>

### 2. Semgrep

- **Kapan pilih:** SAST dengan custom rule
- **Kelebihan:** Cepat, rule mudah ditulis
- **Kekurangan:** Analisis lanjut sebagian di produk berbayar
- **Use case:** Check di PR
- **Referensi:** <https://semgrep.dev>

### 3. CodeQL

- **Kapan pilih:** Analisis data flow mendalam
- **Kelebihan:** Query kuat, terintegrasi GitHub
- **Kekurangan:** Repo private butuh lisensi GitHub Code Security
- **Use case:** Code scanning
- **Referensi:** <https://codeql.github.com>

### 4. ZAP

- **Kapan pilih:** DAST aplikasi berjalan
- **Kelebihan:** Open source, bisa diotomasi
- **Kekurangan:** False positive; scan aktif hanya pada target yang diizinkan
- **Use case:** Scan staging
- **Referensi:** <https://www.zaproxy.org>

### 5. Burp Suite

- **Kapan pilih:** Pentest manual
- **Kelebihan:** Proxy dan tooling lengkap
- **Kekurangan:** Butuh keahlian
- **Use case:** Audit mendalam
- **Referensi:** <https://portswigger.net>

### 6. Framework built-in + WAF

- **Kapan pilih:** Proteksi dasar runtime
- **Kelebihan:** CSRF, escaping, rate limit, rule WAF
- **Kekurangan:** WAF bukan pengganti perbaikan kode
- **Use case:** Aplikasi publik
- **Referensi:** <https://cheatsheetseries.owasp.org>

## Perbandingan

| Kriteria | OWASP Top 10 + ASVS | Semgrep | CodeQL | ZAP | Burp Suite | Framework built-in + WAF |
|---|---|---|---|---|---|---|
| Jenis | Standar | SAST | SAST | DAST | Manual | Runtime |
| Otomasi | Tidak | Tinggi | Tinggi | Sedang | Rendah | Tinggi |
| Tahap | Desain/review | PR | PR | Staging | Audit | Production |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **OWASP ASVS sebagai acuan + Semgrep atau CodeQL di CI**, alasan: cegah di PR; gunakan OWASP Top 10:2025 untuk awareness.
