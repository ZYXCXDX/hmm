---
id: coding.applications.automation.bots
title: "Blueprint Bots"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
  - Coding/Tech-Stack/Security/Application-Security/options-catalog.md
---

# Blueprint Bots

## Kapan Pakai

- Otomasi percakapan atau tugas: Discord, Telegram, Slack, atau bot internal.
- Merespons event (perintah, webhook, jadwal) secara terus-menerus.

Jangan pakai bila: Tugas cukup satu skrip terjadwal tanpa interaksi pengguna.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Platform | API bot resmi platform (Discord, Telegram, Slack) |
| Bahasa | Python, Node.js, atau Go |
| Mode | Webhook (produksi) atau polling (dev) |
| Hosting | Container, VPS, atau serverless |

## Struktur Folder

```text
bot/
  src/handlers/    # perintah dan event
  src/services/    # logic, tanpa SDK platform
  src/config
  tests/
  Dockerfile  .env.example
```

## Langkah Build

1. Daftarkan bot di platform dan catat token ke secret manager.
2. Tentukan perintah, izin, dan scope minimum.
3. Pisahkan handler dari logic agar bisa diuji.
4. Tangani rate limit platform dengan antrean dan backoff.
5. Deploy dengan restart otomatis dan health check.

## Checklist Rilis

- [ ] Izin bot minimum dan token bisa dirotasi.
- [ ] Logging tanpa isi pesan sensitif.
- [ ] Perilaku saat platform gagal teruji.

## Keamanan (Security)

- Verifikasi signature webhook dari platform.
- Batasi siapa yang boleh menjalankan perintah berisiko.
