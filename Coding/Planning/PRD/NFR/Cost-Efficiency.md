---
id: coding.planning.prd.nfr.cost-efficiency
title: "Cost-Efficiency"
type: requirement
domain: Coding
---

# Cost-Efficiency

Menjaga biaya operasional sebanding dengan nilai produk.

## Pertanyaan Penggali

- Apa batas budget bulanan dan siapa pemiliknya?
- Komponen mana yang biayanya naik mengikuti traffic?
- Apa yang dilakukan bila budget terlampaui?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Alert budget | Pada 50%, 80%, 100% dari batas | Billing alert |
| Utilisasi compute | Rata-rata di atas 30% | Dashboard infrastruktur |
| Biaya per pengguna aktif | Dipantau per bulan, tren tidak naik | Laporan biaya / MAU |

## Praktik yang Disarankan

- Beri tag resource per service dan environment.
- Matikan environment non-produksi saat tidak dipakai.
- Atur lifecycle untuk log dan file lama.

## Verifikasi

- Review biaya bulanan.
- Load test untuk memperkirakan biaya saat traffic naik.

## Hindari

- Over-provisioning untuk skala yang belum ada.
- Tidak ada limit pada autoscaling atau API berbayar.

## Template

```text
ID: NFR-COST-EFFICIENCY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
