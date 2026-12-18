---
id: coding.planning.prd.nfr.backup-dr
title: "Backup-DR"
type: requirement
domain: Coding
---

# Backup-DR

Memastikan data dan layanan bisa dipulihkan setelah kehilangan data atau bencana.

## Pertanyaan Penggali

- Data mana yang tidak boleh hilang?
- Berapa banyak data yang rela hilang (RPO)?
- Berapa lama pemulihan boleh berlangsung (RTO)?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| RPO | Maks. 1 jam untuk data transaksi | Selisih waktu backup terakhir |
| RTO | Maks. 4 jam | Hasil restore drill |
| Retensi backup | 30 hari | Konfigurasi storage |

## Praktik yang Disarankan

- Simpan backup terenkripsi di lokasi atau region terpisah.
- Otomatiskan jadwal backup dan beri alert bila gagal.
- Tulis runbook restore langkah demi langkah.

## Verifikasi

- Restore drill berkala ke environment kosong.
- Cek integritas dan jumlah record hasil restore.

## Hindari

- Menganggap replication sama dengan backup.
- Backup yang tidak pernah dicoba restore.

## Template

```text
ID: NFR-BACKUP-DR-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
