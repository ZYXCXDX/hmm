---
id: data.data-processing.data-visualization
title: "Visualisasi Data"
type: reference
domain: Data
---

# Visualisasi Data

Panduan memilih grafik dan menyajikan data secara jelas dan tidak menyesatkan.

## Kapan Dipakai

- Menyampaikan tren, perbandingan, atau sebaran
- Laporan dan presentasi
- Dasbor pemantauan
- Tidak untuk membuat tampilan yang melebih-lebihkan

## Alur Kerja

1. Tentukan satu pertanyaan yang ingin dijawab grafik
2. Pilih jenis grafik sesuai pertanyaan (garis untuk waktu, batang untuk perbandingan)
3. Bersihkan data dan tentukan sumbu serta satuan
4. Beri judul, label, dan sumber data
5. Uji keterbacaan, termasuk bagi pembaca buta warna

## Contoh Prompt

```text
Dari tabel ini, sarankan jenis grafik terbaik untuk membandingkan penjualan tiap wilayah dan jelaskan alasannya: [tabel]
```

```text
Tulis kode Python untuk grafik garis tren bulanan dengan sumbu y dimulai dari nol, label jelas, dan palet ramah buta warna.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- pandas dan pustaka grafik Python
- Spreadsheet untuk grafik cepat
- Alat dasbor berbasis web
- DuckDB untuk menyiapkan data sebelum divisualisasikan

## Checklist Kualitas

- [ ] Judul menyatakan temuan
- [ ] Sumbu dan satuan jelas
- [ ] Skala tidak menyesatkan
- [ ] Warna dapat dibedakan
- [ ] Sumber dan tanggal data dicantumkan

## Etika dan Persetujuan

- Jangan memotong sumbu atau memilih data demi menyesatkan
- Cantumkan sumber dan keterbatasan data
- Lindungi identitas individu pada data kecil
- Beri tahu bila angka berasal dari perkiraan
