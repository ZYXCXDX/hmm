---
id: text.summarization.key-extraction
title: "Ekstraksi Informasi Kunci"
type: reference
domain: Text
---

# Ekstraksi Informasi Kunci

Panduan menarik data tertentu dari teks bebas ke bentuk terstruktur.

## Kapan Dipakai

- Mengambil nama, tanggal, nilai, atau kewajiban
- Menyusun daftar tugas dari percakapan
- Menyiapkan data untuk spreadsheet

## Alur Kerja

1. Tentukan kolom dan definisinya
2. Tentukan format keluaran (tabel, CSV, JSON)
3. Atur penanganan data yang tidak ada
4. Uji pada beberapa contoh
5. Audit sampel hasil secara manual

## Contoh Prompt

```text
Ambil nama pihak, tanggal mulai, durasi, dan denda ke JSON. Isi null bila tidak ada; sertakan kutipan pendukung tiap nilai: [teks]
```

```text
Dari percakapan ini, buat daftar tugas berisi pelaksana dan tenggat. Jangan menebak pelaksana: [percakapan]
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- ChatGPT, Claude, dan Gemini: asisten umum untuk draf, diskusi, dan revisi
- Spreadsheet: memeriksa dan mengurutkan hasil

## Checklist Kualitas

- [ ] Skema dipatuhi
- [ ] Tidak ada nilai karangan
- [ ] Format tanggal seragam
- [ ] Sampel cocok dengan sumber

## Etika dan Persetujuan

- Kumpulkan hanya data pribadi yang diperlukan
- Patuhi UU Pelindungan Data Pribadi
