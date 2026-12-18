---
id: coding.planning.prd.nfr.compatibility
title: "Compatibility"
type: requirement
domain: Coding
---

# Compatibility

Menetapkan platform, browser, device, dan versi yang wajib didukung.

## Pertanyaan Penggali

- Device apa yang dipakai mayoritas pengguna?
- Versi OS atau browser terlama yang didukung?
- Ada integrasi dengan sistem lama?

## Target Terukur (CONTOH, sesuaikan per project)

| Aspek | Contoh target | Cara ukur |
|---|---|---|
| Browser | Dua versi major terakhir Chrome, Firefox, Safari, Edge | Test matrix |
| Lebar layar | Mulai 360 px | Uji responsive |
| API versioning | v1 tetap jalan minimal 6 bulan setelah v2 | Contract test |

## Praktik yang Disarankan

- Tulis support matrix dan publikasikan.
- Gunakan progressive enhancement dan feature detection.
- Versikan API serta format data.

## Verifikasi

- Jalankan E2E test pada matrix utama di CI.
- Uji manual pada satu device kelas bawah.

## Hindari

- Mendukung "semua browser".
- Breaking change tanpa masa deprecation.

## Template

```text
ID: NFR-COMPATIBILITY-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
