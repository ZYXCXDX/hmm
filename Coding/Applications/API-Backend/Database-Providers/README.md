---
id: coding.applications.api-backend.database-providers
title: "Memilih Database Provider"
type: blueprint
domain: Coding
---

# Memilih Database Provider

## Kapan Pakai

- Menentukan tempat menyimpan data project baru.
- Pindah dari database lokal ke layanan terkelola.

Jangan pakai bila: Data kecil satu pengguna; SQLite sudah cukup.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Relasional | PostgreSQL atau MySQL terkelola |
| Ringan / edge | SQLite atau layanan berbasis SQLite |
| Dokumen | MongoDB atau Firestore |
| BaaS | Supabase atau Firebase |

## Struktur Folder

```text
db/
  schema       # definisi tabel / model
  migrations/  # perubahan berurutan
  seeds/       # data contoh non-produksi
src/data/
  client       # koneksi dan pool
  repositories
```

## Langkah Build

1. Tulis pola akses data dan perkiraan volume.
2. Bandingkan region, backup, connection limit, dan exit path.
3. Buat database terpisah per environment.
4. Pasang migration tool dan connection pooling.
5. Uji restore dari backup.

## Checklist Rilis

- [ ] Backup otomatis dan restore teruji.
- [ ] Koneksi memakai TLS, kredensial di secret manager.
- [ ] Index untuk query utama.
- [ ] Alert kapasitas dan koneksi aktif.

## Daftar Blueprint

- [PostgreSQL](PostgreSQL.md): Relasional serbaguna
- [Supabase-DB](Supabase-DB.md): Postgres terkelola dengan RLS
- [Firebase-Firestore](Firebase-Firestore.md): Dokumen real-time
- [MongoDB-Atlas](MongoDB-Atlas.md): Dokumen terkelola
- [Redis](Redis.md): Cache, sesi, antrean
