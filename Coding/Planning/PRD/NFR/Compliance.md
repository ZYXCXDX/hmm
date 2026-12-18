---
id: coding.planning.prd.nfr.compliance
title: "Compliance"
type: requirement
domain: Coding
---

# Compliance

Mencatat regulasi, standar, dan kewajiban kontrak yang membatasi desain.

## Pertanyaan Penggali

- Di negara mana pengguna dan data berada?
- Apakah ada data kesehatan, keuangan, atau anak?
- Siapa yang menyetujui interpretasi legal?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Data pribadi | Sesuai UU PDP (Indonesia) | Checklist legal |
| Audit log | Disimpan 1 tahun | Konfigurasi logging |
| Consent | Tercatat dengan waktu dan versi kebijakan | Query database |

## Praktik yang Disarankan

- Petakan tiap kewajiban ke requirement dan owner.
- Simpan bukti (evidence) di satu tempat.
- Konsultasikan hal yang ambigu ke ahli hukum.

## Verifikasi

- Review checklist sebelum rilis major.
- Audit internal terjadwal.

## Hindari

- Menyalin daftar standar tanpa menilai relevansinya.
- Mengurus compliance setelah produk jadi.

## Template

```text
ID: NFR-COMPLIANCE-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
