---
id: coding.tech-stack.backend.caching-and-queues.options
title: "Caching-and-Queues Options Catalog"
type: options-catalog
domain: Coding
layer: application-logic
selection_rules: Coding/Tech-Stack/Backend/SELECTION-RULES.md
version: 0.1.0
---

# Caching-and-Queues — Options Catalog

Cache, message queue, event streaming, dan job orchestration.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Backend/SELECTION-RULES.md`, misalnya:

- Latency tinggi karena query berulang
- Kerja background, retry, scheduling, atau event antar service

## Pilihan

### 1. Redis / Valkey

- **Kapan pilih:** Cache, rate limit, session, queue ringan
- **Kelebihan:** Sangat cepat, struktur data kaya; Valkey fork BSD, Redis 8 menawarkan opsi AGPLv3
- **Kekurangan:** Data di memory; perlu strategi invalidation dan eviction
- **Use case:** Cache API, leaderboard
- **Referensi:** <https://valkey.io>

### 2. BullMQ

- **Kapan pilih:** Background job di Node.js
- **Kelebihan:** Retry, delay, repeat, concurrency
- **Kekurangan:** Bergantung Redis-compatible store
- **Use case:** Kirim email, generate report
- **Referensi:** <https://bullmq.io>

### 3. RabbitMQ

- **Kapan pilih:** Routing pesan fleksibel
- **Kelebihan:** AMQP, ack, dead-letter exchange
- **Kekurangan:** Bukan untuk replay histori besar secara default
- **Use case:** Work queue antar service
- **Referensi:** <https://www.rabbitmq.com>

### 4. Apache Kafka

- **Kapan pilih:** Event streaming throughput tinggi
- **Kelebihan:** Log tahan lama, replay, ekosistem connector; 4.x tanpa ZooKeeper
- **Kekurangan:** Operasional berat untuk skala kecil
- **Use case:** Event pipeline, CDC
- **Referensi:** <https://kafka.apache.org>

### 5. NATS

- **Kapan pilih:** Messaging ringan antar service
- **Kelebihan:** Kecil, cepat; JetStream untuk persistence
- **Kekurangan:** Ekosistem connector lebih kecil
- **Use case:** Microservices, edge
- **Referensi:** <https://nats.io>

### 6. Temporal

- **Kapan pilih:** Workflow panjang yang harus durable
- **Kelebihan:** State dan retry ditangani platform
- **Kekurangan:** Konsep determinism perlu dipelajari
- **Use case:** Payment, onboarding multi-step
- **Referensi:** <https://temporal.io>

## Perbandingan

| Kriteria | Redis / Valkey | BullMQ | RabbitMQ | Apache Kafka | NATS | Temporal |
|---|---|---|---|---|---|---|
| Peran | Cache/queue | Job queue | Broker | Event log | Messaging | Workflow |
| Replay | Terbatas (Streams) | Tidak | Terbatas (Streams) | Ya | JetStream | History workflow |
| Ops | Rendah | Rendah | Sedang | Tinggi | Rendah | Sedang-tinggi |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Valkey/Redis untuk cache + BullMQ untuk job**, alasan: cukup untuk mayoritas aplikasi; naik ke Kafka hanya jika perlu streaming/replay.
