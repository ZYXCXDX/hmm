---
id: coding.planning.prd.nfr.usability-ux
title: "Usability-UX"
type: requirement
domain: Coding
related:
  - Coding/Tech-Stack/Frontend/UI-UX-Design/Design-Tokens-UX/options-catalog.md
  - Coding/Tech-Stack/Frontend/UI-UX-Design/Design-Tools/options-catalog.md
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

## UX-Core (Inti Pengalaman Pengguna)

UX inti mencakup kemudahan dipelajari, efisiensi, minim kesalahan, dan kepuasan. Ukur dengan tes usability dan metrik tugas, bukan opini.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-UX-001: 90% pengguna baru menyelesaikan tugas utama tanpa bantuan dalam 3 menit (contoh).
NFR-USABILITY-UX-002: Tugas utama maksimal 3 langkah dari halaman awal (contoh).
NFR-USABILITY-UX-003: Pesan error menjelaskan penyebab dan langkah perbaikan (contoh).
```

Checklist:

- [ ] Persona dan tugas utama didefinisikan
- [ ] Tes usability dengan 5 pengguna atau lebih dilakukan
- [ ] Empty, loading, dan error state dirancang
- [ ] Design system dan token dipakai konsisten

## Accessibility-a11y (WCAG)

Aksesibilitas (a11y) memastikan penyandang disabilitas dapat memakai produk. Rujukan umum adalah WCAG (Web Content Accessibility Guidelines) dari W3C; WCAG 2.2 telah menjadi W3C Recommendation pada Oktober 2023. Tentukan level kepatuhan (A, AA, AAA); AA umum dipilih sebagai target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-A11Y-001: Halaman utama memenuhi WCAG 2.2 level AA (contoh).
NFR-USABILITY-A11Y-002: Seluruh fungsi bisa dipakai dengan keyboard dan screen reader (contoh).
NFR-USABILITY-A11Y-003: Rasio kontras teks normal minimal 4,5:1 (kriteria AA) (contoh).
```

Checklist:

- [ ] Audit otomatis (axe/Lighthouse) lulus di CI
- [ ] Uji manual keyboard dan screen reader dilakukan
- [ ] Semantic HTML, label form, dan alt text ada
- [ ] Fokus terlihat dan tidak ada keyboard trap
- [ ] Target ukuran sentuh memadai

## Internationalization-i18n (Internasionalisasi)

i18n menyiapkan produk agar bisa dilokalkan (l10n): teks dipisah dari kode, format tanggal, angka, mata uang, zona waktu, pluralisasi, dan dukungan RTL. Di Indonesia, minimal pertimbangkan bahasa Indonesia dan Inggris serta zona WIB/WITA/WIT.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-I18N-001: Seluruh teks UI berada di file terjemahan, bukan hard-coded (contoh).
NFR-USABILITY-I18N-002: Mendukung id-ID dan en-US; tanggal dan mata uang mengikuti locale (contoh).
NFR-USABILITY-I18N-003: Waktu disimpan UTC dan ditampilkan sesuai zona pengguna (contoh).
```

Checklist:

- [ ] Locale yang didukung ditetapkan
- [ ] Layout tahan teks lebih panjang (30-40%)
- [ ] Encoding UTF-8 end-to-end
- [ ] Pluralisasi dan format memakai library standar (mis. Intl)

## UX-Core (Inti Pengalaman Pengguna)

UX inti mencakup kemudahan dipelajari, efisiensi, minim kesalahan, dan kepuasan. Ukur dengan tes usability dan metrik tugas, bukan opini.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-UX-001: 90% pengguna baru menyelesaikan tugas utama tanpa bantuan dalam 3 menit (contoh).
NFR-USABILITY-UX-002: Tugas utama maksimal 3 langkah dari halaman awal (contoh).
NFR-USABILITY-UX-003: Pesan error menjelaskan penyebab dan langkah perbaikan (contoh).
```

Checklist:

- [ ] Persona dan tugas utama didefinisikan
- [ ] Tes usability dengan 5 pengguna atau lebih dilakukan
- [ ] Empty, loading, dan error state dirancang
- [ ] Design system dan token dipakai konsisten

