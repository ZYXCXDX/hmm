---
id: coding.applications.api-backend.architecture.serverless
title: "Blueprint Serverless"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/API-Architecture/options-catalog.md
  - Coding/Tech-Stack/Infrastructure/Server-and-Hosting/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
---

# Blueprint Serverless

## Kapan Pakai

- Beban kerja berubah-ubah atau sporadis dan tim tidak ingin mengelola server.
- Event-driven: webhook, upload file, cron, antrean.

Jangan pakai bila: Proses panjang atau stateful, latensi sangat ketat tanpa toleransi cold start, atau koneksi database persisten dalam jumlah besar tanpa pooling.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Compute | AWS Lambda, Cloud Functions/Cloud Run, Azure Functions, Cloudflare Workers, Vercel Functions |
| Gateway | API Gateway atau routing bawaan platform |
| State | Database terkelola, object storage, antrean |
| IaC | SST, Serverless Framework, Terraform, atau Pulumi |

## Struktur Folder

```text
serverless-app/
  functions/
    http/         # handler API
    jobs/         # terjadwal / antrean
  src/            # logic bersama, tanpa dependensi platform
  infra/          # definisi IaC
  tests/
  .env.example
```

## Langkah Build

1. Pisahkan logic dari handler agar mudah diuji lokal.
2. Pilih trigger: HTTP, antrean, jadwal, atau event storage.
3. Gunakan connection pooling/proxy atau driver berbasis HTTP untuk database.
4. Rancang idempotent handler karena event bisa terkirim ulang.
5. Atur timeout, memory, dan concurrency limit per fungsi.

## Checklist Rilis

- [ ] Batas concurrency melindungi database dan biaya.
- [ ] Dead-letter queue untuk event gagal.
- [ ] Ukuran bundle dan cold start diukur.

## Keamanan (Security)

- Prinsip least privilege pada role tiap fungsi.
- Jangan simpan secret di kode atau repo.
