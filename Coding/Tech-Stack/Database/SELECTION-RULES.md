---
id: coding.tech-stack.database.selection
title: "Database Selection Rules"
type: selection-rules
domain: Coding
---

# Database — Selection Rules

## Tujuan

Mengarahkan task Database ke katalog yang tepat. Penyimpanan data: SQL, NoSQL, search, vector, dan object storage.

## Trigger → Target

| Trigger | Target |
|---|---|
| tabel, relasi, transaksi, SQL, PostgreSQL | `Relational-SQL/options-catalog.md` |
| document, schema fleksibel, key-value, wide-column | `Document-NoSQL/options-catalog.md` |
| full-text search, autocomplete, vector, cache store | `In-Memory-and-Search/options-catalog.md` |
| upload file, blob, media, backup, S3 | `Object-Storage/options-catalog.md` |

## Aturan Routing

1. Cocokkan semua trigger; task bisa menuju lebih dari satu target.
2. Ikuti stack yang sudah ada di project sebelum menyarankan yang baru.
3. Constraint eksplisit dari user (lisensi, self-host, bahasa, budget) mengalahkan Rekomendasi Default.

## Fallback

Jika tidak ada yang cocok atau task ambigu → tanya user tujuan dan constraint. Jika tidak bisa bertanya, default ke `Relational-SQL/options-catalog.md` dan sebutkan asumsi yang dipakai.

## Referensi

- `_meta/selection-algorithm.md`
- `_meta/taxonomy.md`
