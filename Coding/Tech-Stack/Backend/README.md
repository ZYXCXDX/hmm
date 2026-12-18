---
id: coding.tech-stack.backend.readme
title: "Backend — Index"
type: readme
domain: Coding
---

# Backend

Logika server: API, authentication, data access, cache, dan queue.

## Daftar Isi

| File | Tipe | Deskripsi |
|---|---|---|
| `SELECTION-RULES.md` | rules | Aturan routing layer ini |
| `API-Architecture/options-catalog.md` | katalog | Gaya API |
| `Authentication/Auth-Protocols-and-Tokens/options-catalog.md` | katalog | Protocol dan token |
| `Authentication/Auth-Providers-and-SSO/options-catalog.md` | katalog | Provider auth |
| `Caching-and-Queues/options-catalog.md` | katalog | Cache dan queue |
| `ORM-and-Validation/options-catalog.md` | katalog | ORM dan validasi |

## Kapan Pakai

- Task menyentuh: REST, GraphQL, gRPC, tRPC, desain endpoint, webhook
- Task menyentuh: JWT, session, OAuth, OIDC, passkey, CSRF
- Task menyentuh: login provider, SSO, Keycloak, Auth0, Better Auth
- Task menyentuh: cache, queue, background job, event, Kafka
- Task menyentuh: ORM, migration, query, validasi input, schema

## Cross-Link

- `Coding/Tech-Stack/SELECTION-RULES.md`
- `Coding/Tech-Stack/README.md`

## Aturan Kontribusi

- Wajib frontmatter (lihat `_meta/templates/frontmatter-spec.md`)
- Katalog mengikuti `_meta/templates/options-catalog.template.md`
- Cek ulang status maintenance dan lisensi tool saat memperbarui; tanpa angka harga
