---
id: coding.planning.prd.nfr.cost-efficiency
title: "Cost-Efficiency"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Infrastructure/Server-and-Hosting/options-catalog.md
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

## Resource-Cost (Kuota dan Batas Anggaran)

Kendalikan biaya lewat kuota resource, batas anggaran (budget), alert pengeluaran, dan tagging biaya per layanan atau tim. Hitung juga biaya per pengguna atau per transaksi (unit economics).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COST-RES-001: Biaya infrastruktur maksimum Rp 10 juta per bulan; alert pada 80% anggaran (contoh).
NFR-COST-RES-002: Biaya per 1.000 permintaan di bawah Rp 500 (contoh).
NFR-COST-RES-003: Kuota API pihak ketiga dipantau dan degradasi anggun saat 90% terpakai (contoh).
NFR-COST-RES-004: Resource non-produksi dimatikan di luar jam kerja (contoh).
```

Checklist:

- [ ] Budget dan owner biaya ditetapkan
- [ ] Resource diberi tag biaya
- [ ] Alert anggaran aktif
- [ ] Autoscaling punya batas maksimum
- [ ] Resource menganggur ditinjau berkala

## Resource-Cost (Kuota dan Batas Anggaran)

Kendalikan biaya lewat kuota resource, batas anggaran (budget), alert pengeluaran, dan tagging biaya per layanan atau tim. Hitung juga biaya per pengguna atau per transaksi (unit economics).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COST-RES-001: Biaya infrastruktur maksimum Rp 10 juta per bulan; alert pada 80% anggaran (contoh).
NFR-COST-RES-002: Biaya per 1.000 permintaan di bawah Rp 500 (contoh).
NFR-COST-RES-003: Kuota API pihak ketiga dipantau dan degradasi anggun saat 90% terpakai (contoh).
NFR-COST-RES-004: Resource non-produksi dimatikan di luar jam kerja (contoh).
```

Checklist:

- [ ] Budget dan owner biaya ditetapkan
- [ ] Resource diberi tag biaya
- [ ] Alert anggaran aktif
- [ ] Autoscaling punya batas maksimum
- [ ] Resource menganggur ditinjau berkala

## Resource-Cost (Kuota dan Batas Anggaran)

Kendalikan biaya lewat kuota resource, batas anggaran (budget), alert pengeluaran, dan tagging biaya per layanan atau tim. Hitung juga biaya per pengguna atau per transaksi (unit economics).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COST-RES-001: Biaya infrastruktur maksimum Rp 10 juta per bulan; alert pada 80% anggaran (contoh).
NFR-COST-RES-002: Biaya per 1.000 permintaan di bawah Rp 500 (contoh).
NFR-COST-RES-003: Kuota API pihak ketiga dipantau dan degradasi anggun saat 90% terpakai (contoh).
NFR-COST-RES-004: Resource non-produksi dimatikan di luar jam kerja (contoh).
```

Checklist:

- [ ] Budget dan owner biaya ditetapkan
- [ ] Resource diberi tag biaya
- [ ] Alert anggaran aktif
- [ ] Autoscaling punya batas maksimum
- [ ] Resource menganggur ditinjau berkala

## Resource-Cost (Kuota dan Batas Anggaran)

Kendalikan biaya lewat kuota resource, batas anggaran (budget), alert pengeluaran, dan tagging biaya per layanan atau tim. Hitung juga biaya per pengguna atau per transaksi (unit economics).

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-COST-RES-001: Biaya infrastruktur maksimum Rp 10 juta per bulan; alert pada 80% anggaran (contoh).
NFR-COST-RES-002: Biaya per 1.000 permintaan di bawah Rp 500 (contoh).
NFR-COST-RES-003: Kuota API pihak ketiga dipantau dan degradasi anggun saat 90% terpakai (contoh).
NFR-COST-RES-004: Resource non-produksi dimatikan di luar jam kerja (contoh).
```

Checklist:

- [ ] Budget dan owner biaya ditetapkan
- [ ] Resource diberi tag biaya
- [ ] Alert anggaran aktif
- [ ] Autoscaling punya batas maksimum
- [ ] Resource menganggur ditinjau berkala

## Template

```text
ID: NFR-COST-EFFICIENCY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
