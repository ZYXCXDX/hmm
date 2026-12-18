---
id: coding.tech-stack.observability.metrics.options
title: "Metrics Options Catalog"
type: options-catalog
domain: Coding
layer: observability
selection_rules: Coding/Tech-Stack/Observability/SELECTION-RULES.md
version: 0.1.0
---

# Metrics — Options Catalog

Metric numerik untuk monitoring, SLO, dan alert.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Observability/SELECTION-RULES.md`, misalnya:

- Memantau latency, error rate, saturation, traffic

## Pilihan

### 1. Prometheus

- **Kapan pilih:** Default untuk service dan Kubernetes
- **Kelebihan:** Pull model, PromQL, ekosistem exporter
- **Kekurangan:** Penyimpanan jangka panjang dan HA perlu tambahan
- **Use case:** Monitoring cluster
- **Referensi:** <https://prometheus.io>

### 2. VictoriaMetrics

- **Kapan pilih:** Butuh storage metric efisien
- **Kelebihan:** Hemat resource, kompatibel PromQL
- **Kekurangan:** Sebagian fitur khusus enterprise
- **Use case:** Long-term storage
- **Referensi:** <https://victoriametrics.com>

### 3. Grafana Mimir

- **Kapan pilih:** Skala besar multi-tenant
- **Kelebihan:** Horizontal scaling
- **Kekurangan:** Arsitektur kompleks; AGPL
- **Use case:** Platform observability internal
- **Referensi:** <https://grafana.com/oss/mimir/>

### 4. Grafana

- **Kapan pilih:** Visualisasi dan alerting
- **Kelebihan:** Banyak data source
- **Kekurangan:** Bukan storage metric
- **Use case:** Dashboard SLO
- **Referensi:** <https://grafana.com>

### 5. OpenTelemetry Metrics

- **Kapan pilih:** Instrumentasi vendor-neutral
- **Kelebihan:** Standar lintas bahasa
- **Kekurangan:** Butuh backend
- **Use case:** Custom business metric
- **Referensi:** <https://opentelemetry.io>

### 6. Datadog

- **Kapan pilih:** Monitoring terkelola
- **Kelebihan:** Cepat dipakai, integrasi banyak
- **Kekurangan:** Biaya custom metric
- **Use case:** Tim kecil tanpa ops
- **Referensi:** <https://www.datadoghq.com>

## Perbandingan

| Kriteria | Prometheus | VictoriaMetrics | Grafana Mimir | Grafana | OpenTelemetry Metrics | Datadog |
|---|---|---|---|---|---|---|
| Peran | Kumpul + storage | Storage | Storage | Visualisasi | Instrumentasi | SaaS |
| Skala | Single node | Tinggi | Sangat tinggi | - | - | Terkelola |
| Ops | Rendah | Rendah-sedang | Tinggi | Rendah | Rendah | Sangat rendah |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Prometheus + Grafana**, alasan: standar umum; mulai dari golden signals.
