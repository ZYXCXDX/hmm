---
id: coding.applications.api-backend.database-providers.supabase-db
title: "Blueprint Supabase Database"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Database/Relational-SQL/options-catalog.md
  - Coding/Tech-Stack/Backend/Authentication/Auth-Providers-and-SSO/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
---

# Blueprint Supabase Database

## Kapan Pakai

- Butuh Postgres siap pakai dengan auth, storage, dan API otomatis dalam satu platform.
- Prototipe cepat yang tetap bisa pindah ke Postgres biasa.

Jangan pakai bila: Butuh kendali penuh atas infrastruktur atau fitur Postgres yang tidak tersedia di platform.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Database | Postgres terkelola Supabase |
| Akses | Klien supabase-js, PostgREST, atau koneksi SQL langsung |
| Otorisasi | Row Level Security |
| Dev lokal | Supabase CLI dengan migrasi |

## Struktur Folder

```text
supabase/
  migrations/      # SQL berversi
  seed.sql
  functions/       # edge functions
  config.toml
app/src/lib/supabase
```

## Langkah Build

1. Inisialisasi project lewat Supabase CLI dan link ke proyek cloud.
2. Tulis skema sebagai migrasi, bukan klik manual di dasbor.
3. Aktifkan RLS dan buat policy per tabel.
4. Generate tipe dari skema untuk klien.

## Checklist Rilis

- [ ] Semua tabel terekspos punya RLS.
- [ ] Migrasi dijalankan lewat CI.
- [ ] Backup dan rencana pemulihan jelas.

## Keamanan (Security)

- Service role key hanya server-side.

## Catatan Status

- Cek dokumentasi resmi untuk batasan paket dan fitur terkini sebelum memilih.
