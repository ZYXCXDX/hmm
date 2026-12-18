---
id: coding.tech-stack.observability.logging.options
title: "Logging Options Catalog"
type: options-catalog
domain: Coding
layer: observability
selection_rules: Coding/Tech-Stack/Observability/SELECTION-RULES.md
version: 0.1.0
---

# Logging — Options Catalog

Pengumpulan, penyimpanan, dan pencarian log.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Observability/SELECTION-RULES.md`, misalnya:

- Debug production, audit trail, log terpusat

## Pilihan

### 1. Grafana Loki

- **Kapan pilih:** Sudah memakai Grafana
- **Kelebihan:** Index label saja, hemat storage
- **Kekurangan:** Full-text search lebih terbatas; label high-cardinality berbahaya
- **Use case:** Log Kubernetes
- **Referensi:** <https://grafana.com/oss/loki/>

### 2. OpenSearch

- **Kapan pilih:** Butuh full-text search kuat
- **Kelebihan:** Query kaya, Apache 2.0
- **Kekurangan:** Resource dan ops besar
- **Use case:** Analisis log, SIEM ringan
- **Referensi:** <https://opensearch.org>

### 3. Elastic Stack

- **Kapan pilih:** Sudah memakai ekosistem Elastic
- **Kelebihan:** Search dan visualisasi matang
- **Kekurangan:** Cluster butuh tuning; cek lisensi per komponen
- **Use case:** Enterprise logging
- **Referensi:** <https://www.elastic.co>

### 4. OpenTelemetry Collector

- **Kapan pilih:** Pipeline log vendor-neutral
- **Kelebihan:** Satu agent untuk logs, metrics, traces
- **Kekurangan:** Bukan storage
- **Use case:** Kirim log ke backend mana pun
- **Referensi:** <https://opentelemetry.io>

### 5. Vector

- **Kapan pilih:** Transform dan routing log efisien
- **Kelebihan:** Cepat, fleksibel
- **Kekurangan:** Konfigurasi transform perlu dipelajari
- **Use case:** Filter, redact, fan-out
- **Referensi:** <https://vector.dev>

### 6. Datadog

- **Kapan pilih:** Ingin SaaS terpadu
- **Kelebihan:** Korelasi log, metric, trace
- **Kekurangan:** Biaya sensitif terhadap volume; lock-in
- **Use case:** Tim tanpa kapasitas ops
- **Referensi:** <https://www.datadoghq.com>

## Perbandingan

| Kriteria | Grafana Loki | OpenSearch | Elastic Stack | OpenTelemetry Collector | Vector | Datadog |
|---|---|---|---|---|---|---|
| Peran | Storage | Storage/search | Storage/search | Collector | Pipeline | SaaS penuh |
| Ops | Sedang | Tinggi | Tinggi | Rendah | Rendah | Rendah |
| Full-text | Terbatas | Kuat | Kuat | - | - | Kuat |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Structured JSON log + OpenTelemetry Collector + Loki**, alasan: hemat dan portable; jangan log secret atau PII.

## Catatan Status (per Desember 2026)

- Promtail sudah end-of-life (Maret 2026); gunakan Grafana Alloy atau OpenTelemetry Collector.
