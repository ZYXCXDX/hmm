---
id: coding.applications.automation.scripts
title: "Blueprint Scripts"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
  - Coding/Tech-Stack/Quality/Test-Frameworks/options-catalog.md
---

# Blueprint Scripts

## Kapan Pakai

- Tugas berulang: backup, rename massal, sinkronisasi, laporan terjadwal.
- Perlu dijalankan lewat cron, CI, atau tombol manual.

Jangan pakai bila: Logika berkembang besar dan banyak pengguna; naikkan menjadi aplikasi CLI.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Bahasa | Bash untuk glue sederhana; Python/Node untuk logika |
| Jadwal | cron, systemd timer, atau GitHub Actions |
| Kualitas | shellcheck, ruff, atau eslint |
| Log | Output ke stderr + file log |

## Struktur Folder

```text
scripts/
  backup.sh
  sync_data.py
  lib/             # fungsi bersama
  tests/
  README.md        # cara pakai + dependensi
```

## Langkah Build

1. Tulis tujuan, input, dan output skrip di header.
2. Pakai strict mode (set -euo pipefail) atau penanganan error eksplisit.
3. Sediakan opsi --dry-run untuk aksi destruktif.
4. Jadikan idempoten: aman dijalankan ulang.
5. Jadwalkan dan pasang notifikasi saat gagal.

## Checklist Rilis

- [ ] Exit code benar dan log cukup untuk debug.
- [ ] Dry-run teruji sebelum jalan sungguhan.
- [ ] Dependensi dan path terdokumentasi.

## Keamanan (Security)

- Kutip variabel dan hindari eval pada input tak tepercaya.
- Secret dari environment atau secret manager, bukan hardcode.
