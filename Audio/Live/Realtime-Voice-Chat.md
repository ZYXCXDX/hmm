---
id: audio.live.realtime-voice-chat
title: "Obrolan Suara Waktu Nyata"
type: reference
domain: Audio
---

# Obrolan Suara Waktu Nyata

Panduan merancang asisten suara waktu nyata dengan latensi rendah.

## Kapan Dipakai

- Asisten layanan pelanggan
- Latihan wawancara atau berbahasa
- Asisten suara dalam aplikasi
- Hindari untuk keputusan berisiko tinggi tanpa pengawasan manusia

## Alur Kerja

1. Tentukan tugas, batas, dan kapan harus mengalihkan ke manusia
2. Tulis instruksi sistem singkat tentang gaya bicara dan larangan
3. Sambungkan mikrofon, speaker, dan penanganan interupsi
4. Uji pada ponsel dan jaringan lemah
5. Pantau transkrip untuk perbaikan dan kualitas

## Contoh Prompt

```text
Kamu adalah asisten layanan klinik. Bicara singkat dan ramah, konfirmasi nama dan tanggal sebelum memesan, alihkan ke staf bila ditanya soal diagnosis.
```

```text
Jadilah lawan latihan wawancara kerja, ajukan satu pertanyaan, dengarkan jawabanku, lalu beri satu masukan ringkas.
```

## Opsi Alat

Daftar disusun Desember 2026; layanan AI cepat berubah, jadi cek status di situs resmi sebelum dipakai.

- OpenAI Realtime API untuk percakapan suara latensi rendah
- Gemini Live API untuk suara dan video waktu nyata
- LiveKit Agents dan Pipecat sebagai kerangka sumber terbuka
- Rangkaian terpisah STT, model bahasa, dan TTS bila ingin kendali tiap tahap

## Checklist Kualitas

- [ ] Jeda respons terasa wajar
- [ ] Interupsi pengguna ditangani
- [ ] Tidak menjawab di luar cakupan
- [ ] Eskalasi ke manusia berfungsi
- [ ] Kebisingan dan aksen diuji

## Etika dan Persetujuan

- Beri tahu pengguna bahwa lawan bicaranya AI
- Minta izin bila percakapan direkam
- Lindungi data pribadi dan batasi retensi rekaman
- Jangan dipakai untuk menirukan orang nyata dalam panggilan penipuan
