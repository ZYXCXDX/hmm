---
id: coding.applications.api-backend.database-providers.mongodb-atlas
title: "Blueprint MongoDB Atlas"
type: blueprint
domain: Coding
related:
  - Coding/Tech-Stack/Database/Document-NoSQL/options-catalog.md
  - Coding/Tech-Stack/Database/In-Memory-and-Search/options-catalog.md
  - Coding/Tech-Stack/Security/Secrets-Management/options-catalog.md
---

# Blueprint MongoDB Atlas

## Kapan Pakai

- Data semi-terstruktur yang skemanya berkembang cepat.
- Butuh replika, sharding, atau pencarian (Atlas Search/Vector Search) terkelola.

Jangan pakai bila: Data sangat relasional dengan transaksi multi-entitas yang intens.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Database | MongoDB Atlas (cluster terkelola) |
| Driver | Driver resmi, Mongoose, atau Prisma |
| Validasi | JSON Schema validation di koleksi |
| Monitoring | Atlas Performance Advisor dan alert |

## Struktur Folder

```text
db/
  models/          # skema + validator
  indexes/         # definisi indeks
  migrations/      # skrip evolusi data
  seeds/
.env.example
```

## Langkah Build

1. Modelkan dokumen: embed untuk data yang dibaca bersama, referensi untuk sisanya.
2. Buat cluster, user database, dan IP access list.
3. Definisikan indeks sesuai query dan cek explain.
4. Aktifkan schema validation untuk koleksi penting.

## Checklist Rilis

- [ ] Akses jaringan dibatasi (IP list atau private link).
- [ ] Indeks mencakup query utama.
- [ ] Pemulihan dari backup teruji.

## Keamanan (Security)

- Jangan membuka cluster ke 0.0.0.0/0 di produksi.

## Catatan Status

- Atlas adalah layanan terkelola resmi MongoDB; cek dokumentasi untuk tier dan fitur terkini.
