---
id: coding.applications.api-backend.database-providers.postgresql
title: "Blueprint PostgreSQL"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Database/Relational-SQL/options-catalog.md
  - Coding/Tech-Stack/Backend/Caching-and-Queues/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
---

# Blueprint PostgreSQL

## Kapan Pakai

- Data relasional dengan integritas, transaksi, dan query kompleks.
- Butuh ekstensi (full-text, JSONB, PostGIS, pgvector) dalam satu database.

Jangan pakai bila: Data sebagian besar dokumen tanpa relasi, atau cukup file lokal (SQLite).

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Database | PostgreSQL, terkelola atau self-host |
| Migrasi | Flyway, Liquibase, Alembic, Prisma Migrate, atau Atlas |
| Pooling | PgBouncer atau pooler penyedia |
| Backup | Backup terjadwal + point-in-time recovery |

## Struktur Folder

```text
db/
  migrations/      # berurutan, satu arah + rollback
  seeds/
  schema.sql       # snapshot referensi
  scripts/backup-restore
docker-compose.yml  # DB lokal
```

## Langkah Build

1. Modelkan entitas, kunci, dan constraint lebih dulu.
2. Siapkan database lokal lewat container dan alat migrasi.
3. Tambah indeks dari pola query nyata (cek EXPLAIN).
4. Atur connection pooling dan timeout.
5. Siapkan replika baca dan monitoring bila beban naik.

## Checklist Rilis

- [ ] Restore dari backup sudah pernah diuji.
- [ ] Migrasi diuji di salinan data produksi.
- [ ] Slow query log dan alert kapasitas aktif.

## Keamanan (Security)

- Role aplikasi least privilege, bukan superuser.
- TLS wajib; kredensial dari secret manager.
