---
id: coding.applications.api-backend.architecture
title: "Arsitektur API Backend"
type: blueprint
domain: Coding
---

# Arsitektur API Backend

## Kapan Pakai

- Membangun API baru dan perlu menentukan struktur modul.
- Merapikan backend yang logic-nya bercampur dengan routing.

Jangan pakai bila: Cukup situs statis atau BaaS tanpa logic sendiri.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Gaya | Modular monolith, REST (GraphQL bila klien sangat beragam) |
| Framework | FastAPI, NestJS, Laravel, Spring Boot, atau Gin/Fiber |
| Data | PostgreSQL; Redis bila butuh cache/queue |

## Struktur Folder

```text
src/
  modules/
    orders/
      routes      # HTTP, validasi input
      service     # business logic
      repository  # akses data
  shared/         # config, error, logging
  main
tests/
migrations/
```

## Langkah Build

1. Tentukan domain dan batas modul.
2. Tulis kontrak API (OpenAPI) lebih dulu.
3. Siapkan config via environment variable dan error format standar.
4. Implementasi satu modul end-to-end sebagai pola.
5. Tambah integration test dan CI.

## Checklist Rilis

- [ ] OpenAPI sesuai implementasi.
- [ ] Migrasi teruji maju dan rollback.
- [ ] Health check, structured log, rate limit aktif.
- [ ] Tidak ada secret di repo.

## Daftar Blueprint

- [REST](REST.md): API berbasis resource dan OpenAPI
- [GraphQL](GraphQL.md): Skema bertipe dengan query fleksibel
- [Microservices](Microservices.md): Layanan independen dan event
- [Serverless](Serverless.md): Fungsi event-driven tanpa kelola server
