---
id: coding.languages.query-and-shell.sql
title: "sql"
type: reference
domain: Coding
related:
  - Coding/General/Optimization.md
---

# SQL

## Kapan dipakai
Query dan modifikasi data relasional, reporting, dan analytics. Dialek (PostgreSQL, MySQL, SQL Server, SQLite) berbeda; sebutkan dialek saat meminta bantuan.

## Sintaks inti (PostgreSQL)
```sql
CREATE TABLE orders (
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  customer_id bigint NOT NULL REFERENCES customers(id),
  total       numeric(12,2) NOT NULL CHECK (total >= 0),
  created_at  timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ON orders (customer_id, created_at DESC);

-- order terakhir tiap customer
WITH ranked AS (
  SELECT o.*, row_number() OVER (
           PARTITION BY customer_id ORDER BY created_at DESC) AS rn
  FROM orders o
)
SELECT c.name, r.total
FROM customers c
LEFT JOIN ranked r ON r.customer_id = c.id AND r.rn = 1;

INSERT INTO stock (sku, qty) VALUES ('A1', 5)
ON CONFLICT (sku) DO UPDATE SET qty = stock.qty + EXCLUDED.qty;
```

## Idiom
- Sebutkan kolom secara eksplisit; CTE untuk memecah logika.
- Constraint di database, bukan hanya di aplikasi.
- Parameterized query selalu.
- Transaction untuk perubahan multi-statement.

## Pitfalls
- `NULL = NULL` bukan true; pakai `IS NULL`. `NOT IN` dengan NULL memberi hasil kosong.
- Filter tabel kanan di `WHERE` mengubah `LEFT JOIN` menjadi inner join.
- `UPDATE`/`DELETE` tanpa `WHERE`.
- Fungsi pada kolom di `WHERE` bisa membuat index tidak terpakai.
- `OFFSET` besar lambat; pakai keyset pagination.
- `float` untuk uang.

## Tooling dan testing
- Analisis: `EXPLAIN (ANALYZE, BUFFERS)`; ingat `ANALYZE` benar-benar mengeksekusi query.
- Migrasi: Flyway, Liquibase, atau tool bawaan framework.
- Lint: SQLFluff. Test dengan database asli via container.
