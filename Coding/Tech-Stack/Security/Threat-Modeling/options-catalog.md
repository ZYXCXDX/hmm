---
id: coding.tech-stack.security.threat-modeling.options
title: "Threat-Modeling Options Catalog"
type: options-catalog
domain: Coding
layer: security
selection_rules: Coding/Tech-Stack/Security/SELECTION-RULES.md
version: 0.1.0
---

# Threat-Modeling — Options Catalog

Metode dan tool untuk menemukan ancaman sejak desain.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Security/SELECTION-RULES.md`, misalnya:

- Fitur sensitif baru, perubahan arsitektur, review desain

## Pilihan

### 1. STRIDE

- **Kapan pilih:** Metode umum untuk sistem software
- **Kelebihan:** Sistematis per komponen/data flow
- **Kekurangan:** Daftar ancaman bisa panjang
- **Use case:** Review API dan auth
- **Referensi:** <https://learn.microsoft.com/azure/security/develop/threat-modeling-tool-threats>

### 2. LINDDUN

- **Kapan pilih:** Fokus privacy
- **Kelebihan:** Menangkap risiko data pribadi
- **Kekurangan:** Kurang dikenal
- **Use case:** Sistem pengolah PII
- **Referensi:** <https://linddun.org>

### 3. OWASP Threat Dragon

- **Kapan pilih:** Diagram threat model open source
- **Kelebihan:** Gratis, model bisa disimpan di repo
- **Kekurangan:** Fitur lebih sederhana
- **Use case:** Tim kecil
- **Referensi:** <https://owasp.org/www-project-threat-dragon/>

### 4. Microsoft Threat Modeling Tool

- **Kapan pilih:** Tim di Windows/Azure
- **Kelebihan:** Template STRIDE otomatis
- **Kekurangan:** Hanya Windows
- **Use case:** Sistem berbasis Azure
- **Referensi:** <https://learn.microsoft.com/azure/security/develop/threat-modeling-tool>

### 5. pytm

- **Kapan pilih:** Threat model as code
- **Kelebihan:** Versioned, bisa di CI
- **Kekurangan:** Perlu menulis Python
- **Use case:** Tim developer
- **Referensi:** <https://github.com/OWASP/pytm>

### 6. Four-question workshop

- **Kapan pilih:** Sesi ringan 30-60 menit
- **Kelebihan:** Apa dibuat, apa bisa salah, apa tindakan, cukupkah
- **Kekurangan:** Bergantung fasilitator
- **Use case:** Design review fitur
- **Referensi:** <https://www.threatmodelingmanifesto.org>

## Perbandingan

| Kriteria | STRIDE | LINDDUN | OWASP Threat Dragon | Microsoft Threat Modeling Tool | pytm | Four-question workshop |
|---|---|---|---|---|---|---|
| Jenis | Metode | Metode | Tool | Tool | Tool | Praktik |
| Upaya | Sedang | Sedang | Rendah | Rendah-sedang | Sedang | Rendah |
| Fokus | Security | Privacy | Diagram | STRIDE | As code | Diskusi |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Four-question workshop + STRIDE**, alasan: cukup ringan untuk benar-benar dilakukan; tambah LINDDUN bila ada data pribadi.
