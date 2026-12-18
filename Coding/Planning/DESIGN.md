---
id: coding.planning.design
title: "DESIGN"
type: doc
domain: Coding
---

# DESIGN

Rancangan teknis: bagaimana requirement dipenuhi. Contoh di bawah hanya ilustrasi.

## Konteks dan Batasan

- Masalah: `<ringkas, tautkan PRD>`
- Batasan: `<tim, waktu, budget, teknologi wajib>`
- Non-goal: `<yang sengaja tidak dirancang>`

## Arsitektur (CONTOH)

```text
Browser -> Web App -> API -> Database
                       |--> Queue -> Worker -> Email
```

## Komponen

| Komponen | Tanggung jawab | Teknologi |
|---|---|---|
| Web App | UI dan validasi awal | `<pilih dari Tech-Stack>` |
| API | Business logic, authorization | `<framework>` |
| Worker | Job asynchronous | `<queue>` |

## Data Model (CONTOH)

| Entity | Field kunci | Relasi |
|---|---|---|
| User | id, email, role | punya banyak Order |
| Order | id, user_id, status | punya banyak OrderItem |

## Kontrak API (CONTOH)

| Method | Path | Fungsi | Auth |
|---|---|---|---|
| POST | /api/v1/orders | Buat pesanan | User |
| GET | /api/v1/orders/{id} | Detail pesanan | Pemilik/Admin |

## Keputusan (ADR Ringkas)

| Keputusan | Alternatif | Alasan | Konsekuensi |
|---|---|---|---|
| Modular monolith | Microservices | Tim kecil | Jaga batas modul |

## Kualitas

- Security: trust boundary, secret, authorization.
- Error handling: format error, retry, idempotency.
- Observability: log, metric, alert.
- Migrasi dan rollback: `<strategi>`
