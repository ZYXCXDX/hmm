---
id: data.data-processing.readme
title: "Pemrosesan Data"
type: reference
domain: Data
---

# Pemrosesan Data

Panduan membersihkan, mengubah, dan menganalisis data dengan bantuan AI.

## Kapan Dipakai

- Data berantakan dari banyak berkas
- Menulis rumus, kueri, atau skrip
- Ringkasan statistik awal

## Alur Kerja

1. Simpan data mentah tanpa diubah
2. Periksa skema, tipe, nilai kosong, dan duplikat
3. Minta kode transformasi, bukan hanya hasil
4. Jalankan pada sampel lalu seluruh data
5. Cocokkan jumlah baris dan total sebelum serta sesudah

## Contoh Prompt

```text
Tulis skrip pandas untuk menyeragamkan format tanggal dan menghapus duplikat berdasarkan id. Cetak jumlah baris sebelum dan sesudah.
```

```text
Dengan kolom (tanggal, cabang, nilai), buat kueri SQL total bulanan per cabang dan jelaskan penanganan nilai kosong.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- pandas: pustaka Python
- DuckDB: SQL untuk berkas lokal
- OpenRefine: pembersihan data interaktif
- Spreadsheet: data kecil

## Checklist Kualitas

- [ ] Langkah bisa diulang
- [ ] Jumlah dan total terekonsiliasi
- [ ] Pencilan diperiksa, tidak dibuang diam-diam
- [ ] Asumsi terdokumentasi

## Etika dan Persetujuan

- Anonimkan data pribadi sebelum dikirim ke layanan AI
- Pastikan dasar hukum pemrosesan (UU Pelindungan Data Pribadi)
- Jangan memanipulasi data demi kesimpulan

## Daftar Panduan

- [Structured CSV](Structured-CSV.md): Membersihkan dan mengolah tabel
- [Data Visualization](Data-Visualization.md): Grafik dan dasbor yang jujur
- [Information Extraction](Information-Extraction.md): Mengambil data terstruktur dari teks atau dokumen
