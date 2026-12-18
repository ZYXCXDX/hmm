---
id: coding.tech-stack.security.compliance.options
title: "Compliance Options Catalog"
type: options-catalog
domain: Coding
layer: security
selection_rules: Coding/Tech-Stack/Security/SELECTION-RULES.md
version: 0.1.0
---

# Compliance — Options Catalog

Framework dan regulasi (bukan nasihat hukum).

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Security/SELECTION-RULES.md`, misalnya:

- Data pribadi, pembayaran, data kesehatan, atau audit customer

## Pilihan

### 1. UU PDP (UU 27/2022) + PP 33/2026

- **Kapan pilih:** Memproses data pribadi orang Indonesia
- **Kelebihan:** Kewajiban pengendali/prosesor kini dirinci
- **Kekurangan:** PP berlaku mulai Januari 2027; lembaga pengawas belum terbentuk saat ditulis
- **Use case:** Produk untuk user Indonesia
- **Referensi:** <https://peraturan.bpk.go.id>

### 2. GDPR

- **Kapan pilih:** Data subjek di EU/EEA
- **Kelebihan:** Kerangka privacy yang jelas
- **Kekurangan:** Kewajiban dan sanksi berat
- **Use case:** SaaS dengan user EU
- **Referensi:** <https://eur-lex.europa.eu/eli/reg/2016/679/oj>

### 3. ISO/IEC 27001:2022

- **Kapan pilih:** Butuh sertifikasi ISMS
- **Kelebihan:** Diakui internasional
- **Kekurangan:** Proses dan audit berkelanjutan
- **Use case:** B2B enterprise
- **Referensi:** <https://www.iso.org/standard/27001>

### 4. SOC 2

- **Kapan pilih:** Customer (umumnya US) meminta attestation
- **Kelebihan:** Bukti kontrol untuk vendor SaaS
- **Kekurangan:** Laporan attestation, bukan sertifikasi
- **Use case:** SaaS B2B
- **Referensi:** <https://www.aicpa-cima.com>

### 5. PCI DSS 4.0.1

- **Kapan pilih:** Menyimpan/memproses data kartu
- **Kelebihan:** Persyaratan teknis rinci
- **Kekurangan:** Scope luas jika menyentuh data kartu
- **Use case:** Payment; kurangi scope lewat gateway
- **Referensi:** <https://www.pcisecuritystandards.org>

### 6. HIPAA

- **Kapan pilih:** Data kesehatan tercakup di US
- **Kelebihan:** Aturan privacy dan security jelas
- **Kekurangan:** Butuh BAA dengan vendor
- **Use case:** Health tech US
- **Referensi:** <https://www.hhs.gov/hipaa>

## Perbandingan

| Kriteria | UU PDP (UU 27/2022) + PP 33/2026 | GDPR | ISO/IEC 27001:2022 | SOC 2 | PCI DSS 4.0.1 | HIPAA |
|---|---|---|---|---|---|---|
| Jenis | Regulasi ID | Regulasi EU | Standar | Attestation | Standar industri | Regulasi US |
| Wajib | Jika berlaku | Jika berlaku | Sukarela/kontrak | Sukarela/kontrak | Kontraktual | Jika berlaku |
| Bukti | Kepatuhan hukum | Kepatuhan hukum | Sertifikat | Laporan auditor | Assessment | Kepatuhan hukum |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **UU PDP + PP 33/2026 sebagai baseline produk Indonesia**, alasan: tambah framework lain sesuai pasar dan kontrak; konsultasikan ke ahli hukum.
