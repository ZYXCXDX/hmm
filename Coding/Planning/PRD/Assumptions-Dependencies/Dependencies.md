---
id: coding.planning.prd.assumptions-dependencies.dependencies
title: "Dependencies"
type: requirement
domain: Coding
---

# Assumptions dan Dependencies

Mencatat hal yang dianggap benar dan hal di luar kendali tim.

## Assumptions (CONTOH)

| ID | Asumsi | Jika salah | Cara validasi | Status |
|---|---|---|---|---|
| A-01 | Pengguna punya smartphone | Perlu alternatif desktop | Survei | Belum |
| A-02 | Volume transaksi di bawah 500/hari | Desain ulang laporan | Data toko | Valid |

## Dependencies (CONTOH)

| ID | Ketergantungan | Tipe | Owner | Dibutuhkan pada | Fallback |
|---|---|---|---|---|---|
| D-01 | Provider email | Eksternal | DevOps | Fase 2 | Provider cadangan |
| D-02 | Desain UI | Internal | Designer | Fase 1 | Komponen library |

## Constraints

- `<batasan teknis, legal, atau organisasi yang tidak bisa diubah>`

## Template

```text
ID:
Pernyataan:
Dampak bila gagal:
Owner:
Tenggat:
Mitigasi:
```

## Aturan

- Tiap dependency punya satu owner.
- Tinjau daftar ini di setiap review fase.
- Asumsi yang terbukti salah dipindahkan menjadi risiko di [PLAN](../../PLAN.md).