## Accessibility-a11y (WCAG)

Aksesibilitas (a11y) memastikan penyandang disabilitas dapat memakai produk. Rujukan umum adalah WCAG (Web Content Accessibility Guidelines) dari W3C; WCAG 2.2 telah menjadi W3C Recommendation pada Oktober 2023. Tentukan level kepatuhan (A, AA, AAA); AA umum dipilih sebagai target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-A11Y-001: Halaman utama memenuhi WCAG 2.2 level AA (contoh).
NFR-USABILITY-A11Y-002: Seluruh fungsi bisa dipakai dengan keyboard dan screen reader (contoh).
NFR-USABILITY-A11Y-003: Rasio kontras teks normal minimal 4,5:1 (kriteria AA) (contoh).
```

Checklist:

- [ ] Audit otomatis (axe/Lighthouse) lulus di CI
- [ ] Uji manual keyboard dan screen reader dilakukan
- [ ] Semantic HTML, label form, dan alt text ada
- [ ] Fokus terlihat dan tidak ada keyboard trap
- [ ] Target ukuran sentuh memadai

## Internationalization-i18n (Internasionalisasi)

i18n menyiapkan produk agar bisa dilokalkan (l10n): teks dipisah dari kode, format tanggal, angka, mata uang, zona waktu, pluralisasi, dan dukungan RTL. Di Indonesia, minimal pertimbangkan bahasa Indonesia dan Inggris serta zona WIB/WITA/WIT.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-I18N-001: Seluruh teks UI berada di file terjemahan, bukan hard-coded (contoh).
NFR-USABILITY-I18N-002: Mendukung id-ID dan en-US; tanggal dan mata uang mengikuti locale (contoh).
NFR-USABILITY-I18N-003: Waktu disimpan UTC dan ditampilkan sesuai zona pengguna (contoh).
```

Checklist:

- [ ] Locale yang didukung ditetapkan
- [ ] Layout tahan teks lebih panjang (30-40%)
- [ ] Encoding UTF-8 end-to-end
- [ ] Pluralisasi dan format memakai library standar (mis. Intl)

## UX-Core (Inti Pengalaman Pengguna)

UX inti mencakup kemudahan dipelajari, efisiensi, minim kesalahan, dan kepuasan. Ukur dengan tes usability dan metrik tugas, bukan opini.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-UX-001: 90% pengguna baru menyelesaikan tugas utama tanpa bantuan dalam 3 menit (contoh).
NFR-USABILITY-UX-002: Tugas utama maksimal 3 langkah dari halaman awal (contoh).
NFR-USABILITY-UX-003: Pesan error menjelaskan penyebab dan langkah perbaikan (contoh).
```

Checklist:

- [ ] Persona dan tugas utama didefinisikan
- [ ] Tes usability dengan 5 pengguna atau lebih dilakukan
- [ ] Empty, loading, dan error state dirancang
- [ ] Design system dan token dipakai konsisten

## Accessibility-a11y (WCAG)

Aksesibilitas (a11y) memastikan penyandang disabilitas dapat memakai produk. Rujukan umum adalah WCAG (Web Content Accessibility Guidelines) dari W3C; WCAG 2.2 telah menjadi W3C Recommendation pada Oktober 2023. Tentukan level kepatuhan (A, AA, AAA); AA umum dipilih sebagai target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-A11Y-001: Halaman utama memenuhi WCAG 2.2 level AA (contoh).
NFR-USABILITY-A11Y-002: Seluruh fungsi bisa dipakai dengan keyboard dan screen reader (contoh).
NFR-USABILITY-A11Y-003: Rasio kontras teks normal minimal 4,5:1 (kriteria AA) (contoh).
```

Checklist:

- [ ] Audit otomatis (axe/Lighthouse) lulus di CI
- [ ] Uji manual keyboard dan screen reader dilakukan
- [ ] Semantic HTML, label form, dan alt text ada
- [ ] Fokus terlihat dan tidak ada keyboard trap
- [ ] Target ukuran sentuh memadai

## Internationalization-i18n (Internasionalisasi)

