---
id: coding.tech-stack.observability.selection
title: "Observability Selection Rules"
type: selection-rules
domain: Coding
---

# Observability — Selection Rules

## Tujuan

Mengarahkan task Observability ke katalog yang tepat. Logging, metrics, tracing, dan incident response.

## Trigger → Target

| Trigger | Target |
|---|---|
| log, audit trail, error message production | `Logging/options-catalog.md` |
| metric, dashboard, SLO, alert rule | `Metrics/options-catalog.md` |
| trace, request lambat lintas service, error tracking | `Tracing/options-catalog.md` |
| on-call, eskalasi, incident, status page | `Incident-Tooling/options-catalog.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok atau task ambigu → tanya user tujuan dan constraint. Jika tidak bisa bertanya, default ke `Metrics/options-catalog.md` dan sebutkan asumsi yang dipakai.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
