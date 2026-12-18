---
id: coding.planning.prd.nfr.observability
title: "Observability"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Observability/Logging/options-catalog.md
  - Coding/Tech-Stack/Observability/Metrics/options-catalog.md
  - Coding/Tech-Stack/Observability/Tracing/options-catalog.md
  - Coding/Tech-Stack/Infrastructure/DevOps-and-CICD/options-catalog.md
---

# Observability

Membuat kondisi sistem bisa diketahui dan masalah bisa dilacak.

## Pertanyaan Penggali

- Gejala apa yang dirasakan pengguna saat gagal?
- Siapa yang menerima alert?
- Data apa yang tidak boleh masuk log?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Structured log | Semua request punya request_id | Cek log |
| Golden signals | Latency, traffic, error, saturation | Dashboard |
| Alert | Error rate di atas 2% selama 5 menit | Alert rule |

## Praktik yang Disarankan

- Gunakan log berformat JSON dan korelasikan dengan trace.
- Alert berdasarkan dampak ke pengguna.
- Setiap alert punya runbook.

## Verifikasi

- Picu error buatan dan pastikan alert terkirim.
- Telusuri satu request dari ujung ke ujung.

## Hindari

- Log password, token, atau data pribadi.
- Terlalu banyak alert sampai diabaikan.

## Ops-Telemetry (Logging, Alert, Deployability, Feature Flags)

Telemetry (log, metrik, trace) membuat perilaku sistem terlihat. Alert memberi tahu manusia saat SLO terancam. Deployability adalah kemudahan rilis aman (CI/CD, rollback). Feature flag memisahkan deploy dari release sehingga fitur bisa dinyalakan bertahap atau dimatikan cepat.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-OBSERVABILITY-OPS-001: Log terstruktur (JSON) dengan correlation ID, tanpa PII (contoh).
NFR-OBSERVABILITY-OPS-002: Alert on-call hanya untuk kondisi yang butuh tindakan; false positive di bawah 20% (contoh).
NFR-OBSERVABILITY-OPS-003: Deploy ke produksi otomatis dengan rollback di bawah 10 menit (contoh).
NFR-OBSERVABILITY-OPS-004: Fitur berisiko dirilis lewat feature flag dengan kill switch dan flag usang dibersihkan dalam 30 hari (contoh).
```

Checklist:

- [ ] Log, metrik, dan trace tersedia untuk alur utama
- [ ] Dashboard dan alert terhubung ke runbook
- [ ] Pipeline CI/CD dan prosedur rollback diuji
- [ ] Feature flag punya owner dan tanggal kedaluwarsa
- [ ] Retensi log sesuai kebijakan privasi

## Ops-Telemetry (Logging, Alert, Deployability, Feature Flags)

Telemetry (log, metrik, trace) membuat perilaku sistem terlihat. Alert memberi tahu manusia saat SLO terancam. Deployability adalah kemudahan rilis aman (CI/CD, rollback). Feature flag memisahkan deploy dari release sehingga fitur bisa dinyalakan bertahap atau dimatikan cepat.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-OBSERVABILITY-OPS-001: Log terstruktur (JSON) dengan correlation ID, tanpa PII (contoh).
NFR-OBSERVABILITY-OPS-002: Alert on-call hanya untuk kondisi yang butuh tindakan; false positive di bawah 20% (contoh).
NFR-OBSERVABILITY-OPS-003: Deploy ke produksi otomatis dengan rollback di bawah 10 menit (contoh).
NFR-OBSERVABILITY-OPS-004: Fitur berisiko dirilis lewat feature flag dengan kill switch dan flag usang dibersihkan dalam 30 hari (contoh).
```

Checklist:

- [ ] Log, metrik, dan trace tersedia untuk alur utama
- [ ] Dashboard dan alert terhubung ke runbook
- [ ] Pipeline CI/CD dan prosedur rollback diuji
- [ ] Feature flag punya owner dan tanggal kedaluwarsa
- [ ] Retensi log sesuai kebijakan privasi

## Ops-Telemetry (Logging, Alert, Deployability, Feature Flags)

Telemetry (log, metrik, trace) membuat perilaku sistem terlihat. Alert memberi tahu manusia saat SLO terancam. Deployability adalah kemudahan rilis aman (CI/CD, rollback). Feature flag memisahkan deploy dari release sehingga fitur bisa dinyalakan bertahap atau dimatikan cepat.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-OBSERVABILITY-OPS-001: Log terstruktur (JSON) dengan correlation ID, tanpa PII (contoh).
NFR-OBSERVABILITY-OPS-002: Alert on-call hanya untuk kondisi yang butuh tindakan; false positive di bawah 20% (contoh).
NFR-OBSERVABILITY-OPS-003: Deploy ke produksi otomatis dengan rollback di bawah 10 menit (contoh).
NFR-OBSERVABILITY-OPS-004: Fitur berisiko dirilis lewat feature flag dengan kill switch dan flag usang dibersihkan dalam 30 hari (contoh).
```

Checklist:

- [ ] Log, metrik, dan trace tersedia untuk alur utama
- [ ] Dashboard dan alert terhubung ke runbook
- [ ] Pipeline CI/CD dan prosedur rollback diuji
- [ ] Feature flag punya owner dan tanggal kedaluwarsa
- [ ] Retensi log sesuai kebijakan privasi

## Ops-Telemetry (Logging, Alert, Deployability, Feature Flags)

Telemetry (log, metrik, trace) membuat perilaku sistem terlihat. Alert memberi tahu manusia saat SLO terancam. Deployability adalah kemudahan rilis aman (CI/CD, rollback). Feature flag memisahkan deploy dari release sehingga fitur bisa dinyalakan bertahap atau dimatikan cepat.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-OBSERVABILITY-OPS-001: Log terstruktur (JSON) dengan correlation ID, tanpa PII (contoh).
NFR-OBSERVABILITY-OPS-002: Alert on-call hanya untuk kondisi yang butuh tindakan; false positive di bawah 20% (contoh).
NFR-OBSERVABILITY-OPS-003: Deploy ke produksi otomatis dengan rollback di bawah 10 menit (contoh).
NFR-OBSERVABILITY-OPS-004: Fitur berisiko dirilis lewat feature flag dengan kill switch dan flag usang dibersihkan dalam 30 hari (contoh).
```

Checklist:

- [ ] Log, metrik, dan trace tersedia untuk alur utama
- [ ] Dashboard dan alert terhubung ke runbook
- [ ] Pipeline CI/CD dan prosedur rollback diuji
- [ ] Feature flag punya owner dan tanggal kedaluwarsa
- [ ] Retensi log sesuai kebijakan privasi

## Template

```text
ID: NFR-OBSERVABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
