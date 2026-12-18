---
id: coding.tech-stack.observability.incident-tooling.options
title: "Incident-Tooling Options Catalog"
type: options-catalog
domain: Coding
layer: observability
selection_rules: Coding/Tech-Stack/Observability/SELECTION-RULES.md
version: 0.1.0
---

# Incident-Tooling — Options Catalog

On-call, alert routing, incident response, dan status page.

## Kapan Pakai

Katalog ini dipakai jika task cocok trigger di `Coding/Tech-Stack/Observability/SELECTION-RULES.md`, misalnya:

- Alert perlu eskalasi ke orang
- Butuh proses incident dan postmortem

## Pilihan

### 1. PagerDuty

- **Kapan pilih:** Organisasi dengan on-call formal
- **Kelebihan:** Matang, integrasi luas
- **Kekurangan:** Biaya dan konfigurasi
- **Use case:** Eskalasi 24/7
- **Referensi:** <https://www.pagerduty.com>

### 2. incident.io

- **Kapan pilih:** Koordinasi incident lewat chat
- **Kelebihan:** Workflow dan timeline rapi
- **Kekurangan:** SaaS, lock-in proses
- **Use case:** Tim berbasis Slack/Teams
- **Referensi:** <https://incident.io>

### 3. Grafana Cloud IRM

- **Kapan pilih:** Sudah memakai Grafana Cloud
- **Kelebihan:** On-call dan incident terintegrasi
- **Kekurangan:** Versi cloud, bukan self-host
- **Use case:** Alert dari dashboard Grafana
- **Referensi:** <https://grafana.com/products/cloud/irm/>

### 4. Jira Service Management

- **Kapan pilih:** Ekosistem Atlassian
- **Kelebihan:** Terhubung ticketing; tujuan migrasi Opsgenie
- **Kekurangan:** Konfigurasi cukup berat
- **Use case:** ITSM
- **Referensi:** <https://www.atlassian.com/software/jira/service-management>

### 5. Alertmanager

- **Kapan pilih:** Routing alert Prometheus
- **Kelebihan:** Open source, grouping dan silencing
- **Kekurangan:** Tidak punya jadwal on-call
- **Use case:** Kirim ke chat/webhook
- **Referensi:** <https://prometheus.io/docs/alerting/latest/alertmanager/>

### 6. Uptime Kuma

- **Kapan pilih:** Uptime check dan status page sederhana
- **Kelebihan:** Self-host, mudah
- **Kekurangan:** Bukan incident management penuh
- **Use case:** Service kecil
- **Referensi:** <https://github.com/louislam/uptime-kuma>

## Perbandingan

| Kriteria | PagerDuty | incident.io | Grafana Cloud IRM | Jira Service Management | Alertmanager | Uptime Kuma |
|---|---|---|---|---|---|---|
| On-call schedule | Ya | Ya | Ya | Ya | Tidak | Tidak |
| Self-host | Tidak | Tidak | Tidak | Data Center terbatas | Ya | Ya |
| Cocok | Menengah-besar | Menengah | Pengguna Grafana | Atlassian | Prometheus | Kecil |

## Rekomendasi Default

Jika tidak ada preferensi → pilih **Alertmanager/Uptime Kuma untuk tim kecil; PagerDuty atau sejenis saat ada on-call**, alasan: sesuaikan dengan kematangan proses.

## Catatan Status (per Desember 2026)

- Opsgenie: penjualan dihentikan, akhir dukungan April 2027.
- Grafana OnCall OSS sudah diarsipkan (Maret 2026).
