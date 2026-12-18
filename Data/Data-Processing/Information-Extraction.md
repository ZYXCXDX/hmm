---
id: data.data-processing.information-extraction
title: "Ekstraksi Informasi"
type: reference
domain: Data
---

# Ekstraksi Informasi

Panduan mengambil entitas, tanggal, jumlah, dan fakta lain dari dokumen menjadi data terstruktur.

## Kapan Dipakai

- Memindahkan data dari faktur, kontrak, atau surat
- Mengubah teks bebas menjadi tabel
- Mengurutkan dan menandai email atau ulasan
- Perlu verifikasi manusia untuk dokumen penting

## Alur Kerja

1. Tentukan skema: kolom dan tipe yang diharapkan
2. Siapkan beberapa contoh dokumen dan jawaban benar
3. Jalankan ekstraksi dengan keluaran terstruktur
4. Bandingkan hasil dengan jawaban benar dan perbaiki prompt
5. Tandai hasil yang tidak yakin untuk ditinjau manusia

## Contoh Prompt

```text
Ekstrak dari teks ini: nama pemasok, tanggal, total, dan mata uang. Keluarkan sebagai JSON; isi null bila tidak ada: [teks]
```

```text
Kelompokkan ulasan berikut menurut topik dan sentimen, keluarkan sebagai tabel dengan kutipan pendek: [ulasan]
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- Model bahasa dengan keluaran terstruktur
- OCR untuk dokumen hasil pindai
- pandas dan DuckDB untuk menampung dan memeriksa hasil
- Spreadsheet untuk tinjauan manual

## Checklist Kualitas

- [ ] Skema keluaran konsisten
- [ ] Nilai tidak ditebak bila tidak ada
- [ ] Angka dan tanggal cocok dengan dokumen
- [ ] Akurasi diuji pada sampel
- [ ] Alur tinjauan manusia tersedia

## Etika dan Persetujuan

- Dokumen sering memuat data pribadi; proses sesuai aturan pelindungan data
- Jangan mengirim dokumen rahasia ke layanan tanpa persetujuan
- Simpan hasil secara aman dan hapus bila tidak lagi perlu
- Verifikasi sebelum dipakai untuk keputusan keuangan atau hukum
