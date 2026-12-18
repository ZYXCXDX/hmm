---
id: coding.applications.api-backend.database-providers.redis
title: "Blueprint Redis"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Database/In-Memory-and-Search/options-catalog.md
  - Coding/Tech-Stack/Backend/Caching-and-Queues/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
---

# Blueprint Redis

## Kapan Pakai

- Cache, rate limiter, sesi, atau antrean ringan yang butuh latensi rendah.
- Leaderboard, pub/sub, dan struktur data in-memory.

Jangan pakai bila: Sebagai satu-satunya penyimpanan data penting tanpa persistensi dan rencana pemulihan.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Server | Redis atau kompatibel (Valkey), terkelola atau self-host |
| Klien | ioredis, redis-py, go-redis, dll. |
| Antrean | BullMQ, Celery, Sidekiq |
| Persistensi | RDB/AOF sesuai kebutuhan |

## Struktur Folder

```text
src/
  cache/
    client        # koneksi + timeout
    keys          # konvensi nama key
    policies      # TTL per jenis data
  jobs/           # worker antrean
```

## Langkah Build

1. Tentukan fungsi: cache, sesi, antrean, atau rate limit.
2. Rancang konvensi key (prefix:entitas:id) dan TTL wajib.
3. Implementasikan cache-aside dengan fallback ke database.
4. Tetapkan maxmemory dan kebijakan eviction.
5. Pantau hit ratio dan memori.

## Checklist Rilis

- [ ] Semua key punya TTL kecuali sengaja permanen.
- [ ] Aplikasi tetap jalan saat Redis mati.
- [ ] Persistensi/replikasi sesuai peran.

## Keamanan (Security)

- Wajib auth dan TLS; jangan buka port ke publik.
- Jangan simpan data sensitif tanpa enkripsi.
