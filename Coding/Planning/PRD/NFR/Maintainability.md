---
id: coding.planning.prd.nfr.maintainability
title: "Maintainability"
type: requirement
domain: Coding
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

## Template

```text
ID: NFR-MAINTAINABILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
