---
id: coding.tech-stack.database.object-storage.options
title: "Object-Storage Options Catalog"
type: options-catalog
domain: Coding
layer: data
selection_rules: Coding/Tech-Stack/Database/SELECTION-RULES.md
version: 0.1.0
---

# Object-Storage — Options Catalog

Penyimpanan file/blob lewat API.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Database/SELECTION-RULES.md`, misalnya:

- Upload file, media, backup, artifact, data lake

## Pilihan

### 1. Amazon S3

- **Kapan pilih:** Workload di AWS
- **Kelebihan:** Durability tinggi, standar de facto, lifecycle policy
- **Kekurangan:** Biaya egress dan konfigurasi akses perlu dikelola
- **Use case:** Aset aplikasi, backup
- **Referensi:** <https://aws.amazon.com/s3/>

### 2. Google Cloud Storage

- **Kapan pilih:** Workload di GCP
- **Kelebihan:** Terintegrasi analytics Google
- **Kekurangan:** Lock-in ekosistem
- **Use case:** Data lake, media
- **Referensi:** <https://cloud.google.com/storage>

### 3. Azure Blob Storage

- **Kapan pilih:** Workload di Azure
- **Kelebihan:** Terintegrasi identity Azure, access tiers
- **Kekurangan:** API bukan S3-native
- **Use case:** Enterprise Microsoft
- **Referensi:** <https://azure.microsoft.com/products/storage/blobs>

### 4. Cloudflare R2

- **Kapan pilih:** Banyak distribusi file ke publik
- **Kelebihan:** S3-compatible, tanpa biaya egress
- **Kekurangan:** Fitur S3 tidak semuanya tersedia
- **Use case:** Asset publik, download
- **Referensi:** <https://developers.cloudflare.com/r2/>

### 5. Ceph (RGW)

- **Kapan pilih:** Self-host skala besar
- **Kelebihan:** Matang, object/block/file
- **Kekurangan:** Operasional kompleks, butuh beberapa node
- **Use case:** Private cloud
- **Referensi:** <https://ceph.io>

### 6. SeaweedFS

- **Kapan pilih:** Self-host lebih ringan
- **Kelebihan:** S3-compatible, efisien untuk banyak file kecil
- **Kekurangan:** Komunitas lebih kecil; uji kompatibilitas S3
- **Use case:** Homelab, service internal
- **Referensi:** <https://github.com/seaweedfs/seaweedfs>

### 7. Garage

- **Kapan pilih:** Self-host kecil tersebar lokasi
- **Kelebihan:** Ringan, replikasi geografis
- **Kekurangan:** Fitur S3 terbatas; lisensi AGPL
- **Use case:** Cluster kecil
- **Referensi:** <https://garagehq.deuxfleurs.fr>

## Perbandingan

| Kriteria | Amazon S3 | Google Cloud Storage | Azure Blob Storage | Cloudflare R2 | Ceph (RGW) | SeaweedFS | Garage |
|---|---|---|---|---|---|---|---|
| Model | Managed | Managed | Managed | Managed | Self-host | Self-host | Self-host |
| S3 API | Native | Interoperability | Tidak native | Ya | Ya | Ya | Ya |
| Ops | Rendah | Rendah | Rendah | Rendah | Tinggi | Sedang | Sedang |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Storage milik cloud yang dipakai (S3/GCS/Blob); akses lewat presigned URL**, alasan: minim ops; bucket private by default.

## Catatan Status (per Desember 2026)

- MinIO community edition: repository sudah diarsipkan dan tidak lagi dikembangkan (arah vendor ke AIStor komersial). Jangan dipakai untuk deployment baru.
