---
id: audio.tts.readme
title: "Teks ke Suara (TTS)"
type: reference
domain: Audio
---

# Teks ke Suara (TTS)

Panduan mengubah naskah menjadi suara yang wajar didengar.

## Kapan Dipakai

- Narasi video atau materi belajar
- Aksesibilitas bagi pembaca dengan keterbatasan penglihatan
- Pesan suara otomatis

## Alur Kerja

1. Tulis naskah untuk didengar: kalimat pendek
2. Tulis ejaan lafal untuk singkatan dan nama
3. Pilih suara dan bahasa
4. Dengarkan contoh pendek lebih dulu
5. Atur jeda dan kecepatan, lalu ekspor

## Contoh Prompt

```text
Bacakan dengan nada hangat dan tempo sedang, beri jeda setelah tiap langkah: [naskah]
```

```text
Ubah naskah ini agar mudah dibacakan: tulis angka dan singkatan sebagai kata, jangan ubah isi: [naskah]
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- ElevenLabs: suara ekspresif dan kloning suara
- Google Cloud Text-to-Speech dan Azure AI Speech: layanan API
- Piper: mesin lokal sumber terbuka, pengembangannya pindah ke repositori piper1-gpl

## Checklist Kualitas

- [ ] Lafal nama dan istilah benar
- [ ] Intonasi sesuai konteks
- [ ] Volume rata tanpa potongan
- [ ] Durasi sesuai kebutuhan

## Etika dan Persetujuan

- Kloning suara hanya dengan izin tertulis pemilik suara
- Jangan meniru orang untuk menipu atau menyesatkan
- Beri tahu pendengar bila suara bersifat sintetis

## Daftar Panduan

- [Voice Synthesis](Voice-Synthesis.md): Membuat narasi dari teks dengan suara sintetis
- [Voice Cloning](Voice-Cloning.md): Menirukan suara dengan persetujuan pemilik
