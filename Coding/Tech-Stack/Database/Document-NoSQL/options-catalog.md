---
id: coding.tech-stack.database.document-nosql.options
title: "Document-NoSQL Options Catalog"
type: options-catalog
domain: Coding
layer: data
selection_rules: Coding/Tech-Stack/Database/SELECTION-RULES.md
version: 0.1.0
---

# Document-NoSQL — Options Catalog

Database dokumen, key-value, dan wide-column.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Database/SELECTION-RULES.md`, misalnya:

- Schema fleksibel atau akses berpola key
- Skala tulis besar dengan query pattern yang sudah diketahui

## Pilihan

### 1. MongoDB

- **Kapan pilih:** Data berbentuk dokumen dengan query variatif
- **Kelebihan:** Model intuitif, aggregation, sharding
- **Kekurangan:** Server memakai SSPL; desain relasi perlu hati-hati
- **Use case:** Katalog produk, content
- **Referensi:** <https://www.mongodb.com>

### 2. Amazon DynamoDB

- **Kapan pilih:** Di AWS, butuh skala serverless
- **Kelebihan:** Managed, latency konsisten
- **Kekurangan:** Lock-in; desain harus mulai dari access pattern
- **Use case:** Session, event, high-traffic KV
- **Referensi:** <https://aws.amazon.com/dynamodb/>

### 3. Cloud Firestore

- **Kapan pilih:** Mobile/web dengan realtime sync
- **Kelebihan:** SDK klien, offline support
- **Kekurangan:** Query terbatas; security rules harus teliti
- **Use case:** Chat, aplikasi kolaboratif
- **Referensi:** <https://firebase.google.com/docs/firestore>

### 4. Apache Cassandra

- **Kapan pilih:** Write sangat besar multi-datacenter
- **Kelebihan:** Tanpa single point of failure
- **Kekurangan:** Operasional kompleks, join tidak ada
- **Use case:** Time-series, telemetry besar
- **Referensi:** <https://cassandra.apache.org>

### 5. PostgreSQL JSONB

- **Kapan pilih:** Sebagian data fleksibel, sisanya relasional
- **Kelebihan:** Satu database, transaksi tetap ada
- **Kekurangan:** Skala horizontal tidak otomatis
- **Use case:** Metadata, atribut dinamis
- **Referensi:** <https://www.postgresql.org>

## Perbandingan

| Kriteria | MongoDB | Amazon DynamoDB | Cloud Firestore | Apache Cassandra | PostgreSQL JSONB |
|---|---|---|---|---|---|
| Model | Document | KV/document | Document | Wide-column | Hybrid |
| Managed | Atlas | AWS | Google | Vendor tertentu | Banyak |
| Fleksibilitas query | Tinggi | Rendah | Sedang | Rendah | Tinggi |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **PostgreSQL JSONB; jika benar-benar document-first pilih MongoDB**, alasan: hindari menambah database tanpa alasan akses data yang jelas.

## Catatan Status (per Desember 2026)

- Fauna sudah menghentikan layanannya (2025); jangan dipakai.
