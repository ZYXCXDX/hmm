---
id: coding.planning.prd.nfr.privacy
title: "Privacy"
type: requirement
domain: Coding
---

# Privacy

Mengatur data pribadi: dikumpulkan seperlunya, dipakai sesuai tujuan, bisa dihapus.

## Pertanyaan Penggali

- Data pribadi apa saja yang disimpan dan untuk apa?
- Siapa yang boleh mengaksesnya?
- Kapan data dihapus?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Data minimization | Tiap field punya tujuan tertulis | Data inventory |
| Permintaan hapus | Selesai maks. 14 hari | Tiket permintaan |
| Akses data sensitif | Tercatat di audit log | Audit log |

## Praktik yang Disarankan

- Buat data inventory dan klasifikasi.
- Mask atau anonymize data di non-produksi.
- Sediakan export dan delete untuk pemilik data.

## Verifikasi

- Uji alur hapus akun sampai ke backup dan log sesuai kebijakan.
- Review akses berkala.

## Hindari

- Menyalin database produksi ke laptop.
- Mengumpulkan data "siapa tahu berguna".

## Template

```text
ID: NFR-PRIVACY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
