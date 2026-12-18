---
id: coding.planning.prd.nfr.backup-dr
title: "Backup-DR"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Database/Object-Storage/options-catalog.md
  - Coding/Tech-Stack/Infrastructure/Server-and-Hosting/options-catalog.md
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

## Backup-Recovery (RPO dan RTO)

RPO (Recovery Point Objective) adalah batas kehilangan data yang dapat diterima, diukur dalam waktu. RTO (Recovery Time Objective) adalah batas waktu pemulihan layanan. Keduanya menentukan frekuensi backup dan arsitektur DR. Aturan 3-2-1: tiga salinan, dua media, satu offsite.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-BACKUPDR-REC-001: RPO 15 menit untuk database transaksi; RTO 2 jam (contoh).
NFR-BACKUPDR-REC-002: Backup harian disimpan 30 hari dan satu salinan di region berbeda (contoh).
NFR-BACKUPDR-REC-003: Uji restore dilakukan tiap kuartal dan hasilnya dicatat (contoh).
```

Checklist:

- [ ] RPO dan RTO per sistem disepakati bisnis
- [ ] Backup terenkripsi dan terpisah dari akun produksi
- [ ] Restore benar-benar diuji, bukan hanya backup
- [ ] Runbook DR dan kontak darurat ada
- [ ] Retensi backup selaras dengan kebijakan privasi

## Backup-Recovery (RPO dan RTO)

RPO (Recovery Point Objective) adalah batas kehilangan data yang dapat diterima, diukur dalam waktu. RTO (Recovery Time Objective) adalah batas waktu pemulihan layanan. Keduanya menentukan frekuensi backup dan arsitektur DR. Aturan 3-2-1: tiga salinan, dua media, satu offsite.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-BACKUPDR-REC-001: RPO 15 menit untuk database transaksi; RTO 2 jam (contoh).
NFR-BACKUPDR-REC-002: Backup harian disimpan 30 hari dan satu salinan di region berbeda (contoh).
NFR-BACKUPDR-REC-003: Uji restore dilakukan tiap kuartal dan hasilnya dicatat (contoh).
```

Checklist:

- [ ] RPO dan RTO per sistem disepakati bisnis
- [ ] Backup terenkripsi dan terpisah dari akun produksi
- [ ] Restore benar-benar diuji, bukan hanya backup
- [ ] Runbook DR dan kontak darurat ada
- [ ] Retensi backup selaras dengan kebijakan privasi

## Backup-Recovery (RPO dan RTO)

RPO (Recovery Point Objective) adalah batas kehilangan data yang dapat diterima, diukur dalam waktu. RTO (Recovery Time Objective) adalah batas waktu pemulihan layanan. Keduanya menentukan frekuensi backup dan arsitektur DR. Aturan 3-2-1: tiga salinan, dua media, satu offsite.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-BACKUPDR-REC-001: RPO 15 menit untuk database transaksi; RTO 2 jam (contoh).
NFR-BACKUPDR-REC-002: Backup harian disimpan 30 hari dan satu salinan di region berbeda (contoh).
NFR-BACKUPDR-REC-003: Uji restore dilakukan tiap kuartal dan hasilnya dicatat (contoh).
```

Checklist:

- [ ] RPO dan RTO per sistem disepakati bisnis
- [ ] Backup terenkripsi dan terpisah dari akun produksi
- [ ] Restore benar-benar diuji, bukan hanya backup
- [ ] Runbook DR dan kontak darurat ada
- [ ] Retensi backup selaras dengan kebijakan privasi

## Backup-Recovery (RPO dan RTO)

RPO (Recovery Point Objective) adalah batas kehilangan data yang dapat diterima, diukur dalam waktu. RTO (Recovery Time Objective) adalah batas waktu pemulihan layanan. Keduanya menentukan frekuensi backup dan arsitektur DR. Aturan 3-2-1: tiga salinan, dua media, satu offsite.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-BACKUPDR-REC-001: RPO 15 menit untuk database transaksi; RTO 2 jam (contoh).
NFR-BACKUPDR-REC-002: Backup harian disimpan 30 hari dan satu salinan di region berbeda (contoh).
NFR-BACKUPDR-REC-003: Uji restore dilakukan tiap kuartal dan hasilnya dicatat (contoh).
```

Checklist:

- [ ] RPO dan RTO per sistem disepakati bisnis
- [ ] Backup terenkripsi dan terpisah dari akun produksi
- [ ] Restore benar-benar diuji, bukan hanya backup
- [ ] Runbook DR dan kontak darurat ada
- [ ] Retensi backup selaras dengan kebijakan privasi

## Template

```text
ID: NFR-BACKUP-DR-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
