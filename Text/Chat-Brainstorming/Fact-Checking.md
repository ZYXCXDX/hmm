---
id: text.chat-brainstorming.fact-checking
title: "Pemeriksaan Fakta"
type: reference
domain: Text
---

# Pemeriksaan Fakta

Panduan memakai AI sebagai pembantu verifikasi, bukan hakim kebenaran.

## Kapan Dipakai

- Memeriksa klaim di pesan berantai atau media sosial
- Meninjau draf sebelum terbit
- Menelusuri asal kutipan atau angka

## Alur Kerja

1. Pecah teks menjadi klaim yang bisa diuji satu per satu
2. Cari sumber primer untuk tiap klaim
3. Cocokkan tanggal, tempat, angka, dan konteks
4. Cari sumber kedua yang independen
5. Beri status: benar, keliru, menyesatkan, atau belum terbukti

## Contoh Prompt

```text
Daftar semua klaim faktual dalam teks ini beserta jenis sumber yang dibutuhkan untuk membuktikannya. Jangan menebak kebenarannya: [teks]
```

```text
Cari sumber primer untuk klaim "[klaim]". Sertakan tautan dan tanggal; katakan bila tidak ditemukan.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- Asisten AI dengan pencarian web: menemukan kandidat sumber
- cekfakta.com dan TurnBackHoax: arsip cek fakta berbahasa Indonesia
- Pencarian gambar terbalik (Google Lens, TinEye): melacak asal foto

## Checklist Kualitas

- [ ] Setiap tautan dibuka dan memang memuat klaimnya
- [ ] Sumber bukan sekadar salinan satu sama lain
- [ ] Konteks waktu benar
- [ ] Kesimpulan tidak melebihi bukti

## Etika dan Persetujuan

- AI dapat mengarang kutipan dan tautan; selalu buka sumbernya
- Hindari menyebarkan ulang klaim keliru tanpa label
