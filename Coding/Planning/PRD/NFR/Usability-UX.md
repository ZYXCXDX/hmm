---
id: coding.planning.prd.nfr.usability-ux
title: "Usability-UX"
type: requirement
domain: Coding
---

# Usability-UX

Memastikan pengguna target bisa menyelesaikan tugas dengan mudah dan inklusif.

## Pertanyaan Penggali

- Tugas utama apa yang harus tuntas tanpa bantuan?
- Bagaimana tingkat literasi digital pengguna?
- Bahasa apa yang dipakai?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Task success | Minimal 90% pada uji dengan 5 pengguna | Usability test |
| Accessibility | WCAG 2.1 level AA | axe + uji keyboard |
| Waktu onboarding | Tugas pertama di bawah 3 menit | Observasi |

## Praktik yang Disarankan

- Konsisten dalam istilah, tombol, dan pola.
- Pesan error menjelaskan cara memperbaiki.
- Sediakan loading, empty, dan error state.

## Verifikasi

- Uji prototype sebelum coding penuh.
- Kumpulkan feedback setelah rilis.

## Hindari

- Menilai UX hanya dari selera tim.
- Informasi yang disampaikan lewat warna saja.

## Template

```text
ID: NFR-USABILITY-UX-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
