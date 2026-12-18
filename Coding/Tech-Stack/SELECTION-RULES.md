---
id: coding.tech-stack.selection
title: "Tech-Stack Selection Rules"
type: selection-rules
domain: Coding
---

# Tech-Stack — Selection Rules

## Tujuan

Mengarahkan task pemilihan teknologi ke layer yang tepat; layer kemudian mengarahkan ke katalog. Task full-stack biasanya berurutan: Database → Backend → Frontend → Infrastructure, lalu Quality, Security, Observability.

## Trigger → Target

| Trigger | Target |
|---|---|
| UI, frontend, styling, component, browser | `Frontend/SELECTION-RULES.md` |
| API, server, auth, ORM, queue | `Backend/SELECTION-RULES.md` |
| database, storage, search | `Database/SELECTION-RULES.md` |
| deploy, container, CI/CD, hosting, network | `Infrastructure/SELECTION-RULES.md` |
| test, QA, flaky | `Quality/SELECTION-RULES.md` |
| security, secret, vulnerability, compliance | `Security/SELECTION-RULES.md` |
| monitoring, log, metric, trace, incident | `Observability/SELECTION-RULES.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok → tanya user jenis aplikasi, stack yang sudah ada, dan constraint. Untuk web app tanpa preferensi, mulai dari `Frontend/SELECTION-RULES.md` dan `Backend/SELECTION-RULES.md`.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