i18n menyiapkan produk agar bisa dilokalkan (l10n): teks dipisah dari kode, format tanggal, angka, mata uang, zona waktu, pluralisasi, dan dukungan RTL. Di Indonesia, minimal pertimbangkan bahasa Indonesia dan Inggris serta zona WIB/WITA/WIT.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-I18N-001: Seluruh teks UI berada di file terjemahan, bukan hard-coded (contoh).
NFR-USABILITY-I18N-002: Mendukung id-ID dan en-US; tanggal dan mata uang mengikuti locale (contoh).
NFR-USABILITY-I18N-003: Waktu disimpan UTC dan ditampilkan sesuai zona pengguna (contoh).
```

Checklist:

- [ ] Locale yang didukung ditetapkan
- [ ] Layout tahan teks lebih panjang (30-40%)
- [ ] Encoding UTF-8 end-to-end
- [ ] Pluralisasi dan format memakai library standar (mis. Intl)

## UX-Core (Inti Pengalaman Pengguna)

UX inti mencakup kemudahan dipelajari, efisiensi, minim kesalahan, dan kepuasan. Ukur dengan tes usability dan metrik tugas, bukan opini.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-UX-001: 90% pengguna baru menyelesaikan tugas utama tanpa bantuan dalam 3 menit (contoh).
NFR-USABILITY-UX-002: Tugas utama maksimal 3 langkah dari halaman awal (contoh).
NFR-USABILITY-UX-003: Pesan error menjelaskan penyebab dan langkah perbaikan (contoh).
```

Checklist:

- [ ] Persona dan tugas utama didefinisikan
- [ ] Tes usability dengan 5 pengguna atau lebih dilakukan
- [ ] Empty, loading, dan error state dirancang
- [ ] Design system dan token dipakai konsisten

## Accessibility-a11y (WCAG)

Aksesibilitas (a11y) memastikan penyandang disabilitas dapat memakai produk. Rujukan umum adalah WCAG (Web Content Accessibility Guidelines) dari W3C; WCAG 2.2 telah menjadi W3C Recommendation pada Oktober 2023. Tentukan level kepatuhan (A, AA, AAA); AA umum dipilih sebagai target.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-A11Y-001: Halaman utama memenuhi WCAG 2.2 level AA (contoh).
NFR-USABILITY-A11Y-002: Seluruh fungsi bisa dipakai dengan keyboard dan screen reader (contoh).
NFR-USABILITY-A11Y-003: Rasio kontras teks normal minimal 4,5:1 (kriteria AA) (contoh).
```

Checklist:

- [ ] Audit otomatis (axe/Lighthouse) lulus di CI
- [ ] Uji manual keyboard dan screen reader dilakukan
- [ ] Semantic HTML, label form, dan alt text ada
- [ ] Fokus terlihat dan tidak ada keyboard trap
- [ ] Target ukuran sentuh memadai

## Internationalization-i18n (Internasionalisasi)

i18n menyiapkan produk agar bisa dilokalkan (l10n): teks dipisah dari kode, format tanggal, angka, mata uang, zona waktu, pluralisasi, dan dukungan RTL. Di Indonesia, minimal pertimbangkan bahasa Indonesia dan Inggris serta zona WIB/WITA/WIT.

Template requirement (CONTOH, sesuaikan angkanya):

```text
NFR-USABILITY-I18N-001: Seluruh teks UI berada di file terjemahan, bukan hard-coded (contoh).
NFR-USABILITY-I18N-002: Mendukung id-ID dan en-US; tanggal dan mata uang mengikuti locale (contoh).
NFR-USABILITY-I18N-003: Waktu disimpan UTC dan ditampilkan sesuai zona pengguna (contoh).
```

Checklist:

- [ ] Locale yang didukung ditetapkan
- [ ] Layout tahan teks lebih panjang (30-40%)
- [ ] Encoding UTF-8 end-to-end
- [ ] Pluralisasi dan format memakai library standar (mis. Intl)

## Template

```text
ID: NFR-USABILITY-UX-001
Requirement: <pernyataan terukur>
Target: <angka + kondisi>
Cara ukur: <tool atau metode>
Prioritas: Must | Should | Could
Owner: <nama/peran>
```
