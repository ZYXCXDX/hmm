---
id: coding.planning.prd.goals-and-users.goals-kpi
title: "Goals-KPI"
type: requirement
domain: Coding
---

# Goals dan KPI

Menyatakan hasil yang dikejar dan cara membuktikannya.

## Tujuan

- Tujuan bisnis: `<hasil bagi organisasi>`
- Tujuan pengguna: `<hasil bagi pengguna>`

## KPI (CONTOH)

| Tujuan | KPI | Baseline | Target | Cara ukur |
|---|---|---|---|---|
| Stok akurat | Selisih stok fisik vs sistem | 15% | di bawah 3% | Stock opname bulanan |
| Pencatatan cepat | Waktu input transaksi | 3 menit | di bawah 1 menit | Event analytics |
| Adopsi | Toko aktif mingguan | 0 | 20 dalam 3 bulan | Dashboard |

## Guardrail Metric

Metrik yang tidak boleh memburuk, misalnya error rate dan keluhan pengguna.

## Non-Goals

- `<hal yang sengaja tidak dikejar>`

## Aturan Menulis

- Spesifik, terukur, dan punya tenggat.
- Catat baseline sebelum membangun; bila belum ada, jadwalkan pengukuran.
- Maksimal 3-5 KPI utama.

## Review

- Kapan dievaluasi: `<tanggal>`
- Siapa pemilik KPI: `<nama/peran>`
- Keputusan bila target tidak tercapai: `<iterasi, pivot, hentikan>`
