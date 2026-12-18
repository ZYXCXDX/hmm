---
id: coding.applications.api-backend.architecture.microservices
title: "Blueprint Microservices"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Backend/API-Architecture/options-catalog.md
  - Coding/Tech-Stack/Backend/Caching-and-Queues/options-catalog.md
  - Coding/Tech-Stack/Infrastructure/Containers-and-Orchestration/options-catalog.md
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
---

# Blueprint Microservices

## Kapan Pakai

- Beberapa tim perlu deploy dan scale bagian sistem secara independen.
- Domain sudah jelas batasnya (bounded context) dan beban tiap bagian sangat berbeda.

Jangan pakai bila: Tim kecil atau produk baru yang domainnya belum stabil; mulai dengan modular monolith lebih murah dikoreksi.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Komunikasi | REST/gRPC sinkron; message broker (Kafka, RabbitMQ, NATS) untuk event |
| Gateway | API gateway atau reverse proxy |
| Runtime | Container + orkestrasi (Kubernetes atau layanan terkelola) |
| Data | Satu database per service |

## Struktur Folder

```text
platform/
  services/
    orders/   (src, Dockerfile, migrations)
    billing/
    users/
  contracts/         # OpenAPI/proto/event schema
  gateway/
  deploy/            # manifest, helm, IaC
```

## Langkah Build

1. Petakan bounded context lewat event storming; jangan memotong berdasarkan tabel.
2. Tetapkan kontrak (proto/OpenAPI/event schema) dan aturan kompatibilitas.
3. Bangun satu service pertama beserta pipeline CI/CD, health check, dan tracing sebagai template.
4. Terapkan pola ketahanan: timeout, retry dengan backoff, circuit breaker, idempotency.
5. Untuk transaksi lintas service gunakan saga atau outbox pattern, bukan distributed transaction.

## Checklist Rilis

- [ ] Tiap service punya owner, runbook, dan SLO.
- [ ] Tracing menyambung antar service dengan correlation ID.
- [ ] Contract test mencegah breaking change.

## Keamanan (Security)

- Autentikasi antar service (mTLS atau token service-to-service).
- Secret dikelola terpusat, bukan di image.
