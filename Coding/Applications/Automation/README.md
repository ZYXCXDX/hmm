---
id: coding.applications.automation
title: "Automation dan Scripting"
type: blueprint
domain: Coding
---

# Automation dan Scripting

## Kapan Pakai

- Tugas berulang: sinkronisasi data, laporan, rename file, job terjadwal.
- Menghubungkan beberapa API atau layanan.

Jangan pakai bila: Proses hanya dilakukan sekali atau butuh keputusan manusia di tiap langkah.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Script | Python, Bash, atau PowerShell |
| Jadwal | cron, systemd timer, atau scheduled CI |
| Workflow | n8n atau queue worker |
| Browser | Playwright, bila tidak ada API |

## Struktur Folder

```text
automation/
  jobs/        # satu file per tugas
  lib/         # client API, util
  config/      # tanpa secret
  tests/
  .env.example
```

## Langkah Build

1. Tulis input, output, pemicu, dan kondisi gagal.
2. Buat versi manual dengan opsi --dry-run.
3. Jadikan idempotent; tambah retry dengan backoff.
4. Tambah log dan notifikasi gagal.
5. Jadwalkan dan cegah run yang tumpang tindih.

## Checklist Rilis

- [ ] Aman dijalankan ulang.
- [ ] Dry-run tidak mengubah data.
- [ ] Timeout terpasang.
- [ ] Secret dari environment, bukan di kode.
- [ ] Ada cara mematikan job.

## Daftar Blueprint

- [Bots](Bots.md): Bot platform chat
- [Scrapers](Scrapers.md): Pengambilan data web
- [Scripts](Scripts.md): Skrip tugas berulang
