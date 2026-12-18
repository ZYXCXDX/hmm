---
id: data.data-processing.structured-csv
title: "Data Terstruktur dan CSV"
type: reference
domain: Data
---

# Data Terstruktur dan CSV

Panduan membersihkan, menggabungkan, dan memeriksa data tabel seperti CSV dan spreadsheet.

## Kapan Dipakai

- Membersihkan data yang berantakan
- Menggabungkan beberapa berkas tabel
- Menghitung ringkasan seperti total, rata-rata, dan jumlah
- Hati-hati bila data memuat informasi pribadi

## Alur Kerja

1. Simpan salinan data asli
2. Periksa kolom, tipe data, nilai kosong, dan duplikat
3. Tulis aturan pembersihan secara jelas
4. Terapkan lewat kode atau spreadsheet dan catat langkahnya
5. Validasi hasil dengan sampel manual dan jumlah baris

## Contoh Prompt

```text
Berikut dua baris contoh CSV: [contoh]. Tulis kode Python dengan pandas untuk mengganti format tanggal ke YYYY-MM-DD dan menghapus baris duplikat.
```

```text
Jelaskan langkah demi langkah cara menggabungkan dua tabel berdasarkan kolom id di spreadsheet, beserta risiko duplikasi.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- pandas untuk Python
- DuckDB untuk SQL pada berkas lokal
- OpenRefine untuk pembersihan interaktif
- Spreadsheet untuk data kecil

## Checklist Kualitas

- [ ] Jumlah baris sebelum dan sesudah dicatat
- [ ] Tipe data benar
- [ ] Nilai kosong ditangani sengaja
- [ ] Langkah bisa diulang
- [ ] Hasil dibandingkan dengan sampel manual

## Etika dan Persetujuan

- Jangan mengunggah data pribadi ke layanan yang tidak disetujui
- Anonimkan atau samarkan data sensitif sebelum dibagikan
- Patuhi aturan pelindungan data pribadi yang berlaku
- Catat sumber dan izin penggunaan dataset
