---
id: audio.stt.subtitles-generation
title: "Pembuatan Teks Terjemahan dan Subjudul"
type: reference
domain: Audio
---

# Pembuatan Teks Terjemahan dan Subjudul

Panduan membuat subjudul dan takarir (caption) bersinkron dari audio.

## Kapan Dipakai

- Aksesibilitas bagi tunarungu dan penonton tanpa suara
- Video media sosial yang ditonton tanpa suara
- Menerjemahkan video ke bahasa lain
- Bukan pengganti penyuntingan manusia untuk materi resmi

## Alur Kerja

1. Transkripsikan audio dengan cap waktu
2. Pecah menjadi baris pendek, sekitar dua baris per tampilan
3. Koreksi nama, istilah, dan penanda suara penting
4. Terjemahkan bila perlu lalu tinjau penutur asli
5. Ekspor ke format subjudul dan uji pada pemutar

## Contoh Prompt

```text
Pecah transkrip ini menjadi subjudul maksimal dua baris dan 42 karakter per baris, jaga makna per baris: [transkrip]
```

```text
Terjemahkan subjudul ini ke bahasa Inggris, pertahankan pembagian waktu dan gaya santai: [subjudul]
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- Whisper dan layanan API transkripsi untuk draf awal
- Descript dan editor video untuk menempel dan menata teks
- Editor subjudul sumber terbuka untuk sinkronisasi manual
- Fitur takarir otomatis di platform video sebagai draf

## Checklist Kualitas

- [ ] Teks muncul sinkron dengan ucapan
- [ ] Baris tidak terlalu panjang dan mudah dibaca
- [ ] Penanda suara penting ditulis (misalnya musik)
- [ ] Kontras teks cukup di atas gambar
- [ ] Terjemahan natural, bukan harfiah

## Etika dan Persetujuan

- Tinjau hasil otomatis sebelum terbit, terutama nama orang
- Terjemahan keliru bisa menyesatkan atau menyinggung
- Hormati hak cipta konten yang diberi subjudul
- Cantumkan sumber bila subjudul diambil dari orang lain
