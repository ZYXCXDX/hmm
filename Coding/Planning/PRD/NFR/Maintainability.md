---
id: coding.planning.prd.nfr.maintainability
title: "Maintainability"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Quality/Test-Strategy/options-catalog.md
  - Coding/General/Testing.md
---

# Maintainability

Menjaga kode mudah dipahami, diubah, dan diwariskan.

## Pertanyaan Penggali

- Siapa yang akan merawat setelah rilis?
- Bagian mana yang paling sering berubah?
- Berapa lama developer baru boleh butuh untuk setup?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Setup lokal | Di bawah 30 menit | Uji oleh anggota baru |
| Test coverage logic inti | Minimal 70% | Coverage report |
| Lint dan format | Tanpa error di CI | Pipeline CI |

## Praktik yang Disarankan

- Pisahkan domain logic dari framework.
- Catat keputusan penting dalam ADR.
- Update dependency secara rutin dan kecil-kecil.

## Verifikasi

- Code review wajib sebelum merge.
- Pantau lama waktu dari commit ke produksi.

## Hindari

- Mengejar coverage tanpa assertion bermakna.
- Dokumentasi yang hanya ada di kepala satu orang.

## Code-Quality (Kualitas Kode)

Kualitas kode menentukan biaya perubahan di masa depan: keterbacaan, modularitas, test, dokumentasi, dan konsistensi gaya. Atur lewat standar coding, linter, formatter, code review, dan gerbang kualitas di CI.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-MAINTAINABILITY-CQ-001: Lint dan format wajib lulus sebelum merge (contoh).
NFR-MAINTAINABILITY-CQ-002: Cakupan test modul inti minimal 70% dan tanpa test yang flaky (contoh).
NFR-MAINTAINABILITY-CQ-003: Setiap PR direview minimal satu orang; fungsi di bawah 50 baris bila memungkinkan (contoh).
```

Checklist:

- [ ] Standar coding dan struktur folder terdokumentasi
- [ ] Linter, formatter, type check berjalan di CI
- [ ] Keputusan arsitektur dicatat (ADR)
- [ ] Utang teknis dilacak dan dijadwalkan
- [ ] Dependensi diperbarui berkala

## Code-Quality (Kualitas Kode)

Kualitas kode menentukan biaya perubahan di masa depan: keterbacaan, modularitas, test, dokumentasi, dan konsistensi gaya. Atur lewat standar coding, linter, formatter, code review, dan gerbang kualitas di CI.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-MAINTAINABILITY-CQ-001: Lint dan format wajib lulus sebelum merge (contoh).
NFR-MAINTAINABILITY-CQ-002: Cakupan test modul inti minimal 70% dan tanpa test yang flaky (contoh).
NFR-MAINTAINABILITY-CQ-003: Setiap PR direview minimal satu orang; fungsi di bawah 50 baris bila memungkinkan (contoh).
```

Checklist:

- [ ] Standar coding dan struktur folder terdokumentasi
- [ ] Linter, formatter, type check berjalan di CI
- [ ] Keputusan arsitektur dicatat (ADR)
- [ ] Utang teknis dilacak dan dijadwalkan
- [ ] Dependensi diperbarui berkala

## Code-Quality (Kualitas Kode)

Kualitas kode menentukan biaya perubahan di masa depan: keterbacaan, modularitas, test, dokumentasi, dan konsistensi gaya. Atur lewat standar coding, linter, formatter, code review, dan gerbang kualitas di CI.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-MAINTAINABILITY-CQ-001: Lint dan format wajib lulus sebelum merge (contoh).
NFR-MAINTAINABILITY-CQ-002: Cakupan test modul inti minimal 70% dan tanpa test yang flaky (contoh).
NFR-MAINTAINABILITY-CQ-003: Setiap PR direview minimal satu orang; fungsi di bawah 50 baris bila memungkinkan (contoh).
```

Checklist:

- [ ] Standar coding dan struktur folder terdokumentasi
- [ ] Linter, formatter, type check berjalan di CI
- [ ] Keputusan arsitektur dicatat (ADR)
- [ ] Utang teknis dilacak dan dijadwalkan
- [ ] Dependensi diperbarui berkala

## Code-Quality (Kualitas Kode)

Kualitas kode menentukan biaya perubahan di masa depan: keterbacaan, modularitas, test, dokumentasi, dan konsistensi gaya. Atur lewat standar coding, linter, formatter, code review, dan gerbang kualitas di CI.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-MAINTAINABILITY-CQ-001: Lint dan format wajib lulus sebelum merge (contoh).
NFR-MAINTAINABILITY-CQ-002: Cakupan test modul inti minimal 70% dan tanpa test yang flaky (contoh).
NFR-MAINTAINABILITY-CQ-003: Setiap PR direview minimal satu orang; fungsi di bawah 50 baris bila memungkinkan (contoh).
```

Checklist:

- [ ] Standar coding dan struktur folder terdokumentasi
- [ ] Linter, formatter, type check berjalan di CI
- [ ] Keputusan arsitektur dicatat (ADR)
- [ ] Utang teknis dilacak dan dijadwalkan
- [ ] Dependensi diperbarui berkala

## Template

```text
ID: NFR-MAINTAINABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
