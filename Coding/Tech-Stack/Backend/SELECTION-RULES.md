---
id: coding.tech-stack.backend.selection
title: "Backend Selection Rules"
type: selection-rules
domain: Coding
---

# Backend — Selection Rules

## Tujuan

Mengarahkan task Backend ke katalog yang tepat. Logika server: API, authentication, data access, cache, dan queue.

## Trigger → Target

| Trigger | Target |
|---|---|
| REST, GraphQL, gRPC, tRPC, desain endpoint, webhook | `API-Architecture/options-catalog.md` |
| JWT, session, OAuth, OIDC, passkey, CSRF | `Authentication/Auth-Protocols-and-Tokens/options-catalog.md` |
| login provider, SSO, Keycloak, Auth0, Better Auth | `Authentication/Auth-Providers-and-SSO/options-catalog.md` |
| cache, queue, background job, event, Kafka | `Caching-and-Queues/options-catalog.md` |
| ORM, migration, query, validasi input, schema | `ORM-and-Validation/options-catalog.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok atau task ambigu → tanya user tujuan dan constraint. Jika tidak bisa bertanya, default ke `API-Architecture/options-catalog.md` dan sebutkan asumsi yang dipakai.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
