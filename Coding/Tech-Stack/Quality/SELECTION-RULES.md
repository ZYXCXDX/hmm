---
id: coding.tech-stack.quality.selection
title: "Quality Selection Rules"
type: selection-rules
domain: Coding
---

# Quality — Selection Rules

## Tujuan

Mengarahkan task Quality ke katalog yang tepat. Strategi, framework, data, dan eksekusi testing.

## Trigger → Target

| Trigger | Target |
|---|---|
| strategi test, coverage, apa yang diuji | `Test-Strategy/options-catalog.md` |
| tulis unit/integration/E2E/load test | `Test-Frameworks/options-catalog.md` |
| fixture, seed, mock, masking data | `Test-Data-Management/options-catalog.md` |
| CI test lambat, flaky, sharding, monorepo | `CI-Test-Orchestration/options-catalog.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok atau task ambigu → tanya user tujuan dan constraint. Jika tidak bisa bertanya, default ke `Test-Strategy/options-catalog.md` dan sebutkan asumsi yang dipakai.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
