---
id: coding.tech-stack.database.relational-sql.options
title: "Relational-SQL Options Catalog"
type: options-catalog
domain: Coding
layer: data
selection_rules: Coding/Tech-Stack/Database/SELECTION-RULES.md
version: 0.1.0
---

# Relational-SQL — Options Catalog

Database relasional untuk data terstruktur dan transaksi.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Database/SELECTION-RULES.md`, misalnya:

- Data punya relasi dan butuh ACID
- Reporting dengan join dan constraint

## Pilihan

### 1. PostgreSQL

- **Kapan pilih:** Default aplikasi baru
- **Kelebihan:** Fitur kaya, JSONB, extension (pgvector, PostGIS)
- **Kekurangan:** Perlu vacuum tuning dan connection pooling
- **Use case:** SaaS, sistem transaksi
- **Referensi:** <https://www.postgresql.org>

### 2. MySQL

- **Kapan pilih:** Ekosistem existing memakai MySQL
- **Kelebihan:** Sangat umum, replikasi matang
- **Kekurangan:** Fitur SQL lanjutan lebih terbatas dari Postgres
- **Use case:** CMS, web app LAMP
- **Referensi:** <https://www.mysql.com>

### 3. MariaDB

- **Kapan pilih:** Alternatif komunitas yang mirip MySQL
- **Kelebihan:** Open source, mudah bagi pengguna MySQL
- **Kekurangan:** Kompatibilitas dengan MySQL tidak penuh
- **Use case:** Hosting tradisional
- **Referensi:** <https://mariadb.org>

### 4. SQLite

- **Kapan pilih:** Embedded, single-node, atau lokal
- **Kelebihan:** Tanpa server, satu file
- **Kekurangan:** Satu writer pada satu waktu
- **Use case:** Mobile, CLI, edge, test
- **Referensi:** <https://sqlite.org>

### 5. CockroachDB

- **Kapan pilih:** Distributed SQL multi-region
- **Kelebihan:** Skala horizontal, kompatibel wire protocol Postgres
- **Kekurangan:** Lisensi proprietary (source-available); latency antar node
- **Use case:** Sistem global dengan availability tinggi
- **Referensi:** <https://www.cockroachlabs.com>

## Perbandingan

| Kriteria | PostgreSQL | MySQL | MariaDB | SQLite | CockroachDB |
|---|---|---|---|---|---|
| Arsitektur | Server | Server | Server | Embedded | Distributed |
| Skala tulis | Vertikal | Vertikal | Vertikal | Terbatas | Horizontal |
| Lisensi | Permissive | GPL/komersial | GPL | Public domain | Proprietary |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **PostgreSQL**, alasan: paling serbaguna; managed service (Supabase, Neon, RDS, Cloud SQL) mengurangi ops.
