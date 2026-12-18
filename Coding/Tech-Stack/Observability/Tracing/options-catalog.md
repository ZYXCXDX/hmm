---
id: coding.tech-stack.observability.tracing.options
title: "Tracing Options Catalog"
type: options-catalog
domain: Coding
layer: observability
selection_rules: Coding/Tech-Stack/Observability/SELECTION-RULES.md
version: 0.1.0
---

# Tracing — Options Catalog

Distributed tracing dan error tracking.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Observability/SELECTION-RULES.md`, misalnya:

- Request lintas service lambat atau gagal
- Perlu melihat dependency antar service

## Pilihan

### 1. OpenTelemetry

- **Kapan pilih:** Instrumentasi semua project
- **Kelebihan:** Standar terbuka, auto-instrumentation
- **Kekurangan:** Bukan backend; maturity tiap bahasa berbeda
- **Use case:** Instrumentasi API dan worker
- **Referensi:** <https://opentelemetry.io>

### 2. Jaeger

- **Kapan pilih:** Backend tracing open source
- **Kelebihan:** CNCF, v2 berbasis OpenTelemetry Collector
- **Kekurangan:** Perlu storage eksternal untuk production
- **Use case:** Debug microservices
- **Referensi:** <https://www.jaegertracing.io>

### 3. Grafana Tempo

- **Kapan pilih:** Sudah memakai stack Grafana
- **Kelebihan:** Murah dengan object storage
- **Kekurangan:** Paling berguna bila dikorelasi dengan log/metric
- **Use case:** Trace volume besar
- **Referensi:** <https://grafana.com/oss/tempo/>

### 4. Zipkin

- **Kapan pilih:** Sistem lama sudah memakainya
- **Kelebihan:** Sederhana
- **Kekurangan:** Momentum lebih kecil
- **Use case:** Maintenance existing
- **Referensi:** <https://zipkin.io>

### 5. Sentry

- **Kapan pilih:** Error dan performance di level aplikasi
- **Kelebihan:** Stack trace, release tracking
- **Kekurangan:** Lisensi FSL (source-available); quota event
- **Use case:** Crash frontend/backend
- **Referensi:** <https://sentry.io>

### 6. Honeycomb

- **Kapan pilih:** Analisis event high-cardinality
- **Kelebihan:** Query eksploratif kuat
- **Kekurangan:** SaaS berbayar per penggunaan
- **Use case:** Debug sistem kompleks
- **Referensi:** <https://www.honeycomb.io>

## Perbandingan

| Kriteria | OpenTelemetry | Jaeger | Grafana Tempo | Zipkin | Sentry | Honeycomb |
|---|---|---|---|---|---|---|
| Peran | Instrumentasi | Backend | Backend | Backend | Error tracking | SaaS analytics |
| Self-host | - | Ya | Ya | Ya | Ya | Tidak |
| Ops | Rendah | Sedang | Sedang | Rendah | Sedang-tinggi | Rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **OpenTelemetry + Tempo atau Jaeger; Sentry untuk error**, alasan: instrumentasi portable, backend bisa diganti.

## Catatan Status (per Desember 2026)

- Jaeger v1 sudah end-of-life; gunakan v2.
