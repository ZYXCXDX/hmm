---
id: coding.applications.web-apps.single-file-app.standalone
title: "Standalone HTML"
type: blueprint
domain: Coding
---

# Standalone HTML

## Kapan Pakai

- Satu file .html yang dibuka langsung di browser.
- Kalkulator, form, visualisasi kecil.

Jangan pakai bila: Butuh server, data rahasia, atau banyak halaman.

## Stack yang Disarankan

| Bagian | Pilihan |
|---|---|
| Inti | HTML, CSS, JavaScript inline |
| Simpan data | localStorage |
| Library | Hindari; bila perlu pin versi dari CDN |

## Struktur Folder

```text
app.html
  <head>   meta viewport, <style>
  <body>   markup semantik
  <script> state, render, event
```

## Langkah Build

1. Buat kerangka HTML dengan viewport.
2. Susun style responsive.
3. Tulis state dan fungsi render.
4. Tambah penyimpanan dan export data bila perlu.
5. Uji dibuka lewat file://.

## Checklist Rilis

- [ ] Bekerja offline bila tanpa CDN.
- [ ] Input pengguna tidak dirender lewat innerHTML.
- [ ] Teruji di desktop dan HP.
- [ ] Versi tertulis di footer atau komentar.

## Blueprint Detail

- [Single-File HTML](html.md)
